"""
EAMCET Question Generator using Gemini AI
Generates and uploads questions to Supabase golden_questions table.

Usage:
  python3 scripts/generate_questions_gemini.py

Requires:
  GEMINI_API_KEY env var (your Google AI Studio key)
  SUPABASE_KEY env var (already set)
"""

import os
import json
import time
import re
from supabase import create_client

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("❌ GEMINI_API_KEY not set. Add it in Replit Secrets.")
    exit(1)

from google import genai
from google.genai import types

client = genai.Client(api_key=GEMINI_API_KEY)
sb = create_client(SUPABASE_URL, SUPABASE_KEY)

# ─────────────────────────────────────────────────────────────
# EAMCET Syllabus Topics
# ─────────────────────────────────────────────────────────────

PHYSICS_TOPICS = [
    ("Laws of Motion", "Medium"),
    ("Work, Energy and Power", "Medium"),
    ("Rotational Motion", "Hard"),
    ("Gravitation", "Medium"),
    ("Properties of Matter", "Medium"),
    ("Thermodynamics", "Hard"),
    ("Kinetic Theory of Gases", "Medium"),
    ("Oscillations and Waves", "Medium"),
    ("Electrostatics", "Hard"),
    ("Current Electricity", "Medium"),
    ("Magnetic Effects of Current", "Hard"),
    ("Electromagnetic Induction", "Hard"),
    ("Optics: Ray Optics", "Medium"),
    ("Optics: Wave Optics", "Hard"),
    ("Modern Physics: Photoelectric Effect", "Medium"),
    ("Modern Physics: Nuclear Physics", "Hard"),
    ("Semiconductor Devices", "Medium"),
    ("Units and Measurements", "Easy"),
    ("Motion in a Straight Line", "Easy"),
    ("Motion in a Plane", "Medium"),
]

CHEMISTRY_TOPICS = [
    ("Atomic Structure", "Medium"),
    ("Chemical Bonding", "Medium"),
    ("States of Matter", "Medium"),
    ("Thermodynamics", "Hard"),
    ("Chemical Equilibrium", "Hard"),
    ("Ionic Equilibrium", "Hard"),
    ("Electrochemistry", "Hard"),
    ("Chemical Kinetics", "Hard"),
    ("Solutions", "Medium"),
    ("Surface Chemistry", "Medium"),
    ("General Principles of Metallurgy", "Medium"),
    ("P-Block Elements: Group 15", "Medium"),
    ("P-Block Elements: Group 16", "Medium"),
    ("P-Block Elements: Group 17 and 18", "Medium"),
    ("D and F Block Elements", "Hard"),
    ("Coordination Compounds", "Hard"),
    ("Organic Chemistry: Basic Concepts", "Medium"),
    ("Hydrocarbons: Alkanes and Alkenes", "Medium"),
    ("Hydrocarbons: Alkynes and Aromatic", "Hard"),
    ("Alcohols, Phenols and Ethers", "Medium"),
    ("Aldehydes, Ketones and Carboxylic Acids", "Hard"),
    ("Amines", "Hard"),
    ("Polymers", "Easy"),
    ("Biomolecules", "Medium"),
    ("Environmental Chemistry", "Easy"),
]

MATH_TOPICS = [
    ("Vectors: Dot and Cross Product", "Medium"),
    ("3D Geometry: Lines and Planes", "Hard"),
    ("Differential Equations", "Hard"),
    ("Binomial Theorem", "Medium"),
    ("Mathematical Induction", "Easy"),
    ("Pair of Straight Lines", "Medium"),
    ("Hyperbola", "Hard"),
    ("Ellipse", "Hard"),
    ("Parabola", "Medium"),
    ("Inverse Trigonometric Functions", "Medium"),
    ("Properties of Triangles", "Hard"),
    ("Probability: Conditional", "Hard"),
    ("Random Variables", "Hard"),
    ("Definite Integrals", "Hard"),
    ("Indefinite Integrals: Advanced", "Hard"),
]

# ─────────────────────────────────────────────────────────────
# Fetch existing question IDs to avoid duplicates
# ─────────────────────────────────────────────────────────────

def get_existing_ids():
    r = sb.from_("golden_questions").select("question_id").execute()
    return {row["question_id"] for row in r.data}

# ─────────────────────────────────────────────────────────────
# Generate questions using Gemini
# ─────────────────────────────────────────────────────────────

PROMPT_TEMPLATE = """Generate exactly {count} multiple-choice questions for EAMCET (Engineering entrance exam) on the topic: "{topic}" (Subject: {subject}).

Rules:
- Each question must have exactly 4 options labeled 1), 2), 3), 4)
- correct_answer is the NUMBER of the correct option (1, 2, 3, or 4)
- Questions must be appropriate for {difficulty} difficulty level
- All questions must be factually correct and unambiguous
- Do NOT repeat questions from common examples — make them original and varied

Return ONLY a valid JSON array with this exact structure (no markdown, no explanation):
[
  {{
    "actual_question": "question text here",
    "options": ["1) option A", "2) option B", "3) option C", "4) option D"],
    "correct_answer": 2,
    "topic": "{topic}",
    "difficulty_tag": "{difficulty}"
  }}
]"""

