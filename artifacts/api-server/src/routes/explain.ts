import { Router } from "express";
import { createClient } from "@supabase/supabase-js";
import { getAIProvider } from "../lib/ai-provider.js";
import { requireAuth } from "../middlewares/supabaseAuth.js";
import { aiLimiter } from "../middlewares/rateLimiter.js";
import { validateBody, explainSchema } from "../middlewares/validate.js";

const router = Router();

const supabase = createClient(
  process.env.SUPABASE_URL!,
  process.env.SUPABASE_KEY!
);

router.post("/", requireAuth, aiLimiter, validateBody(explainSchema), async (req, res) => {
  const { question_id, question, options, correct_answer, selected_option, topic, subject } = req.body;

  if (question_id) {
    try {
      const { data, error } = await supabase
        .from("golden_questions")
        .select("ai_explanation")
        .eq("question_id", question_id)
        .single();

      if (!error && data?.ai_explanation) {
        req.log.info({ question_id }, "AI explanation served from cache");
        res.json({ explanation: data.ai_explanation, cached: true });
        return;
      }
    } catch {
    }
  }

  const correctOptionText = options[correct_answer - 1];
  const selectedOptionText = options[selected_option - 1];

  const prompt = `You are an expert EAMCET ${subject || "Science"} tutor. A student answered the following question incorrectly.

Question: ${question}
Topic: ${topic || subject || "General"}
Options:
${options.map((o: string, i: number) => `${i + 1}. ${o}`).join("\n")}

Student selected: Option ${selected_option} — "${selectedOptionText}"
Correct answer: Option ${correct_answer} — "${correctOptionText}"

Provide a clear, concise step-by-step solution (max 5 steps). Use simple language suitable for an engineering entrance exam student. Focus on the method, not just the answer. Format each step starting with "Step N:" on a new line.`;

  try {
    const provider = getAIProvider();
    const explanation = await provider.generate(prompt);

    req.log.info({ question_id, provider: provider.name }, "AI explanation generated");

    if (question_id) {
      supabase
        .from("golden_questions")
        .update({ ai_explanation: explanation })
        .eq("question_id", question_id)
        .then(({ error }) => {
          if (error) {
            req.log.warn({ error, question_id }, "Could not cache AI explanation");
          } else {
            req.log.info({ question_id }, "AI explanation cached successfully");
          }
        });
    }

    res.json({ explanation, cached: false });
  } catch (err) {
    req.log.error({ err }, "Failed to generate AI explanation");
    res.status(500).json({ error: "Failed to generate explanation" });
  }
});

export default router;
