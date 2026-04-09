import { Router } from "express";
import { createClient } from "@supabase/supabase-js";
import { requireAuth } from "../middlewares/supabaseAuth";

const router = Router();
const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_KEY!);

router.get("/", requireAuth, async (req, res) => {
  const userId = (req as any).userId;

  const { data, error } = await supabase
    .from("student_credits")
    .select("*")
    .eq("user_id", userId)
    .single();

  if (error && error.code === "PGRST116") {
    return res.json({
      user_id: userId,
      plan_type: "free",
      tests_total: 2,
      tests_used: 0,
      tests_remaining: 2,
      plan_expiry: null,
    });
  }

  if (error) return res.status(500).json({ error: error.message });

  const isExpired = data.plan_expiry && new Date(data.plan_expiry) < new Date();
  const effectivePlan = isExpired ? "free" : data.plan_type;
  const effectiveTotal = isExpired ? 2 : data.tests_total;
  const testsRemaining = Math.max(0, effectiveTotal - data.tests_used);

  return res.json({
    ...data,
    plan_type: effectivePlan,
    tests_remaining: testsRemaining,
    is_expired: isExpired,
  });
});

router.post("/init", requireAuth, async (req, res) => {
  const userId = (req as any).userId;

  const { data: existing } = await supabase
    .from("student_credits")
    .select("user_id")
    .eq("user_id", userId)
    .single();

  if (existing) return res.json({ status: "already_exists" });

  const { data: membership } = await supabase
    .from("institution_members")
    .select("institution_id, institutions(plan_expiry, is_active)")
    .eq("user_id", userId)
    .single();

  let planType = "free";
  let testsTotal = 2;
  let planExpiry: string | null = null;

  if (membership && (membership as any).institutions?.is_active) {
    planType = "pro";
    testsTotal = 30;
    planExpiry = (membership as any).institutions?.plan_expiry ?? null;
  }

  const { data, error } = await supabase
    .from("student_credits")
    .insert({
      user_id: userId,
      plan_type: planType,
      tests_total: testsTotal,
      tests_used: 0,
      plan_start: new Date().toISOString(),
      plan_expiry: planExpiry,
    })
    .select()
    .single();

  if (error) {
    req.log.error({ err: error }, "Failed to init credits");
    return res.status(500).json({ error: error.message });
  }
  return res.json(data);
});

router.post("/use", requireAuth, async (req, res) => {
  const userId = (req as any).userId;

  let { data: credit, error: fetchErr } = await supabase
    .from("student_credits")
    .select("*")
    .eq("user_id", userId)
    .single();

  if (fetchErr && fetchErr.code === "PGRST116") {
    const { data: membership } = await supabase
      .from("institution_members")
      .select("institution_id, institutions(plan_expiry, is_active)")
      .eq("user_id", userId)
      .maybeSingle();

    let planType = "free";
    let testsTotal = 2;
    let planExpiry: string | null = null;

    if (membership && (membership as any).institutions?.is_active) {
      planType = "pro";
      testsTotal = 30;
      planExpiry = (membership as any).institutions?.plan_expiry ?? null;
    }

    const { data: newCredit, error: initErr } = await supabase
      .from("student_credits")
      .upsert(
        {
          user_id: userId,
          plan_type: planType,
          tests_total: testsTotal,
          tests_used: 0,
          plan_start: new Date().toISOString(),
          plan_expiry: planExpiry,
        },
        { onConflict: "user_id" }
      )
      .select()
      .single();

    if (initErr) {
      req.log.error({ err: initErr }, "Failed to auto-init credits");
      return res.status(500).json({ error: "Failed to initialize credits: " + initErr.message });
    }

    credit = newCredit;
  } else if (fetchErr) {
    return res.status(500).json({ error: fetchErr.message });
  }

  const isExpired = credit.plan_expiry && new Date(credit.plan_expiry) < new Date();
  const effectiveTotal = isExpired ? 2 : credit.tests_total;

  if (credit.tests_used >= effectiveTotal) {
    return res.status(403).json({ error: "limit_reached", message: "Test limit reached. Upgrade your plan." });
  }

  const { data, error } = await supabase
    .from("student_credits")
    .update({
      tests_used: credit.tests_used + 1,
      updated_at: new Date().toISOString(),
    })
    .eq("user_id", userId)
    .select()
    .single();

  if (error) return res.status(500).json({ error: error.message });
  return res.json({ ...data, tests_remaining: Math.max(0, effectiveTotal - data.tests_used) });
});

export default router;
