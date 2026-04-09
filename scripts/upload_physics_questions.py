from supabase import create_client, Client

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

questions = [
    {
        "question_id": "EAMCET_PHY_001",
        "actual_question": "A body is thrown vertically upward with a velocity of 20 m/s. The maximum height reached is (g = 10 m/s²)",
        "options": [
            "1) 10 m",
            "2) 20 m",
            "3) 40 m",
            "4) 5 m"
        ],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Kinematics: Projectile and Vertical Motion",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_PHY_002",
        "actual_question": "Newton's second law of motion states that force is equal to",
        "options": [
            "1) mass × velocity",
            "2) mass × acceleration",
            "3) mass × displacement",
            "4) mass × speed"
        ],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Laws of Motion: Newton's Second Law",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_PHY_003",
        "actual_question": "A 2 kg object moves with a velocity of 5 m/s. Its kinetic energy is",
        "options": [
            "1) 10 J",
            "2) 20 J",
            "3) 25 J",
            "4) 50 J"
        ],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Work, Energy and Power: Kinetic Energy",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_PHY_004",
        "actual_question": "The SI unit of electric charge is",
        "options": [
            "1) Ampere",
            "2) Volt",
            "3) Coulomb",
            "4) Ohm"
        ],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Electrostatics: Basic Quantities",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_PHY_005",
        "actual_question": "Two charges of +2 C and +3 C are placed 1 m apart. The electrostatic force between them is (k = 9 × 10⁹ N m²/C²)",
        "options": [
            "1) 5.4 × 10¹⁰ N",
            "2) 6 × 10⁹ N",
            "3) 9 × 10⁹ N",
            "4) 2.7 × 10¹⁰ N"
        ],
        "correct_answer": 1,
        "subject": "Physics",
        "topic": "Electrostatics: Coulomb's Law",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_006",
        "actual_question": "The resistance of a conductor is doubled when its length is doubled. This is because resistance is",
        "options": [
            "1) Inversely proportional to length",
            "2) Directly proportional to length",
            "3) Directly proportional to area",
            "4) Independent of length"
        ],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Current Electricity: Resistance",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_PHY_007",
        "actual_question": "The focal length of a convex lens is 20 cm. Its power is",
        "options": [
            "1) 0.05 D",
            "2) 5 D",
            "3) 20 D",
            "4) 2 D"
        ],
        "correct_answer": 2,
        "subject": "Physics",
        "topic": "Optics: Power of Lens",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_PHY_008",
        "actual_question": "Which of the following phenomena proves the wave nature of light?",
        "options": [
            "1) Photoelectric effect",
            "2) Compton effect",
            "3) Interference",
            "4) Pair production"
        ],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Wave Optics: Nature of Light",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_009",
        "actual_question": "The time period of a simple pendulum depends on",
        "options": [
            "1) Mass of the bob",
            "2) Amplitude of oscillation",
            "3) Length of the pendulum",
            "4) Material of the string"
        ],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Oscillations: Simple Pendulum",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_PHY_010",
        "actual_question": "According to Einstein's photoelectric equation, the maximum kinetic energy of photoelectrons is",
        "options": [
            "1) hν",
            "2) hν + φ",
            "3) hν - φ",
            "4) φ - hν"
        ],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Dual Nature of Matter: Photoelectric Effect",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_011",
        "actual_question": "The half-life of a radioactive substance is 10 years. After 30 years, the fraction remaining is",
        "options": [
            "1) 1/2",
            "2) 1/4",
            "3) 1/8",
            "4) 1/16"
        ],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Nuclear Physics: Radioactive Decay",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_012",
        "actual_question": "A semiconductor diode allows current to flow",
        "options": [
            "1) In both directions equally",
            "2) Only in reverse bias",
            "3) Only in forward bias",
            "4) Only when heated"
        ],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Semiconductor Devices: p-n Junction Diode",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_PHY_013",
        "actual_question": "The angular momentum of a planet revolving around the sun remains constant. This is a consequence of",
        "options": [
            "1) Newton's first law",
            "2) Conservation of energy",
            "3) Conservation of angular momentum",
            "4) Newton's third law"
        ],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Gravitation: Kepler's Laws",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_014",
        "actual_question": "Speed of sound in air at 0°C is 332 m/s. At 4°C, the speed will",
        "options": [
            "1) Decrease",
            "2) Remain the same",
            "3) Increase",
            "4) Become zero"
        ],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Waves: Speed of Sound",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_PHY_015",
        "actual_question": "The magnetic force on a stationary charge in a magnetic field is",
        "options": [
            "1) Maximum",
            "2) Minimum but non-zero",
            "3) Zero",
            "4) Depends on the field strength"
        ],
        "correct_answer": 3,
        "subject": "Physics",
        "topic": "Magnetism: Force on a Charge",
        "difficulty_tag": "Easy"
    },
]

def upload():
    print(f"Uploading {len(questions)} Physics questions...")
    success = 0
    failed = 0
    for q in questions:
        try:
            supabase.from_("golden_questions").upsert(q, on_conflict="question_id").execute()
            print(f"  ✓ {q['question_id']} — {q['topic']}")
            success += 1
        except Exception as e:
            print(f"  ✗ {q['question_id']} FAILED: {e}")
            failed += 1

    print(f"\nDone: {success} uploaded, {failed} failed.")

if __name__ == "__main__":
    upload()