def generate_questions(subject, topic, difficulty, count=5, retries=3):
    prompt = PROMPT_TEMPLATE.format(
        count=count,
        topic=topic,
        subject=subject,
        difficulty=difficulty
    )
    for attempt in range(retries):
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    max_output_tokens=8192,
                    temperature=0.7,
                )
            )
            text = response.text.strip()
            text = re.sub(r"^```(?:json)?\s*", "", text)
            text = re.sub(r"\s*```$", "", text)
            questions = json.loads(text)
            if isinstance(questions, list):
                return questions
        except json.JSONDecodeError as e:
            print(f"    ⚠️  JSON parse error (attempt {attempt+1}/{retries}): {e}")
            time.sleep(2)
        except Exception as e:
            print(f"    ⚠️  API error (attempt {attempt+1}/{retries}): {e}")
            time.sleep(5)
    return []

# ─────────────────────────────────────────────────────────────
# Upload questions
# ─────────────────────────────────────────────────────────────

def upload_questions(questions):
    if not questions:
        return 0
    try:
        r = sb.from_("golden_questions").insert(questions).execute()
        return len(r.data)
    except Exception as e:
        print(f"    ❌ Upload error: {e}")
        return 0

# ─────────────────────────────────────────────────────────────
# Main runner
# ─────────────────────────────────────────────────────────────

def run(subject, topics, prefix, questions_per_topic=5):
    print(f"\n{'='*60}")
    print(f"  Generating {subject} questions")
    print(f"{'='*60}")

    existing_ids = get_existing_ids()

    # Find the next available ID number for this prefix
    existing_nums = set()
    for qid in existing_ids:
        if qid.startswith(prefix):
            try:
                existing_nums.add(int(qid.replace(prefix, "")))
            except:
                pass
    counter = max(existing_nums, default=0) + 1

    total_uploaded = 0

    for topic, difficulty in topics:
        print(f"\n  📘 {topic} ({difficulty})")
        raw = generate_questions(subject, topic, difficulty, count=questions_per_topic)

        batch = []
        for q in raw:
            if not all(k in q for k in ["actual_question", "options", "correct_answer"]):
                print(f"    ⚠️  Skipping malformed question")
                continue
            if len(q["options"]) != 4:
                print(f"    ⚠️  Skipping question with wrong option count")
                continue

            qid = f"{prefix}{str(counter).zfill(3)}"
            while qid in existing_ids:
                counter += 1
                qid = f"{prefix}{str(counter).zfill(3)}"

            batch.append({
                "question_id": qid,
                "actual_question": q["actual_question"],
                "options": q["options"],
                "correct_answer": int(q["correct_answer"]),
                "subject": subject,
                "topic": q.get("topic", topic),
                "difficulty_tag": q.get("difficulty_tag", difficulty),
            })
            existing_ids.add(qid)
            counter += 1

        uploaded = upload_questions(batch)
        total_uploaded += uploaded
        print(f"    ✅ {uploaded}/{len(raw)} questions uploaded")
        time.sleep(1)  # Rate limiting

    print(f"\n  🎉 {subject} done: {total_uploaded} questions added")
    return total_uploaded


if __name__ == "__main__":
    print("🚀 EAMCET Question Generator — Powered by Gemini")
    print(f"   Current DB total will be shown below...\n")

    r = sb.from_("golden_questions").select("subject", count="exact").execute()
    from collections import Counter
    counts = Counter(q["subject"] for q in r.data)
    print(f"   Current questions: {r.count} total")
    for s, c in sorted(counts.items()):
        print(f"     {s}: {c}")

    print("\nWhat would you like to generate?")
    print("  1) Physics only")
    print("  2) Chemistry only")
    print("  3) Mathematics only")
    print("  4) All subjects")
    choice = input("\nEnter choice (1-4): ").strip()

    questions_per_topic = input("Questions per topic (default 5, max 10): ").strip()
    questions_per_topic = int(questions_per_topic) if questions_per_topic.isdigit() else 5
    questions_per_topic = min(max(questions_per_topic, 1), 10)

    grand_total = 0

    if choice in ("1", "4"):
        grand_total += run("Physics", PHYSICS_TOPICS, "EAMCET_PHY_", questions_per_topic)

    if choice in ("2", "4"):
        grand_total += run("Chemistry", CHEMISTRY_TOPICS, "EAMCET_CHEM_", questions_per_topic)

    if choice in ("3", "4"):
        grand_total += run("Mathematics", MATH_TOPICS, "EAMCET_MATH_", questions_per_topic)

    print(f"\n{'='*60}")
    print(f"  ✅ DONE — {grand_total} questions added to database")
    print(f"{'='*60}")
