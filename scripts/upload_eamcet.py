from supabase import create_client, Client

# 1. 🔑 Set up your credentials here
SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

# Initialize the database connection
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# 2. 🗄️ Our EAMCET Source Data (From Question 108)
eamcet_question_108 = {
    "question_id": "EAMCET_MATH_108",
    "actual_question": "f: (-∞, 0] → [0, ∞) is defined as f(x) = x². The domain & range of its inverse is",
    "options": [
        "1) Domain of (f⁻¹) = [0, ∞), Range of (f⁻¹) = (-∞, 0]",
        "2) Domain of (f⁻¹) = [0, ∞), Range of (f⁻¹) = (-∞, ∞]",
        "3) Domain of (f⁻¹) = [0, ∞), Range of (f⁻¹) = (0, ∞]",
        "4) f⁻¹ does not exist"
    ],
    "correct_answer": 1,
    "subject": "Mathematics",
    "topic": "Functions: Domain & Range of Inverse Functions",
    "difficulty_tag": "Medium"
}

def upload_to_database():
    print("Connecting to Supabase...")
    try:
        # 3. 🚀 Push the data into your 'golden_questions' table
        response = supabase.table("golden_questions").insert(eamcet_question_108).execute()
        
        print("\n✅ Success! Data uploaded to the cloud.")
        print("Data Returned from Server:")
        print(response.data)
        
    except Exception as e:
        print("\n❌ Error connecting to the database.")
        print("Make sure you created a table named 'golden_questions' in your Supabase dashboard first!")
        print(f"Error details: {e}")

if __name__ == '__main__':
    upload_to_database()
