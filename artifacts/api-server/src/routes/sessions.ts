import { Router } from "express";
import { createClient } from "@supabase/supabase-js";
import { requireAuth } from "../middlewares/supabaseAuth.js";
import { validateBody, sessionSchema, draftSchema } from "../middlewares/validate.js";

const router = Router();

const supabase = createClient(
  process.env.SUPABASE_URL!,
  process.env.SUPABASE_KEY!
);

function toArray(val: any): string[] {
  if (Array.isArray(val)) return val;
  if (typeof val === "string") {
    try { return JSON.parse(val); } catch { return []; }
  }
  return [];
}

function computeMetrics(responses: any[], questions: any[]) {
  const goldenKey: Record<string, any> = {};
  for (const q of questions) goldenKey[q.question_id] = q;

  const total = responses.length || 1;
  const correctCount = responses.filter((r: any) => r.is_correct).length;
  const totalTime = responses.reduce((s: number, r: any) => s + (r.time_taken_seconds ?? 0), 0);

  const accuracy_percent = (correctCount / total) * 100;
  const avg_time_per_question = totalTime / total;

  const subjectMap: Record<string, { correct: number; total: number }> = {};
  const strong_topics: string[] = [];
  const weak_topics: string[] = [];

  for (const r of responses) {
    const q = goldenKey[r.question_id];
    const subject = q?.subject ?? "Unknown";
    const topic = q?.topic ?? null;

    if (!subjectMap[subject]) subjectMap[subject] = { correct: 0, total: 0 };
    subjectMap[subject].total += 1;
    if (r.is_correct) subjectMap[subject].correct += 1;

    if (topic) {
      if (r.is_correct && r.time_taken_seconds <= 60) {
        if (!strong_topics.includes(topic)) strong_topics.push(topic);
      } else if (!r.is_correct) {
        if (!weak_topics.includes(topic)) weak_topics.push(topic);
      }
    }
  }

  return { accuracy_percent, avg_time_per_question, subject_scores: subjectMap, strong_topics, weak_topics };
}

router.put("/draft", requireAuth, validateBody(draftSchema), async (req, res) => {
  const userId = (req as any).userId;
  const { subject, questions, answers, current_index, time_elapsed } = req.body;

  const { data, error } = await supabase
    .from("draft_sessions")
    .upsert(
      {
        student_id: userId,
        subject,
        questions: questions ?? [],
        answers: answers ?? [],
        current_index: current_index ?? 0,
        time_elapsed: time_elapsed ?? 0,
        updated_at: new Date().toISOString(),
      },
      { onConflict: "student_id,subject" }
    )
    .select()
    .single();

  if (error) return res.status(500).json({ error: error.message });
  return res.json(data);
});

router.get("/draft/:subject", requireAuth, async (req, res) => {
  const userId = (req as any).userId;
  const subject = req.params.subject;
  if (!subject || subject.length > 100) return res.status(400).json({ error: "Invalid subject" });

  const { data, error } = await supabase
    .from("draft_sessions")
    .select("*")
    .eq("student_id", userId)
    .eq("subject", subject)
    .single();

  if (error && error.code !== "PGRST116") {
    return res.status(500).json({ error: error.message });
  }

  return res.json(data || null);
});

router.delete("/draft/:subject", requireAuth, async (req, res) => {
  const userId = (req as any).userId;
  const subject = req.params.subject;
  if (!subject || subject.length > 100) return res.status(400).json({ error: "Invalid subject" });

  await supabase
    .from("draft_sessions")
    .delete()
    .eq("student_id", userId)
    .eq("subject", subject);

  return res.json({ ok: true });
});

const ALLOWED_MODES: Record<string, string[]> = {
  free: ["mock"],
  practice: ["mock", "custom"],
  pro: ["mock", "custom"],
};

const VALID_MODES = ["mock", "subject", "topic", "custom"];

