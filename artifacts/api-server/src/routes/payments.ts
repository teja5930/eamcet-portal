import { Router } from "express";
import { createClient } from "@supabase/supabase-js";
import crypto from "crypto";
import Razorpay from "razorpay";
import { requireAuth } from "../middlewares/supabaseAuth";
import { validateBody } from "../middlewares/validate";

const router = Router();
const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_KEY!);

const PLANS: Record<string, { amount: number; tests_total: number; duration_days: number | null }> = {
  practice: { amount: 4900, tests_total: 5, duration_days: null },
  pro: { amount: 29900, tests_total: 30, duration_days: 30 },
};

const createOrderSchema = {
  plan_type: { type: "string" as const, required: true, minLength: 1, maxLength: 20 },
};

router.post("/create-order", requireAuth, validateBody(createOrderSchema), async (req, res) => {
  const userId = (req as any).userId;
  const { plan_type } = req.body;

  const plan = PLANS[plan_type];
  if (!plan) {
    return res.status(400).json({ error: "Invalid plan. Choose 'practice' or 'pro'." });
  }

  try {
    const razorpay = new Razorpay({
      key_id: process.env.RAZORPAY_KEY_ID!,
      key_secret: process.env.RAZORPAY_KEY_SECRET!,
    });

    const order = await razorpay.orders.create({
      amount: plan.amount,
      currency: "INR",
      receipt: `rcpt_${userId.substring(0, 8)}_${Date.now()}`,
      notes: {
        user_id: userId,
        plan_type: plan_type,
      },
    });

    const { error: dbError } = await supabase
      .from("payment_orders")
      .insert({
        user_id: userId,
        razorpay_order_id: order.id,
        plan_type: plan_type,
        amount: plan.amount,
        currency: "INR",
        status: "created",
      });

    if (dbError) {
      req.log.error({ err: dbError }, "Failed to save payment order");
      return res.status(500).json({ error: "Failed to create order record" });
    }

    return res.json({
      order_id: order.id,
      amount: plan.amount,
      currency: "INR",
      key_id: process.env.RAZORPAY_KEY_ID,
      plan_type: plan_type,
    });
  } catch (err: any) {
    req.log.error({ err }, "Razorpay order creation failed");
    return res.status(500).json({ error: "Payment service error. Please try again." });
  }
});

const verifySchema = {
  razorpay_order_id: { type: "string" as const, required: true, minLength: 1, maxLength: 100 },
  razorpay_payment_id: { type: "string" as const, required: true, minLength: 1, maxLength: 100 },
  razorpay_signature: { type: "string" as const, required: true, minLength: 1, maxLength: 512 },
};

router.post("/verify", requireAuth, validateBody(verifySchema), async (req, res) => {
  const userId = (req as any).userId;
  const { razorpay_order_id, razorpay_payment_id, razorpay_signature } = req.body;

  const { data: order, error: fetchErr } = await supabase
    .from("payment_orders")
    .select("*")
    .eq("razorpay_order_id", razorpay_order_id)
    .eq("user_id", userId)
    .single();

  if (fetchErr || !order) {
    return res.status(404).json({ error: "Order not found" });
  }

  if (order.status === "paid") {
    return res.json({ status: "already_verified", plan_type: order.plan_type });
  }

  const expectedSignature = crypto
    .createHmac("sha256", process.env.RAZORPAY_KEY_SECRET!)
    .update(`${razorpay_order_id}|${razorpay_payment_id}`)
    .digest("hex");

  if (expectedSignature !== razorpay_signature) {
    await supabase
      .from("payment_orders")
      .update({ status: "failed" })
      .eq("razorpay_order_id", razorpay_order_id);

    req.log.warn({ razorpay_order_id, userId }, "Payment signature mismatch");
    return res.status(400).json({ error: "Payment verification failed. Signature mismatch." });
  }

  const { error: updateErr } = await supabase
    .from("payment_orders")
    .update({
      razorpay_payment_id,
      razorpay_signature,
      status: "paid",
      paid_at: new Date().toISOString(),
    })
    .eq("razorpay_order_id", razorpay_order_id);

  if (updateErr) {
    req.log.error({ err: updateErr }, "Failed to update payment order");
    return res.status(500).json({ error: "Failed to update payment record" });
  }

  const plan = PLANS[order.plan_type];
  const planExpiry = plan.duration_days
    ? new Date(Date.now() + plan.duration_days * 24 * 60 * 60 * 1000).toISOString()
    : null;

  const { data: existingCredit } = await supabase
    .from("student_credits")
    .select("tests_total, tests_used")
    .eq("user_id", userId)
    .single();

  const currentRemaining = existingCredit
    ? Math.max(0, existingCredit.tests_total - existingCredit.tests_used)
    : 0;
  const newTestsTotal = currentRemaining + plan.tests_total;

  const { error: creditErr } = await supabase
    .from("student_credits")
    .upsert(
      {
        user_id: userId,
        plan_type: order.plan_type,
        tests_total: newTestsTotal,
        tests_used: 0,
        plan_start: new Date().toISOString(),
        plan_expiry: planExpiry,
      },
      { onConflict: "user_id" }
    );

  if (creditErr) {
    req.log.error({ err: creditErr }, "Failed to upgrade credits after payment");
    return res.status(500).json({ error: "Payment verified but credit upgrade failed. Contact support." });
  }

  req.log.info({ userId, plan_type: order.plan_type, razorpay_order_id, newTestsTotal }, "Payment verified and credits upgraded");

  return res.json({
    status: "verified",
    plan_type: order.plan_type,
    tests_total: newTestsTotal,
    plan_expiry: planExpiry,
  });
});

router.get("/history", requireAuth, async (req, res) => {
  const userId = (req as any).userId;

  const { data, error } = await supabase
    .from("payment_orders")
    .select("id, plan_type, amount, currency, status, created_at, paid_at")
    .eq("user_id", userId)
    .order("created_at", { ascending: false });

  if (error) return res.status(500).json({ error: error.message });
  return res.json(data ?? []);
});

export default router;
