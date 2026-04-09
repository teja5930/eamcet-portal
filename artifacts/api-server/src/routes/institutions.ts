import { Router } from "express";
import { createClient } from "@supabase/supabase-js";
import { requireAuth } from "../middlewares/supabaseAuth.js";
import { validateBody, institutionCreateSchema, institutionJoinSchema } from "../middlewares/validate.js";

const router = Router();
const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_KEY!);

function generateCode(name: string): string {
  const prefix = name.replace(/[^A-Za-z]/g, "").substring(0, 4).toUpperCase();
  const suffix = Math.random().toString(36).substring(2, 6).toUpperCase();
  return `${prefix}-${suffix}`;
}

function sanitizeString(input: string, maxLen = 200): string {
  return input.replace(/[<>]/g, "").trim().substring(0, maxLen);
}

router.post("/", requireAuth, validateBody(institutionCreateSchema), async (req, res) => {
  const userId = (req as any).userId;
  const { name, state, location, student_limit, plan_type, plan_expiry, amount_paid } = req.body;

  const safeName = sanitizeString(name);
  const code = generateCode(safeName);

  const { data, error } = await supabase
    .from("institutions")
    .insert({
      name: safeName,
      code,
      admin_user_id: userId,
      state: state ? sanitizeString(state, 100) : null,
      location: location ? sanitizeString(location, 200) : null,
      student_limit: Math.min(Math.max(1, student_limit ?? 50), 10000),
      plan_type: plan_type ?? "semester",
      plan_expiry: plan_expiry ?? null,
      amount_paid: amount_paid ?? 0,
      is_active: true,
    })
    .select()
    .single();

  if (error) return res.status(500).json({ error: error.message });

  await supabase.from("institution_members").insert({
    institution_id: data.id,
    user_id: userId,
    role: "admin",
  });

  return res.status(201).json(data);
});

router.get("/code/:code", async (req, res) => {
  const code = req.params.code.toUpperCase().replace(/[^A-Z0-9-]/g, "").substring(0, 20);

  const { data, error } = await supabase
    .from("institutions")
    .select("id, name, state, location, student_limit, is_active")
    .eq("code", code)
    .eq("is_active", true)
    .single();

  if (error && error.code === "PGRST116") {
    return res.status(404).json({ error: "Institution not found or inactive" });
  }
  if (error) return res.status(500).json({ error: error.message });

  const { count } = await supabase
    .from("institution_members")
    .select("*", { count: "exact", head: true })
    .eq("institution_id", data.id);

  return res.json({ ...data, current_members: count ?? 0 });
});

router.post("/join", requireAuth, validateBody(institutionJoinSchema), async (req, res) => {
  const userId = (req as any).userId;
  const { code } = req.body;

  const safeCode = code.toUpperCase().replace(/[^A-Z0-9-]/g, "").substring(0, 20);

  const { data: inst, error: instErr } = await supabase
    .from("institutions")
    .select("id, student_limit, plan_expiry, is_active")
    .eq("code", safeCode)
    .eq("is_active", true)
    .single();

  if (instErr && instErr.code === "PGRST116") {
    return res.status(404).json({ error: "Invalid institution code" });
  }
  if (instErr) return res.status(500).json({ error: instErr.message });

  const { count } = await supabase
    .from("institution_members")
    .select("*", { count: "exact", head: true })
    .eq("institution_id", inst.id);

  if ((count ?? 0) >= inst.student_limit) {
    return res.status(403).json({ error: "Institution has reached its student limit" });
  }

  const { data: existing } = await supabase
    .from("institution_members")
    .select("id")
    .eq("institution_id", inst.id)
    .eq("user_id", userId)
    .single();

  if (existing) return res.json({ status: "already_member" });

  const { error: joinErr } = await supabase
    .from("institution_members")
    .insert({ institution_id: inst.id, user_id: userId, role: "student" });

  if (joinErr) return res.status(500).json({ error: joinErr.message });

  const { data: existingCredits } = await supabase
    .from("student_credits")
    .select("tests_used")
    .eq("user_id", userId)
    .maybeSingle();

  await supabase
    .from("student_credits")
    .upsert(
      {
        user_id: userId,
        plan_type: "pro",
        tests_total: 30,
        tests_used: existingCredits?.tests_used ?? 0,
        plan_start: new Date().toISOString(),
        plan_expiry: inst.plan_expiry,
      },
      { onConflict: "user_id" }
    );

  return res.json({ status: "joined", institution_id: inst.id });
});

router.get("/my", requireAuth, async (req, res) => {
  const userId = (req as any).userId;

  const { data, error } = await supabase
    .from("institution_members")
    .select("role, joined_at, institutions(id, name, code, state, location, is_active)")
    .eq("user_id", userId);

  if (error) return res.status(500).json({ error: error.message });
  return res.json(data ?? []);
});

router.get("/:id/members", requireAuth, async (req, res) => {
  const userId = (req as any).userId;
  const instId = parseInt(req.params.id);
  if (isNaN(instId)) return res.status(400).json({ error: "Invalid institution ID" });

  const { data: adminCheck } = await supabase
    .from("institution_members")
    .select("role")
    .eq("institution_id", instId)
    .eq("user_id", userId)
    .single();

  if (!adminCheck || (adminCheck.role !== "admin" && adminCheck.role !== "faculty")) {
    return res.status(403).json({ error: "Only admins can view members" });
  }

  const { data, error } = await supabase
    .from("institution_members")
    .select("user_id, role, joined_at, student_profiles(college_name, state, location)")
    .eq("institution_id", instId);

  if (error) return res.status(500).json({ error: error.message });
  return res.json(data ?? []);
});

router.get("/:id/results", requireAuth, async (req, res) => {
  const userId = (req as any).userId;
  const instId = parseInt(req.params.id);
  if (isNaN(instId)) return res.status(400).json({ error: "Invalid institution ID" });

  const { data: adminCheck } = await supabase
    .from("institution_members")
    .select("role")
    .eq("institution_id", instId)
    .eq("user_id", userId)
    .single();

  if (!adminCheck || (adminCheck.role !== "admin" && adminCheck.role !== "faculty")) {
    return res.status(403).json({ error: "Only admins can view results" });
  }

  const { data: members } = await supabase
    .from("institution_members")
    .select("user_id")
    .eq("institution_id", instId);

  const memberIds = (members ?? []).map(m => m.user_id);
  if (memberIds.length === 0) return res.json({ members: 0, sessions: [], aggregate: {} });

  const { data: sessions } = await supabase
    .from("student_sessions")
    .select("student_id, total_score, accuracy_percent, avg_time_per_question, subject_scores, created_at")
    .in("student_id", memberIds)
    .order("created_at", { ascending: false });

  const allSessions = sessions ?? [];
  const totalTests = allSessions.length;
  const avgAccuracy = totalTests > 0
    ? allSessions.reduce((s, sess) => s + (sess.accuracy_percent ?? 0), 0) / totalTests
    : 0;
  const avgSpeed = totalTests > 0
    ? allSessions.reduce((s, sess) => s + (sess.avg_time_per_question ?? 0), 0) / totalTests
    : 0;

  return res.json({
    members: memberIds.length,
    total_tests: totalTests,
    aggregate: { avg_accuracy: Math.round(avgAccuracy * 100) / 100, avg_speed: Math.round(avgSpeed * 100) / 100 },
    sessions: allSessions.slice(0, 50),
  });
});

export default router;