router.post("/check-mode", requireAuth, async (req, res) => {
  const userId = (req as any).userId;
  const { mode } = req.body;
  if (!mode || typeof mode !== "string" || !VALID_MODES.includes(mode)) {
    return res.status(400).json({ error: "Invalid mode. Must be one of: mock, subject, topic, custom" });
  }

  const { data: credit } = await supabase
    .from("student_credits")
    .select("plan_type, plan_expiry")
    .eq("user_id", userId)
    .single();

  const planType = credit ? (credit.plan_expiry && new Date(credit.plan_expiry) < new Date() ? "free" : credit.plan_type) : "free";
  const allowed = ALLOWED_MODES[planType] ?? ALLOWED_MODES.free;

  if (!allowed.includes(mode)) {
    const requiredPlan = mode === "custom" ? "Practice" : "Pro";
    return res.status(403).json({
      error: "mode_restricted",
      message: `${mode.charAt(0).toUpperCase() + mode.slice(1)} mode requires a ${requiredPlan} plan or higher.`,
      current_plan: planType,
      required_plan: requiredPlan.toLowerCase(),
    });
  }

  return res.json({ allowed: true, plan_type: planType });
});

router.post("/", requireAuth, validateBody(sessionSchema), async (req, res) => {
  try {
    const userId = (req as any).userId;
    const body = req.body;
    const responses: any[] = body.responses ?? [];

    if (responses.length === 0) {
      return res.status(400).json({ error: "No responses provided" });
    }

    for (let i = 0; i < responses.length; i++) {
      const r = responses[i];
      if (!r.question_id || typeof r.question_id !== "string") {
        return res.status(400).json({ error: `responses[${i}].question_id is required and must be a string` });
      }
      if (typeof r.selected_option !== "number" || r.selected_option < 0 || r.selected_option > 4) {
        return res.status(400).json({ error: `responses[${i}].selected_option must be 0-4` });
      }
      if (typeof r.is_correct !== "boolean") {
        return res.status(400).json({ error: `responses[${i}].is_correct must be a boolean` });
      }
    }

    const questionIds = responses.map((r: any) => r.question_id);
    const { data: questions } = await supabase
      .from("golden_questions")
      .select("question_id, subject, topic, correct_answer")
      .in("question_id", questionIds);

    const qMap = new Map((questions ?? []).map((q: any) => [q.question_id, q]));

    const verifiedResponses = responses.map((r: any) => {
      const q = qMap.get(r.question_id);
      const serverCorrect = r.selected_option === 0 ? false : (q ? r.selected_option === q.correct_answer : r.is_correct);
      return {
        ...r,
        is_correct: serverCorrect,
        topic: q?.topic ?? null,
        subject: q?.subject ?? null,
      };
    });

    const metrics = computeMetrics(verifiedResponses, questions ?? []);

    const verifiedScore = verifiedResponses.filter((r: any) => r.is_correct).length;

    const sessionData = {
      test_session_id: body.test_session_id,
      student_id: userId,
      total_score: verifiedScore,
      total_time_seconds: body.total_time_seconds,
      responses: verifiedResponses,
      created_at: new Date().toISOString(),
      accuracy_percent: metrics.accuracy_percent,
      avg_time_per_question: metrics.avg_time_per_question,
      subject_scores: metrics.subject_scores,
      strong_topics: metrics.strong_topics,
      weak_topics: metrics.weak_topics,
    };

    const { data, error } = await supabase
      .from("student_sessions")
      .insert(sessionData)
      .select()
      .single();

    if (error) throw error;
    res.status(201).json(data);
  } catch (err) {
    req.log.error({ err }, "Failed to create session");
    res.status(500).json({ error: "Failed to save session" });
  }
});

router.get("/student/:studentId", requireAuth, async (req, res) => {
  const userId = (req as any).userId;
  if (userId !== req.params.studentId) return res.status(403).json({ error: "Forbidden" });
  try {
    const { data, error } = await supabase
      .from("student_sessions")
      .select("*")
      .eq("student_id", req.params.studentId)
      .order("created_at", { ascending: false });
    if (error) throw error;
    res.json(data ?? []);
  } catch (err) {
    req.log.error({ err }, "Failed to fetch student sessions");
    res.status(500).json({ error: "Failed to fetch sessions" });
  }
});

