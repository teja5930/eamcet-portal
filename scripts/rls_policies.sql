-- ============================================
-- RLS Policies + Dev User Seeding
-- Run this in Supabase SQL Editor
-- ============================================

-- STUDENT_CREDITS
ALTER TABLE student_credits ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users can view own credits" ON student_credits FOR SELECT USING (auth.uid()::text = user_id);
CREATE POLICY "Users can insert own credits" ON student_credits FOR INSERT WITH CHECK (auth.uid()::text = user_id);
CREATE POLICY "Users can update own credits" ON student_credits FOR UPDATE USING (auth.uid()::text = user_id);
CREATE POLICY "Service role full access credits" ON student_credits FOR ALL USING (auth.role() = 'service_role');

-- EXAM_PATTERNS
ALTER TABLE exam_patterns ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Anyone can read patterns" ON exam_patterns FOR SELECT USING (true);
CREATE POLICY "Service role full access patterns" ON exam_patterns FOR ALL USING (auth.role() = 'service_role');

-- INSTITUTIONS
ALTER TABLE institutions ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Anyone can read active institutions" ON institutions FOR SELECT USING (is_active = true);
CREATE POLICY "Service role full access institutions" ON institutions FOR ALL USING (auth.role() = 'service_role');

-- INSTITUTION_MEMBERS
ALTER TABLE institution_members ENABLE ROW LEVEL SECURITY;
CREATE POLICY "Users can view own membership" ON institution_members FOR SELECT USING (auth.uid()::text = user_id);
CREATE POLICY "Service role full access members" ON institution_members FOR ALL USING (auth.role() = 'service_role');

-- ============================================
-- DEV USER SEEDING: Give all 3 users Pro access
-- ============================================
INSERT INTO student_credits (user_id, plan_type, tests_total, tests_used, plan_start, plan_expiry)
VALUES
  ('b09ab62b-8261-442f-837a-7ed5191f4acd', 'pro', 9999, 0, NOW(), '2027-12-31'),
  ('968c4370-61c1-472d-b873-7c3b8a6faa06', 'pro', 9999, 0, NOW(), '2027-12-31'),
  ('6eb814d4-fb25-4e6f-ae83-e338f4465bfb', 'pro', 9999, 0, NOW(), '2027-12-31')
ON CONFLICT (user_id) DO UPDATE SET
  plan_type = 'pro',
  tests_total = 9999,
  tests_used = 0,
  plan_expiry = '2027-12-31',
  updated_at = NOW();
