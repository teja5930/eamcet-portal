import { Router } from "express";
import { createClient } from "@supabase/supabase-js";
import { requireAuth } from "../middlewares/supabaseAuth.js";
import { questionLimiter } from "../middlewares/rateLimiter.js";
import { validateBody, customQuestionsSchema } from "../middlewares/validate.js";
import { stripSensitiveList, stripAnswersList } from "../lib/sanitize.js";

const router = Router();

const supabase = createClient(
  process.env.SUPABASE_URL!,
  process.env.SUPABASE_KEY!
);

const ALLOWED_MODES: Record<string, string[]> = {
  free: ["mock"],
  practice: ["mock", "subject"],
  pro: ["mock", "subject", "topic", "custom"],
};

async function getUserPlan(userId: string): Promise<string> {
  const { data } = await supabase
    .from("student_credits")
    .select("plan_type, plan_expiry")
    .eq("user_id", userId)
    .single();
  if (!data) return "free";
  if (data.plan_expiry && new Date(data.plan_expiry) < new Date()) return "free";
  return data.plan_type ?? "free";
}

function checkModeAccess(plan: string, mode: string): string | null {
  const allowed = ALLOWED_MODES[plan] ?? ALLOWED_MODES.free;
  if (allowed.includes(mode)) return null;
  const required = mode === "subject" ? "Practice" : "Pro";
  return `${mode.charAt(0).toUpperCase() + mode.slice(1)} mode requires a ${required} plan or higher.`;
}