router.get("/student/:studentId/analytics", requireAuth, async (req, res) => {
  const userId = (req as any).userId;
  if (userId !== req.params.studentId) return res.status(403).json({ error: "Forbidden" });
  try {
    const { data: sessions, error } = await supabase
      .from("student_sessions")
      .select("test_session_id, total_score, accuracy_percent, avg_time_per_question, subject_scores, strong_topics, weak_topics, created_at, responses")
      .eq("student_id", req.params.studentId)
      .order("created_at", { ascending: true });

    if (error) throw error;
    const all = sessions ?? [];
    if (all.length === 0) return res.json({ total_tests: 0 });

    const trends = all.map((s: any) => ({
      session_id: s.test_session_id,
      date: s.created_at,
      accuracy: s.accuracy_percent,
      speed: s.avg_time_per_question,
      score: s.total_score,
      subject_scores: s.subject_scores ?? {},
    }));

    const subjectAgg: Record<string, { correct: number; total: number; time: number; tests: number }> = {};
    const topicAgg: Record<string, { correct: number; total: number; subject: string }> = {};

    const allQuestionIds = new Set<string>();
    for (const s of all) {
      for (const r of (s.responses ?? [])) {
        if (r.question_id && !r.topic) allQuestionIds.add(r.question_id);
      }
    }

    let qLookup = new Map<string, any>();
    if (allQuestionIds.size > 0) {
      const { data: qs } = await supabase
        .from("golden_questions")
        .select("question_id, subject, topic")
        .in("question_id", Array.from(allQuestionIds));
      if (qs) qLookup = new Map(qs.map((q: any) => [q.question_id, q]));
    }

    for (const s of all) {
      const scores = s.subject_scores ?? {};
      for (const [subj, val] of Object.entries(scores as Record<string, any>)) {
        if (!subjectAgg[subj]) subjectAgg[subj] = { correct: 0, total: 0, time: 0, tests: 0 };
        subjectAgg[subj].correct += val.correct ?? 0;
        subjectAgg[subj].total += val.total ?? 0;
        subjectAgg[subj].tests += 1;
      }

      for (const r of (s.responses ?? [])) {
        const topic = r.topic ?? qLookup.get(r.question_id)?.topic ?? null;
        if (!topic) continue;
        const subj = r.subject ?? qLookup.get(r.question_id)?.subject ?? "Other";
        if (!topicAgg[topic]) topicAgg[topic] = { correct: 0, total: 0, subject: subj };
        topicAgg[topic].total += 1;
        if (r.is_correct) topicAgg[topic].correct += 1;
      }
    }

    const subjectBreakdown = Object.entries(subjectAgg).map(([name, d]) => ({
      subject: name,
      accuracy: d.total > 0 ? Math.round((d.correct / d.total) * 10000) / 100 : 0,
      total_questions: d.total,
      correct: d.correct,
      tests_appeared: d.tests,
    }));

    const topicSubjectMap: Record<string, string> = {};
    const topicBreakdown = Object.entries(topicAgg)
      .map(([name, d]) => {
        topicSubjectMap[name] = d.subject;
        return {
          topic: name,
          subject: d.subject,
          accuracy: d.total > 0 ? Math.round((d.correct / d.total) * 10000) / 100 : 0,
          total: d.total,
          correct: d.correct,
        };
      })
      .sort((a, b) => a.accuracy - b.accuracy);

    const latest = all[all.length - 1];
    const prev = all.length > 1 ? all[all.length - 2] : null;
    const improvement = prev
      ? { accuracy_change: (latest.accuracy_percent ?? 0) - (prev.accuracy_percent ?? 0), speed_change: (latest.avg_time_per_question ?? 0) - (prev.avg_time_per_question ?? 0) }
      : null;

    const overallAccuracy = all.reduce((s: number, sess: any) => s + (sess.accuracy_percent ?? 0), 0) / all.length;
    const overallSpeed = all.reduce((s: number, sess: any) => s + (sess.avg_time_per_question ?? 0), 0) / all.length;

    res.json({
      total_tests: all.length,
      overall_accuracy: Math.round(overallAccuracy * 100) / 100,
      overall_speed: Math.round(overallSpeed * 100) / 100,
      trends,
      subject_breakdown: subjectBreakdown,
      topic_breakdown: topicBreakdown,
      topic_subject_map: topicSubjectMap,
      weak_topics: topicBreakdown.filter(t => t.accuracy < 50).map(t => t.topic),
      strong_topics: topicBreakdown.filter(t => t.accuracy >= 75).map(t => t.topic),
      improvement,
      latest_session: latest.test_session_id,
    });
  } catch (err) {
    req.log.error({ err }, "Failed to compute analytics");
    res.status(500).json({ error: "Failed to compute analytics" });
  }
});

