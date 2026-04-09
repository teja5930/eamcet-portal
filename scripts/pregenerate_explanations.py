"""
Pre-generate AI explanations for all EAMCET questions.

Fetches all questions from Supabase that don't have an ai_explanation yet,
generates one using the configured AI provider, and saves it back.

Supports multiple providers via AI_PROVIDER env var:
  - "openai" (default) — uses OPEN_API_KEY
  - "gemini" — uses GEMINI_API_KEY

Usage:
  python3 scripts/pregenerate_explanations.py

Optional env vars:
  AI_PROVIDER — "openai" or "gemini" (default: openai)
  AI_MODEL — override model name (default: gpt-4o-mini / gemini-2.0-flash)
"""

import os
import sys
import time

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")
AI_PROVIDER = os.environ.get("AI_PROVIDER", "openai").lower()

if not SUPABASE_KEY:
    print("SUPABASE_KEY not set.")
    sys.exit(1)

from supabase import create_client
sb = create_client(SUPABASE_URL, SUPABASE_KEY)

BATCH_SIZE = 100


def create_ai_client():
    if AI_PROVIDER == "openai":
        api_key = os.environ.get("OPEN_API_KEY")
        if not api_key:
            print("OPEN_API_KEY not set. Add it in Replit Secrets.")
            sys.exit(1)
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        model = os.environ.get("AI_MODEL", "gpt-4o-mini")
        print(f"Using OpenAI ({model})")

        def generate(prompt):
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=800,
            )
            return response.choices[0].message.content or "Unable to generate explanation."
        return generate

    elif AI_PROVIDER == "gemini":
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            print("GEMINI_API_KEY not set. Add it in Replit Secrets.")
            sys.exit(1)
        from google import genai
        client = genai.Client(api_key=api_key)
        model = os.environ.get("AI_MODEL", "gemini-2.0-flash")
        print(f"Using Gemini ({model})")

        def generate(prompt):
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config={"max_output_tokens": 800},
            )
            return response.text or "Unable to generate explanation."
        return generate

    else:
        print(f"Unknown AI_PROVIDER: {AI_PROVIDER}. Use 'openai' or 'gemini'.")
        sys.exit(1)


def fetch_questions_without_explanation(offset=0):
    result = sb.table("golden_questions") \
        .select("question_id, question_text, option_a, option_b, option_c, option_d, correct_option, topic, subject") \
        .is_("ai_explanation", "null") \
        .range(offset, offset + BATCH_SIZE - 1) \
        .execute()
    return result.data or []


def build_prompt(q):
    options = [q.get("option_a", ""), q.get("option_b", ""), q.get("option_c", ""), q.get("option_d", "")]
    correct_idx = q.get("correct_option", 1)
    correct_text = options[correct_idx - 1] if 1 <= correct_idx <= 4 else options[0]
    subject = q.get("subject", "Science")
    topic = q.get("topic", subject or "General")

    options_str = "\n".join(f"{i+1}. {o}" for i, o in enumerate(options))

    return f"""You are an expert EAMCET {subject} tutor. Explain the solution to this question.

Question: {q['question_text']}
Topic: {topic}
Options:
{options_str}

Correct answer: Option {correct_idx} — "{correct_text}"

Provide a clear, concise step-by-step solution (max 5 steps). Use simple language suitable for an engineering entrance exam student. Focus on the method, not just the answer. Format each step starting with "Step N:" on a new line."""


def save_explanation(question_id, explanation):
    sb.table("golden_questions") \
        .update({"ai_explanation": explanation}) \
        .eq("question_id", question_id) \
        .execute()


def main():
    generate = create_ai_client()

    print("Fetching questions without explanations...")
    offset = 0
    total_generated = 0
    total_failed = 0

    while True:
        questions = fetch_questions_without_explanation(offset)
        if not questions:
            break

        remaining = len(questions)
        print(f"\nBatch: {remaining} questions starting at offset {offset}")

        for i, q in enumerate(questions):
            qid = q["question_id"]
            subject = q.get("subject", "?")
            topic = q.get("topic", "?")
            print(f"  [{total_generated + total_failed + 1}] {subject}/{topic} ({qid[:8]}...) ", end="", flush=True)

            try:
                prompt = build_prompt(q)
                explanation = generate(prompt)
                save_explanation(qid, explanation)
                total_generated += 1
                print("OK")
            except Exception as e:
                total_failed += 1
                print(f"FAILED: {e}")

            time.sleep(0.5)

        if remaining < BATCH_SIZE:
            break
        offset += BATCH_SIZE

    print(f"\nDone! Generated: {total_generated}, Failed: {total_failed}")
    if total_failed > 0:
        print("Re-run the script to retry failed questions.")


if __name__ == "__main__":
    main()
