import os
import json

from flask import jsonify

from interview.interview_engine import generate_next_question
from interview.interview_report import generate_interview_report
from interview.voice_interview import speak, listen_to_candidate
from interview.beg_end import beg


MAX_QUESTIONS = 10


BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


DATA_DIR = os.path.join(
    BASE_DIR,
    "candidate_data"
)


def load_candidate_data(
    application_id
):
    # global application_id
    candidate_folder = os.path.join(
        DATA_DIR,
        application_id
    )


    profile_path = os.path.join(
        candidate_folder,
        "profile.json"
    )


    plan_path = os.path.join(
        candidate_folder,
        "interview_plan.json"
    )


    if not os.path.exists(
        profile_path
    ):

        raise FileNotFoundError(
            "Candidate profile not found."
        )


    if not os.path.exists(
        plan_path
    ):

        raise FileNotFoundError(
            "Interview plan not found."
        )


    with open(
        profile_path,
        "r",
        encoding="utf-8"
    ) as file:

        profile = json.load(file)


    with open(
        plan_path,
        "r",
        encoding="utf-8"
    ) as file:

        interview_plan = json.load(file)


    return (
        profile,
        interview_plan,
        candidate_folder
    )


def start_interview(
    application_id,
    
):

    # ==========================================
    # LOAD CACHED DATA
    # ==========================================

    profile, interview_plan, candidate_folder = (
        load_candidate_data(
            application_id
        )
    )


    # ==========================================
    # CONVERSATION HISTORY
    # ==========================================

    conversation_history = []


    # ==========================================
    # CANDIDATE
    # ==========================================

    candidate_name = profile.get(
        "candidate_name",
        "there"
    )


    print("\n==========================================")
    print("       AI INTERVIEW PRO")
    print("==========================================")


    # ==========================================
    # INTRODUCTION
    # ==========================================

    print("\nAI Interviewer:")


    message = beg(
        candidate_name
    )

    speak(
        message
    )


    listen_to_candidate()


    speak(
        "Let's start with the first question."
    )


    # ==========================================
    # INTERVIEW STATE
    # ==========================================

    question_number = 1

    interview_completed = False

    candidate_ended = False


    # ==========================================
    # INTERVIEW LOOP
    # ==========================================

    while question_number <= MAX_QUESTIONS:


        # ======================================
        # GENERATE QUESTION
        # ======================================

        result = generate_next_question(

            candidate_profile=profile,
            # application_id=application_id,
            interview_plan=interview_plan,

            conversation_history=conversation_history

        )


        question = result["question"]


        # ======================================
        # ASK QUESTION
        # ======================================

        print(
            f"\nQuestion "
            f"{question_number}/"
            f"{MAX_QUESTIONS}:"
        )

        print(
            f"AI: {question}"
        )


        speak(
            question
        )


        # ======================================
        # CANDIDATE ANSWER
        # ======================================

        answer = listen_to_candidate()


        if not answer:

            answer = ""


        # ======================================
        # MANUAL EXIT
        # ======================================

        if answer.lower() in [
            "exit",
            "quit",
            "stop"
        ]:

            candidate_ended = True

            break


        # ======================================
        # SAVE QUESTION
        # ======================================

        conversation_history.append({

            "role": "interviewer",

            "question_number":
                question_number,

            "question":
                question,

            "stage":
                result.get(
                    "stage",
                    ""
                ),

            "topic":
                result.get(
                    "topic",
                    ""
                ),

            "difficulty":
                result.get(
                    "difficulty",
                    ""
                ),

            "question_type":
                result.get(
                    "question_type",
                    ""
                ),

            "reason":
                result.get(
                    "reason",
                    ""
                )

        })


        # ======================================
        # SAVE ANSWER
        # ======================================

        conversation_history.append({

            "role": "candidate",

            "question_number":
                question_number,

            "answer":
                answer

        })


        # ======================================
        # FINAL QUESTION
        # ======================================

        if (
            question_number ==
            MAX_QUESTIONS
        ):

            interview_completed = True

            break


        question_number += 1


    # ==========================================
    # SAVE CONVERSATION
    # ==========================================

    conversation_path = os.path.join(
        candidate_folder,
        "conversation_history.json"
    )


    with open(
        conversation_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            conversation_history,
            file,
            indent=4,
            ensure_ascii=False
        )


    # ==========================================
    # CLOSING
    # ==========================================

    if interview_completed:

        message = (
            f"Thank you, {candidate_name}. "
            "That brings us to the end of today's "
            "interview. I appreciate your time "
            "and your thoughtful responses. "
            "We will now review your interview "
            "performance. Have a great day."
        )

        speak(message)


    elif candidate_ended:

        message = (
            f"Thank you, {candidate_name}. "
            "The interview has been ended at "
            "your request. Your responses "
            "have been recorded."
        )

        speak(message)


    # ==========================================
    # GENERATE REPORT
    # ==========================================

    if interview_completed:

        try:

            # job_role = profile.get(
            #     "job_role",
            #     "AI/ML Intern"
            # )
            job_role=profile.get(
                "role")
            
            if not job_role:
                print("Job role not found in profile. Using default value.")
            
            print(f"Job role: {job_role}")
            report = generate_interview_report(

                candidate_profile=profile,
                application_id=application_id,

                interview_plan=interview_plan,

                conversation_history=
                    conversation_history,

                job_role=job_role

            )


            report_path = os.path.join(
                candidate_folder,
                "interview_report.json"
            )


            with open(
                report_path,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    report,
                    file,
                    indent=4,
                    ensure_ascii=False
                )


            print(
                "Interview report generated."
            )


        except Exception as e:

            print(
                "Report generation failed:",
                e
            )


    return {
        "completed":
            interview_completed,

        "candidate_ended":
            candidate_ended
    }