function shuffle<T>(arr: T[]): T[] {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

const SUBJECT_ORDER = ["Mathematics", "Physics", "Chemistry"];

function orderBySubject(questions: any[]): any[] {
  const bySubject: Record<string, any[]> = {};
  for (const q of questions) {
    const subj = q.subject ?? "Unknown";
    if (!bySubject[subj]) bySubject[subj] = [];
    bySubject[subj].push(q);
  }
  const ordered: any[] = [];
  for (const subj of SUBJECT_ORDER) {
    if (bySubject[subj]) {
      ordered.push(...shuffle(bySubject[subj]));
      delete bySubject[subj];
    }
  }
  for (const subj of Object.keys(bySubject)) {
    ordered.push(...shuffle(bySubject[subj]));
  }
  return ordered;
}

router.get("/", requireAuth, questionLimiter, async (req, res) => {
  try {
    const { data, error } = await supabase.from("golden_questions").select("*");
    if (error) throw error;
    res.json(stripAnswersList(data ?? []));
  } catch (err) {
    req.log.error({ err }, "Failed to fetch questions");
    res.status(500).json({ error: "Failed to fetch questions" });
  }
});

router.get("/mock", requireAuth, questionLimiter, async (req, res) => {
  const perSubject = Math.max(1, Math.min(20, parseInt(req.query.per_subject as string) || 5));

  try {
    const { data, error } = await supabase.from("golden_questions").select("*");
    if (error) throw error;

    const bySubject: Record<string, any[]> = {};
    for (const q of data ?? []) {
      const subj = q.subject ?? "Unknown";
      if (!bySubject[subj]) bySubject[subj] = [];
      bySubject[subj].push(q);
    }

    const selected: any[] = [];
    for (const subj of Object.keys(bySubject)) {
      const pool = shuffle([...bySubject[subj]]);
      selected.push(...pool.slice(0, perSubject));
    }

    res.set("Cache-Control", "no-store");
    res.json(stripSensitiveList(orderBySubject(selected)));
  } catch (err) {
    req.log.error({ err }, "Failed to fetch mock questions");
    res.status(500).json({ error: "Failed to fetch mock questions" });
  }
});

router.get("/subject/:subject", requireAuth, questionLimiter, async (req, res) => {
  const userId = (req as any).userId;
  const plan = await getUserPlan(userId);
  const err = checkModeAccess(plan, "subject");
  if (err) return res.status(403).json({ error: "mode_restricted", message: err });

  const count = Math.max(1, Math.min(50, parseInt(req.query.count as string) || 10));
  try {
    const { data, error } = await supabase
      .from("golden_questions")
      .select("*")
      .ilike("subject", `%${req.params.subject}%`);
    if (error) throw error;
    res.set("Cache-Control", "no-store");
    res.json(stripSensitiveList(shuffle([...(data ?? [])]).slice(0, count)));
  } catch (err) {
    req.log.error({ err }, "Failed to fetch subject questions");
    res.status(500).json({ error: "Failed to fetch subject questions" });
  }
});

router.get("/topic/:topic", requireAuth, questionLimiter, async (req, res) => {
  const userId = (req as any).userId;
  const plan = await getUserPlan(userId);
  const modeErr = checkModeAccess(plan, "topic");
  if (modeErr) return res.status(403).json({ error: "mode_restricted", message: modeErr });

  const count = Math.max(1, Math.min(50, parseInt(req.query.count as string) || 5));
  try {
    const { data, error } = await supabase
      .from("golden_questions")
      .select("*")
      .ilike("topic", `%${req.params.topic}%`);
    if (error) throw error;
    res.set("Cache-Control", "no-store");
    res.json(stripSensitiveList(shuffle([...(data ?? [])]).slice(0, count)));
  } catch (err) {
    req.log.error({ err }, "Failed to fetch topic questions");
    res.status(500).json({ error: "Failed to fetch topic questions" });
  }
});

router.post("/custom", requireAuth, questionLimiter, validateBody(customQuestionsSchema), async (req, res) => {
  const userId = (req as any).userId;
  const plan = await getUserPlan(userId);
  const modeErr = checkModeAccess(plan, "custom");
  if (modeErr) return res.status(403).json({ error: "mode_restricted", message: modeErr });

  const { subjects, topics, difficulties, count: reqCount } = req.body;
  const numSubjects = subjects && subjects.length > 0 ? subjects.length : 3;
  const maxAllowed = numSubjects * 25;
  const count = Math.max(1, Math.min(maxAllowed, reqCount || 10));

  try {
    let query = supabase.from("golden_questions").select("*");
    if (subjects && subjects.length > 0) query = query.in("subject", subjects);
    if (topics && topics.length > 0) query = query.in("topic", topics);
    if (difficulties && difficulties.length > 0) query = query.in("difficulty_tag", difficulties);

    const { data, error } = await query;
    if (error) throw error;
    const shuffled = shuffle([...(data ?? [])]).slice(0, count);
    res.set("Cache-Control", "no-store");
    res.json(stripSensitiveList(orderBySubject(shuffled)));
  } catch (err) {
    req.log.error({ err }, "Failed to fetch custom questions");
    res.status(500).json({ error: "Failed to fetch custom questions" });
  }
});

router.get("/subjects", async (_req, res) => {
  try {
    const { data, error } = await supabase
      .from("golden_questions")
      .select("subject, topic, difficulty_tag");
    if (error) throw error;

    const subjects: Record<string, { topics: Set<string>; count: number }> = {};
    for (const q of data ?? []) {
      if (!subjects[q.subject]) subjects[q.subject] = { topics: new Set(), count: 0 };
      subjects[q.subject].count++;
      if (q.topic) subjects[q.subject].topics.add(q.topic);
    }

    const result = Object.entries(subjects).map(([name, info]) => ({
      name,
      topics: Array.from(info.topics),
      count: info.count,
    }));

    res.json(result);
  } catch (err) {
    res.status(500).json({ error: "Failed to fetch subjects" });
  }
});

router.get("/stats", async (req, res) => {
  try {
    const { data, error } = await supabase.from("golden_questions").select("topic, difficulty_tag");
    if (error) throw error;

    const by_difficulty: Record<string, number> = {};
    const by_topic: Record<string, number> = {};

    for (const q of data ?? []) {
      by_difficulty[q.difficulty_tag] = (by_difficulty[q.difficulty_tag] ?? 0) + 1;
      by_topic[q.topic] = (by_topic[q.topic] ?? 0) + 1;
    }

    res.json({ total: data?.length ?? 0, by_difficulty, by_topic });
  } catch (err) {
    req.log.error({ err }, "Failed to fetch question stats");
    res.status(500).json({ error: "Failed to fetch stats" });
  }
});

export default router;
