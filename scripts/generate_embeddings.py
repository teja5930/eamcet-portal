"""
Generate and store vector embeddings for all questions in golden_questions.

Requirements:
  - OPENAI_API_KEY set in environment
  - The add_embeddings.sql migration must have been run first

Usage:
  OPENAI_API_KEY=sk-... python3 scripts/generate_embeddings.py
"""

import os
import time
from openai import OpenAI
from supabase import create_client, Client

SUPABASE_URL = os.environ.get("SUPABASE_URL", "https://ucipqjzpoaovpjjnopfb.supabase.co")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")

if not OPENAI_API_KEY:
    raise SystemExit("ERROR: OPENAI_API_KEY is not set. Run:\n  OPENAI_API_KEY=sk-... python3 scripts/generate_embeddings.py")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
openai_client = OpenAI(api_key=OPENAI_API_KEY)

EMBEDDING_MODEL = "text-embedding-3-small"  # 1536 dims, very cost-efficient


def build_question_text(q: dict) -> str:
    options_text = "\n".join(q.get("options", []))
    return (
        f"Topic: {q.get('topic', '')}\n"
        f"Subject: {q.get('subject', '')}\n"
        f"Difficulty: {q.get('difficulty_tag', '')}\n"
        f"Question: {q.get('actual_question', '')}\n"
        f"Options:\n{options_text}"
    )


def get_embedding(text: str) -> list:
    response = openai_client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text.replace("\n", " "),
    )
    return response.data[0].embedding


def main():
    print("Fetching questions from Supabase...")
    result = supabase.from_("golden_questions").select("*").execute()
    questions = result.data or []
    print(f"Found {len(questions)} questions\n")

    skipped = 0
    updated = 0
    failed = 0

    for i, q in enumerate(questions, 1):
        qid = q["question_id"]

        if q.get("question_embedding") is not None:
            print(f"[{i}/{len(questions)}] {qid} — already embedded, skipping")
            skipped += 1
            continue

        print(f"[{i}/{len(questions)}] {qid} — generating...", end=" ", flush=True)

        try:
            text = build_question_text(q)
            embedding = get_embedding(text)

            supabase.from_("golden_questions").update(
                {"question_embedding": embedding}
            ).eq("question_id", qid).execute()

            print("✓")
            updated += 1
            time.sleep(0.2)

        except Exception as e:
            print(f"✗  ({e})")
            failed += 1

    print(f"\n{'='*50}")
    print(f"Done: {updated} embedded, {skipped} skipped, {failed} failed")
    if failed == 0:
        print("All questions are ready for semantic similarity search!")


if __name__ == "__main__":
    main()
