import { Router } from "express";
import { createClient } from "@supabase/supabase-js";
import { requireAuth } from "../middlewares/supabaseAuth.js";
import { stripSensitiveList } from "../lib/sanitize.js";

const router = Router();
const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_KEY!);

function shuffle<T>(arr: T[]): T[] {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

router.get("/:examType", async (req, res) => {
  const examType = req.params.examType.toUpperCase().replace(/[^A-Z0-9_-]/g, "").substring(0, 30);
  try {
    const { data, error } = await supabase
      .from("exam_patterns")
      .select("*")
      .eq("exam_type", examType);

    if (error) throw error;
    res.json(data ?? []);
  } catch (err) {
    req.log.error({ err }, "Failed to fetch patterns");
    res.status(500).json({ error: "Failed to fetch exam patterns" });
  }
});

router.post("/", requireAuth, async (req, res) => {
  try {
    const { exam_type, subject, topic, weightage_percent, avg_questions } = req.body;
    if (!exam_type || !subject || !topic) {
      return res.status(400).json({ error: "exam_type, subject, topic are required" });
    }
    if (typeof exam_type !== "string" || typeof subject !== "string" || typeof topic !== "string") {
      return res.status(400).json({ error: "exam_type, subject, topic must be strings" });
    }

    const { data, error } = await supabase
      .from("exam_patterns")
      .upsert(
        {
          exam_type: exam_type.toUpperCase().substring(0, 30),
          subject: subject.substring(0, 100),
          topic: topic.substring(0, 200),
          weightage_percent: Math.min(100, Math.max(0, weightage_percent ?? 0)),
          avg_questions: Math.min(200, Math.max(0, avg_questions ?? 0)),
        },
        { onConflict: "exam_type,subject,topic" }
      )
      .select()
      .single();

    if (error) throw error;
    res.json(data);
  } catch (err) {
    req.log.error({ err }, "Failed to save pattern");
    res.status(500).json({ error: "Failed to save exam pattern" });
  }
});

router.post("/seed", requireAuth, async (req, res) => {
  try {
    const patterns = req.body.patterns;
    if (!Array.isArray(patterns) || patterns.length === 0) {
      return res.status(400).json({ error: "patterns array required" });
    }
    if (patterns.length > 100) {
      return res.status(400).json({ error: "Maximum 100 patterns per seed request" });
    }

    const { data, error } = await supabase
      .from("exam_patterns")
      .upsert(patterns)
      .select();

    if (error) throw error;
    res.json({ inserted: data?.length ?? 0 });
  } catch (err) {
    req.log.error({ err }, "Failed to seed patterns");
    res.status(500).json({ error: "Failed to seed patterns" });
  }
});

router.get("/:examType/generate", requireAuth, async (req, res) => {
  const examType = req.params.examType.toUpperCase().replace(/[^A-Z0-9_-]/g, "").substring(0, 30);
  const totalQuestions = Math.max(1, Math.min(100, parseInt(req.query.total as string) || 15));

  try {
    const { data: patterns, error: pErr } = await supabase
      .from("exam_patterns")
      .select("*")
      .eq("exam_type", examType);

    if (pErr) throw pErr;
    if (!patterns || patterns.length === 0) {
      return res.status(404).json({ error: "No patterns found for this exam type" });
    }

    const totalWeight = patterns.reduce((s, p) => s + p.weightage_percent, 0);

    const { data: allQuestions, error: qErr } = await supabase
      .from("golden_questions")
      .select("*");

    if (qErr) throw qErr;

    const byTopic: Record<string, any[]> = {};
    for (const q of allQuestions ?? []) {
      const key = `${q.subject}::${q.topic}`;
      if (!byTopic[key]) byTopic[key] = [];
      byTopic[key].push(q);
    }

    const selected: any[] = [];
    for (const p of patterns) {
      const count = Math.max(1, Math.round((p.weightage_percent / totalWeight) * totalQuestions));
      const key = `${p.subject}::${p.topic}`;
      const pool = shuffle([...(byTopic[key] ?? [])]);
      selected.push(...pool.slice(0, count));
    }

    res.set("Cache-Control", "no-store");
    res.json(stripSensitiveList(shuffle(selected).slice(0, totalQuestions)));
  } catch (err) {
    req.log.error({ err }, "Failed to generate pattern test");
    res.status(500).json({ error: "Failed to generate pattern-based test" });
  }
});

export default router;
