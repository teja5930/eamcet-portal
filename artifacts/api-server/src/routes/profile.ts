import { Router } from "express";
import { createClient } from "@supabase/supabase-js";
import { requireAuth } from "../middlewares/supabaseAuth.js";
import { validateBody, profileSchema } from "../middlewares/validate.js";

const router = Router();

const supabase = createClient(
  process.env.SUPABASE_URL!,
  process.env.SUPABASE_KEY!
);

function sanitize(val: string, maxLen = 200): string {
  return val.replace(/[<>]/g, "").trim().substring(0, maxLen);
}

router.get("/", requireAuth, async (req, res) => {
  const userId = (req as any).userId;

  const { data, error } = await supabase
    .from("student_profiles")
    .select("*")
    .eq("user_id", userId)
    .single();

  if (error && error.code !== "PGRST116") {
    return res.status(500).json({ error: error.message });
  }

  return res.json({ profile: data || null });
});

router.post("/", requireAuth, validateBody(profileSchema), async (req, res) => {
  const userId = (req as any).userId;
  const { exam_type, college_name, state, location } = req.body;

  const { data, error } = await supabase
    .from("student_profiles")
    .upsert(
      {
        user_id: userId,
        exam_type: sanitize(exam_type || "EAMCET", 50),
        college_name: sanitize(college_name, 300),
        state: sanitize(state, 100),
        location: sanitize(location, 200),
        updated_at: new Date().toISOString(),
      },
      { onConflict: "user_id" }
    )
    .select()
    .single();

  if (error) return res.status(500).json({ error: error.message });

  return res.json({ profile: data });
});

export default router;