router.get("/:sessionId", requireAuth, async (req, res) => {
  const userId = (req as any).userId;
  const sessionId = req.params.sessionId;
  if (!sessionId || sessionId.length > 100) return res.status(400).json({ error: "Invalid session ID" });

  try {
    const { data: session, error } = await supabase
      .from("student_sessions")
      .select("*")
      .eq("test_session_id", sessionId)
      .single();

    if (error || !session) {
      res.status(404).json({ error: "Session not found" });
      return;
    }

    if (session.student_id !== userId) {
      return res.status(403).json({ error: "Forbidden" });
    }

    const { data: questions } = await supabase.from("golden_questions").select("*");
    const goldenKey: Record<string, any> = {};
    for (const q of questions ?? []) goldenKey[q.question_id] = q;

    const enriched_responses = (session.responses ?? []).map((r: any) => {
      const q = goldenKey[r.question_id];
      return {
        ...r,
        actual_question: q?.actual_question ?? null,
        options: q?.options ?? [],
        correct_answer: q?.correct_answer ?? null,
        topic: q?.topic ?? null,
        subject: q?.subject ?? null,
      };
    });

    const total = session.responses?.length ?? 1;
    const accuracy_percent = session.accuracy_percent ?? (session.total_score / total) * 100;
    const avg_time_per_question = session.avg_time_per_question ?? session.total_time_seconds / total;
    const strong_topics: string[] = toArray(session.strong_topics);
    const weak_topics: string[] = toArray(session.weak_topics);
    const subject_scores = session.subject_scores ?? {};

    let comparison: any = null;
    if (session.student_id && session.created_at) {
      const { data: prevSessions } = await supabase
        .from("student_sessions")
        .select("test_session_id, total_score, accuracy_percent, avg_time_per_question, subject_scores, strong_topics, weak_topics, created_at")
        .eq("student_id", session.student_id)
        .lt("created_at", session.created_at)
        .order("created_at", { ascending: false })
        .limit(1);

      const prev = prevSessions?.[0];
      if (prev && prev.accuracy_percent != null) {
        const accDiff = accuracy_percent - prev.accuracy_percent;
        const speedDiff = avg_time_per_question - (prev.avg_time_per_question ?? 0);

        const subjectComparison: Record<string, any> = {};
        for (const [subj, curr] of Object.entries(subject_scores as Record<string, any>)) {
          const prevSubj = (prev.subject_scores as any)?.[subj];
          const currPct = curr.total > 0 ? (curr.correct / curr.total) * 100 : 0;
          const prevPct = prevSubj && prevSubj.total > 0 ? (prevSubj.correct / prevSubj.total) * 100 : null;
          subjectComparison[subj] = {
            current: curr,
            previous: prevSubj ?? null,
            percent_change: prevPct != null ? currPct - prevPct : null,
          };
        }

        const prevWeak: string[] = toArray(prev.weak_topics);
        comparison = {
          previous_session_id: prev.test_session_id,
          accuracy_change: accDiff,
          speed_change: speedDiff,
          subject_comparison: subjectComparison,
          new_strong_topics: strong_topics.filter((t: string) => prevWeak.includes(t)),
          still_weak_topics: weak_topics.filter((t: string) => prevWeak.includes(t)),
        };
      }
    }

    res.json({
      session: { ...session, responses: enriched_responses },
      accuracy_percent,
      avg_time_per_question,
      strong_topics,
      weak_topics,
      subject_scores,
      comparison,
    });
  } catch (err) {
    req.log.error({ err }, "Failed to fetch session report");
    res.status(500).json({ error: "Failed to fetch session report" });
  }
});

export default router;
