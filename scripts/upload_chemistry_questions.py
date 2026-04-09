from supabase import create_client, Client

SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

questions = [
    {
        "question_id": "EAMCET_CHEM_001",
        "actual_question": "The number of protons in the nucleus of an atom is called its",
        "options": [
            "1) Mass number",
            "2) Atomic number",
            "3) Neutron number",
            "4) Valence number"
        ],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Atomic Structure",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_CHEM_002",
        "actual_question": "Which of the following elements has the highest electronegativity?",
        "options": [
            "1) Oxygen",
            "2) Nitrogen",
            "3) Fluorine",
            "4) Chlorine"
        ],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Periodic Table: Trends",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_CHEM_003",
        "actual_question": "The geometry of NH₃ molecule is",
        "options": [
            "1) Linear",
            "2) Trigonal planar",
            "3) Tetrahedral",
            "4) Trigonal pyramidal"
        ],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: VSEPR Theory",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_004",
        "actual_question": "At STP, the volume occupied by 1 mole of an ideal gas is",
        "options": [
            "1) 11.2 L",
            "2) 22.4 L",
            "3) 44.8 L",
            "4) 2.24 L"
        ],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "States of Matter: Ideal Gas",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_CHEM_005",
        "actual_question": "For a reaction to be spontaneous at all temperatures, which condition must hold?",
        "options": [
            "1) ΔH > 0 and ΔS > 0",
            "2) ΔH < 0 and ΔS < 0",
            "3) ΔH < 0 and ΔS > 0",
            "4) ΔH > 0 and ΔS < 0"
        ],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Thermodynamics: Spontaneity",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_006",
        "actual_question": "The pH of a 0.001 M HCl solution is",
        "options": [
            "1) 1",
            "2) 2",
            "3) 3",
            "4) 4"
        ],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Equilibrium: Acids and Bases",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_CHEM_007",
        "actual_question": "In the reaction 2H₂ + O₂ → 2H₂O, the oxidation state of hydrogen changes from",
        "options": [
            "1) 0 to +1",
            "2) +1 to 0",
            "3) 0 to -1",
            "4) -1 to +1"
        ],
        "correct_answer": 1,
        "subject": "Chemistry",
        "topic": "Redox Reactions: Oxidation States",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_008",
        "actual_question": "Which of the following is a Lewis acid?",
        "options": [
            "1) NH₃",
            "2) H₂O",
            "3) BF₃",
            "4) OH⁻"
        ],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Equilibrium: Lewis Acids and Bases",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_009",
        "actual_question": "The electronic configuration of Fe²⁺ ion is (Atomic number of Fe = 26)",
        "options": [
            "1) [Ar] 3d⁶ 4s²",
            "2) [Ar] 3d⁶",
            "3) [Ar] 3d⁴ 4s²",
            "4) [Ar] 3d⁵ 4s¹"
        ],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "d-Block Elements: Electronic Configuration",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_010",
        "actual_question": "The IUPAC name of CH₃-CH₂-OH is",
        "options": [
            "1) Methanol",
            "2) Ethanol",
            "3) Propanol",
            "4) Dimethyl ether"
        ],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Organic Chemistry: Alcohols and IUPAC Naming",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_CHEM_011",
        "actual_question": "Which of the following is an example of an addition polymer?",
        "options": [
            "1) Nylon-6,6",
            "2) Bakelite",
            "3) Polyethylene",
            "4) Dacron"
        ],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Polymers: Addition and Condensation",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_CHEM_012",
        "actual_question": "The coordination number of the central metal atom in [Co(NH₃)₆]³⁺ is",
        "options": [
            "1) 3",
            "2) 4",
            "3) 5",
            "4) 6"
        ],
        "correct_answer": 4,
        "subject": "Chemistry",
        "topic": "Coordination Compounds: Terminology",
        "difficulty_tag": "Easy"
    },
    {
        "question_id": "EAMCET_CHEM_013",
        "actual_question": "Which quantum number determines the shape of an orbital?",
        "options": [
            "1) Principal quantum number (n)",
            "2) Azimuthal quantum number (l)",
            "3) Magnetic quantum number (m)",
            "4) Spin quantum number (s)"
        ],
        "correct_answer": 2,
        "subject": "Chemistry",
        "topic": "Atomic Structure: Quantum Numbers",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_014",
        "actual_question": "The boiling point of water is higher than that of H₂S mainly because of",
        "options": [
            "1) Higher molecular mass of water",
            "2) Ionic bonding in water",
            "3) Hydrogen bonding in water",
            "4) Van der Waals forces in water"
        ],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Chemical Bonding: Intermolecular Forces",
        "difficulty_tag": "Medium"
    },
    {
        "question_id": "EAMCET_CHEM_015",
        "actual_question": "Molarity of a solution is defined as the number of moles of solute dissolved in",
        "options": [
            "1) 100 g of solvent",
            "2) 1 kg of solvent",
            "3) 1 litre of solution",
            "4) 100 mL of solution"
        ],
        "correct_answer": 3,
        "subject": "Chemistry",
        "topic": "Solutions: Concentration Terms",
        "difficulty_tag": "Easy"
    },
]

def upload():
    print(f"Uploading {len(questions)} Chemistry questions...")
    success = 0
    failed = 0
    for q in questions:
        try:
            response = supabase.from_("golden_questions").upsert(q, on_conflict="question_id").execute()
            print(f"  ✓ {q['question_id']} — {q['topic']}")
            success += 1
        except Exception as e:
            print(f"  ✗ {q['question_id']} FAILED: {e}")
            failed += 1

    print(f"\nDone: {success} uploaded, {failed} failed.")

if __name__ == "__main__":
    upload()
