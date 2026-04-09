-- ============================================================
-- EAMCET Prep Platform — Vector Embeddings Migration
--
-- IMPORTANT: Before running this script, enable the pgvector
-- extension in your Supabase dashboard:
--   Database → Extensions → search "vector" → toggle ON
--
-- Then run this entire script in: SQL Editor
-- ============================================================

-- Confirm the extension is active (will error if not enabled in dashboard)
CREATE EXTENSION IF NOT EXISTS vector WITH SCHEMA extensions;

-- Allow the vector type to be used without schema prefix
SET search_path TO public, extensions;

-- ============================================================
-- golden_questions: add ai_explanation + question embedding
-- ============================================================

ALTER TABLE golden_questions
  ADD COLUMN IF NOT EXISTS ai_explanation TEXT;

ALTER TABLE golden_questions
  ADD COLUMN IF NOT EXISTS question_embedding extensions.vector(1536);

-- ============================================================
-- student_sessions: add session embedding
-- ============================================================

ALTER TABLE student_sessions
  ADD COLUMN IF NOT EXISTS session_embedding extensions.vector(1536);

-- ============================================================
-- HNSW indexes for fast cosine similarity search
-- ============================================================

CREATE INDEX IF NOT EXISTS golden_questions_embedding_idx
  ON golden_questions
  USING hnsw (question_embedding extensions.vector_cosine_ops);

CREATE INDEX IF NOT EXISTS student_sessions_embedding_idx
  ON student_sessions
  USING hnsw (session_embedding extensions.vector_cosine_ops);

-- ============================================================
-- Helper: find the N most similar questions to a given vector
--
-- Example usage:
--   SELECT * FROM find_similar_questions('[0.1, 0.2, ...]'::extensions.vector, 5, 'EAMCET_MATH_001');
-- ============================================================

CREATE OR REPLACE FUNCTION find_similar_questions(
  query_embedding extensions.vector(1536),
  match_count     INT     DEFAULT 5,
  exclude_id      TEXT    DEFAULT NULL
)
RETURNS TABLE (
  question_id     TEXT,
  actual_question TEXT,
  topic           TEXT,
  subject         TEXT,
  difficulty_tag  TEXT,
  similarity      FLOAT
)
LANGUAGE sql STABLE AS $$
  SELECT
    question_id,
    actual_question,
    topic,
    subject,
    difficulty_tag,
    1 - (question_embedding <=> query_embedding) AS similarity
  FROM golden_questions
  WHERE question_embedding IS NOT NULL
    AND (exclude_id IS NULL OR question_id != exclude_id)
  ORDER BY question_embedding <=> query_embedding
  LIMIT match_count;
$$;

-- ============================================================
-- Verify: check columns were added correctly
-- ============================================================

SELECT
  column_name,
  data_type,
  udt_name
FROM information_schema.columns
WHERE table_name IN ('golden_questions', 'student_sessions')
  AND column_name IN ('ai_explanation', 'question_embedding', 'session_embedding')
ORDER BY table_name, column_name;
