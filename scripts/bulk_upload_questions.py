from supabase import create_client, Client

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

questions = [
    {
        "question_id": "EAMCET_MATH_001",
        "actual_question": "If A = {1, 2, 3} and B = {3, 4, 5}, then A ∩ B is",
        "options": [
            "1) {1, 2, 3, 4, 5}",
            "2) {3}",
            "3) {1, 2}",
            "4) {4, 5}"
        ],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Sets: Intersection",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_MATH_002",
        "actual_question": "The value of sin(30°) + cos(60°) is",
        "options": [
            "1) 0",
            "2) 1",
            "3) √3/2",
            "4) 1/2"
        ],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Trigonometry: Basic Values",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_MATH_003",
        "actual_question": "If f(x) = x² + 2x + 1, then f(2) is",
        "options": [
            "1) 7",
            "2) 8",
            "3) 9",
            "4) 10"
        ],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Functions: Evaluation",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_MATH_004",
        "actual_question": "The slope of the line joining points (2, 3) and (4, 7) is",
        "options": [
            "1) 1",
            "2) 2",
            "3) 3",
            "4) 4"
        ],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Slope",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_MATH_005",
        "actual_question": "The derivative of x³ with respect to x is",
        "options": [
            "1) x²",
            "2) 2x²",
            "3) 3x²",
            "4) 3x³"
        ],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Calculus: Differentiation",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_MATH_006",
        "actual_question": "∫ 2x dx is equal to",
        "options": [
            "1) x + C",
            "2) x² + C",
            "3) 2x² + C",
            "4) 2 + C"
        ],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Calculus: Integration",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_MATH_007",
        "actual_question": "The number of ways of arranging 4 letters from the word 'MATHS' is",
        "options": [
            "1) 60",
            "2) 120",
            "3) 240",
            "4) 360"
        ],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Permutations & Combinations",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATH_008",
        "actual_question": "If the roots of x² - 5x + 6 = 0 are α and β, then α + β is",
        "options": [
            "1) 5",
            "2) 6",
            "3) -5",
            "4) -6"
        ],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Quadratic Equations: Sum of Roots",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_MATH_009",
        "actual_question": "The general term of an AP is 3n + 2. The common difference is",
        "options": [
            "1) 2",
            "2) 3",
            "3) 5",
            "4) 1"
        ],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Sequences & Series: Arithmetic Progression",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_MATH_010",
        "actual_question": "The modulus of the complex number 3 + 4i is",
        "options": [
            "1) 3",
            "2) 4",
            "3) 5",
            "4) 7"
        ],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Complex Numbers: Modulus",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_MATH_011",
        "actual_question": "lim(x→0) (sin x / x) is equal to",
        "options": [
            "1) 0",
            "2) ∞",
            "3) 1",
            "4) -1"
        ],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Calculus: Limits",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATH_012",
        "actual_question": "The determinant of the matrix [[2, 3], [1, 4]] is",
        "options": [
            "1) 5",
            "2) 8",
            "3) 11",
            "4) 14"
        ],
        "correct_answer": 1,
        "subject": "Mathematics",
        "topic": "Matrices & Determinants",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_MATH_013",
        "actual_question": "In how many ways can 3 boys and 2 girls be seated in a row so that no two girls are adjacent?",
        "options": [
            "1) 12",
            "2) 24",
            "3) 36",
            "4) 48"
        ],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Permutations & Combinations: Arrangement with Restrictions",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATH_014",
        "actual_question": "The probability of getting a head when a fair coin is tossed twice is",
        "options": [
            "1) 1/4",
            "2) 1/2",
            "3) 3/4",
            "4) 1"
        ],
        "correct_answer": 3,
        "subject": "Mathematics",
        "topic": "Probability: Basic Events",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_MATH_015",
        "actual_question": "The equation of a circle with centre (0,0) and radius 5 is",
        "options": [
            "1) x² + y² = 10",
            "2) x² + y² = 25",
            "3) x + y = 5",
            "4) x² - y² = 25"
        ],
        "correct_answer": 2,
        "subject": "Mathematics",
        "topic": "Coordinate Geometry: Circle",
        "difficulty_tag": "Easy"
    }
]

def bulk_upload():
    print(f"Uploading {len(questions)} questions to Supabase...")

    # Skip any that already exist to avoid duplicate errors
    existing_response = supabase.table("golden_questions").select("question_id").execute()
    existing_ids = {row["question_id"] for row in existing_response.data}

    new_questions = [q for q in questions if q["question_id"] not in existing_ids]

    if not new_questions:
        print("All questions already exist in the database. Nothing to upload.")
        return

    try:
        response = supabase.table("golden_questions").insert(new_questions).execute()
        print(f"\n✅ Successfully uploaded {len(response.data)} new questions!")
        for q in response.data:
            print(f"  - [{q['difficulty_tag']}] {q['question_id']}: {q['topic']}")
    except Exception as e:
        print(f"❌ Upload failed: {e}")

if __name__ == '__main__':
    bulk_upload()
