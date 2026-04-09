import time
import json
from supabase import create_client, Client

# 1. 🔑 Set up your credentials
SUPABASE_URL = "https://ucipqjzpoaovpjjnopfb.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjaXBxanpwb2FvdnBqam5vcGZiIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzU1MjA5NzAsImV4cCI6MjA5MTA5Njk3MH0.TNCNd2fcCFxCCzvu2rPVtsEXmZIeZvHDH3z9L_7lz1I"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def run_live_mock_test():
    print("🔄 Fetching live questions from Supabase...")
    
    # 2. ⬇️ DOWNLOAD: Fetch questions from the Golden Database
    try:
        response = supabase.table("golden_questions").select("*").execute()
        live_questions = response.data
    except Exception as e:
        print(f"❌ Error fetching from database: {e}")
        return

    if not live_questions:
        print("No questions found! Please insert some EAMCET questions first.")
        return

    print("==================================================")
    print("   🌐 LIVE EAMCET PREP PORTAL: MOCK TEST  ")
    print("==================================================\n")
    
    student_session_data = {
        "test_session_id": f"SESSION_{int(time.time())}", # Generates a unique ID
        "student_id": "STUDENT_9942",
        "total_score": 0,
        "total_time_seconds": 0,
        "responses": []
    }
    
    # 3. 🖥️ RUN THE UI: Loop through the downloaded questions
    for index, q_data in enumerate(live_questions):
        print(f"Question {index + 1} of {len(live_questions)} (Source: {q_data['question_id']})")
        print(f"Concept Tag: {q_data['topic']}")
        print("-" * 50)
        print(q_data['actual_question'])
        
        # Parse the JSON options correctly
        options = q_data['options']
        if isinstance(options, str): 
            options = json.loads(options)
            
        for opt in options:
            print(opt)
        print("-" * 50)
        
        start_time = time.time()
        
        try:
            user_ans = int(input("Select your option (1/2/3/4): "))
        except ValueError:
            user_ans = 0 
            
        end_time = time.time()
        time_taken = round(end_time - start_time)
        
        is_correct = (user_ans == q_data['correct_answer'])
        if is_correct:
            student_session_data["total_score"] += 1
            
        student_session_data["total_time_seconds"] += time_taken
        
        # Log the specific response
        student_session_data["responses"].append({
            "question_id": q_data['question_id'],
            "selected_option": user_ans,
            "is_correct": is_correct,
            "time_taken_seconds": time_taken
        })
        print("\n[Answer Recorded]\n")

    # 4. ⬆️ UPLOAD: Push the completed exam data back to Supabase
    print("==================================================")
    print("   📥 EXAM SUBMITTED - SYNCING TO CLOUD...        ")
    print("==================================================\n")
    
    try:
        # Push the payload to the student_sessions table
        supabase.table("student_sessions").insert(student_session_data).execute()
        print("✅ Success! Your test results and AI timing data have been saved to the database.")
        print(f"Final Score: {student_session_data['total_score']}/{len(live_questions)}")
        print(f"Total Time: {student_session_data['total_time_seconds']} seconds")
    except Exception as e:
        print(f"❌ Error uploading results: {e}")

if __name__ == '__main__':
    run_live_mock_test()
