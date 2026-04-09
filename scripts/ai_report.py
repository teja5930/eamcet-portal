import json
from supabase import create_client, Client

# 1. 🔑 Set up your credentials
SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"


supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def generate_ai_report(session_id):
    print(f"🔍 AI Engine Initializing for Session: {session_id}...\n")
    
    # 2. Fetch the student's session data from the cloud
    try:
        session_response = supabase.table("student_sessions").select("*").eq("test_session_id", session_id).execute()
        
        if not session_response.data:
            print("Session not found in the database.")
            return
            
        session_data = session_response.data[0]
    except Exception as e:
        print(f"❌ Error fetching session data: {e}")
        return

    # 3. Fetch all golden questions to use as an answer key
    try:
        questions_response = supabase.table("golden_questions").select("*").execute()
        # Create a dictionary for quick lookup by question_id
        golden_key = {q['question_id']: q for q in questions_response.data} 
    except Exception as e:
        print(f"❌ Error fetching golden questions: {e}")
        return

    # --- 4. ASSEMBLE THE REPORT ---
    print("==================================================")
    print("   📊 AI EAMCET PERFORMANCE ANALYSIS REPORT       ")
    print("==================================================\n")
    
    # Section 1: Summary
    total_questions = len(session_data['responses'])
    accuracy = (session_data['total_score'] / total_questions) * 100 if total_questions > 0 else 0
    avg_time = session_data['total_time_seconds'] / total_questions if total_questions > 0 else 0
    
    print("1. MOCK TEST EVALUATION SUMMARY")
    print(f"   Student ID: {session_data['student_id']}")
    print(f"   Total Score: {session_data['total_score']}/{total_questions} ({accuracy:.1f}%)")
    print(f"   Total Time: {session_data['total_time_seconds']} seconds (Average: {avg_time:.1f} sec/question)\n")
    
    # Section 2: Concept Mapping (Looking for Weaknesses)
    weak_concepts = set()
    strong_concepts = set()
    
    for response in session_data['responses']:
        q_id = response['question_id']
        if q_id in golden_key:
            concept = golden_key[q_id]['topic']
            if not response['is_correct'] or response['time_taken_seconds'] > 30: # 30s threshold
                weak_concepts.add(concept)
            else:
                strong_concepts.add(concept)

    print("2. CONCEPT MASTERY REPORT")
    print(f"   🟢 Strong Concepts: {', '.join(strong_concepts) if strong_concepts else 'None identified yet.'}")
    print(f"   🔴 Concepts for Improvement: {', '.join(weak_concepts) if weak_concepts else 'Looking good!'}\n")

    # Section 3: Deep Dive
    print("3. QUESTION-BY-QUESTION DEEP DIVE")
    
    for idx, response in enumerate(session_data['responses']):
        q_id = response['question_id']
        
        # Ensure the question exists in our golden database
        if q_id not in golden_key:
            continue
            
        q_data = golden_key[q_id]
        
        # Time evaluation logic (using a static 30 seconds for this MVP)
        target_time = 30
        time_eval = "⚡ Fast / Optimal" if response['time_taken_seconds'] <= target_time else "⚠️ Slow (Needs Improvement)"
        status = "✅ Correct" if response['is_correct'] else "❌ Incorrect"
        
        print(f"\n--- Question {idx + 1} (Source: {q_id}) ---")
        print(f"Result: {status}")
        print(f"Time Analysis: {time_eval} ({response['time_taken_seconds']}s taken vs {target_time}s target)")
        print(f"Your Answer: Option {response['selected_option']} | Correct Answer: Option {q_data['correct_answer']}")
        print(f"Concept: {q_data['topic']}")
        
        # Simulate AI Insight Generation
        print("\nOptimal AI Approach:")
        if q_id == "EAMCET_MATH_104":
            print("1. Expand the terms algebraically: f(x-1) = (x-1)² - 2(x-1) + 4")
            print("2. Simplify both sides. The squared terms will cancel out.")
            print("3. Solve for x. The result is a simple linear equation yielding x = 1. [1]")
        elif q_id == "EAMCET_MATH_108":
            print("1. Rule: For invertible functions, Domain of f⁻¹ = Range of f, and Range of f⁻¹ = Domain of f.")
            print("2. Simply swap the intervals provided in the mapping.")
            print("3. Zero calculation needed! [2]")
        else:
            print("AI calculation insight would be generated here based on the specific question vectors.")
        print("-" * 50)

# To run this, you need to grab the test_session_id that was generated in your database!
if __name__ == '__main__':
    # REPLACE THIS with the actual session ID from your Supabase dashboard
    SESSION_ID_TO_EVALUATE = "SESSION_1775549826" 
    generate_ai_report(SESSION_ID_TO_EVALUATE)
