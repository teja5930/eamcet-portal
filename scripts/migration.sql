-- ============================================
-- EAMCET Prep Platform — Database Migration
-- Safe: Only ADD operations, no DELETE/DROP
-- ============================================

-- 1. Add PYQ columns to golden_questions (NO existing data is changed)
ALTER TABLE golden_questions ADD COLUMN IF NOT EXISTS year_appearances TEXT[] DEFAULT '{}';
ALTER TABLE golden_questions ADD COLUMN IF NOT EXISTS appearance_count INTEGER DEFAULT 0;

-- 2. Create student_credits table
CREATE TABLE IF NOT EXISTS student_credits (
  id BIGSERIAL PRIMARY KEY,
  user_id TEXT UNIQUE NOT NULL,
  plan_type TEXT NOT NULL DEFAULT 'free',
  tests_total INTEGER NOT NULL DEFAULT 2,
  tests_used INTEGER NOT NULL DEFAULT 0,
  razorpay_order_id TEXT,
  razorpay_payment_id TEXT,
  plan_start TIMESTAMPTZ DEFAULT NOW(),
  plan_expiry TIMESTAMPTZ,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 3. Create exam_patterns table
CREATE TABLE IF NOT EXISTS exam_patterns (
  id BIGSERIAL PRIMARY KEY,
  exam_type TEXT NOT NULL,
  subject TEXT NOT NULL,
  topic TEXT NOT NULL,
  weightage_percent FLOAT NOT NULL DEFAULT 0,
  avg_questions INTEGER NOT NULL DEFAULT 0,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 4. Create institutions table
CREATE TABLE IF NOT EXISTS institutions (
  id BIGSERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  code TEXT UNIQUE NOT NULL,
  admin_user_id TEXT NOT NULL,
  state TEXT,
  location TEXT,
  student_limit INTEGER NOT NULL DEFAULT 50,
  plan_type TEXT NOT NULL DEFAULT 'semester',
  plan_expiry TIMESTAMPTZ,
  amount_paid INTEGER NOT NULL DEFAULT 0,
  is_active BOOLEAN NOT NULL DEFAULT true,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 5. Create institution_members table
CREATE TABLE IF NOT EXISTS institution_members (
  id BIGSERIAL PRIMARY KEY,
  institution_id BIGINT NOT NULL REFERENCES institutions(id) ON DELETE CASCADE,
  user_id TEXT NOT NULL,
  role TEXT NOT NULL DEFAULT 'student',
  joined_at TIMESTAMPTZ DEFAULT NOW(),
  UNIQUE(institution_id, user_id)
);

-- 6. Indexes
CREATE INDEX IF NOT EXISTS idx_student_credits_user ON student_credits(user_id);
CREATE INDEX IF NOT EXISTS idx_exam_patterns_type ON exam_patterns(exam_type, subject);
CREATE INDEX IF NOT EXISTS idx_institutions_code ON institutions(code);
CREATE INDEX IF NOT EXISTS idx_institution_members_inst ON institution_members(institution_id);
CREATE INDEX IF NOT EXISTS idx_institution_members_user ON institution_members(user_id);