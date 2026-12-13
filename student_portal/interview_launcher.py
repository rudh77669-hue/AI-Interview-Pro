# import os
# import requests

# from interview.interview_session import start_interview
# from interview.interview_planner import create_interview_plan
# from interview.resume_reader import analyze_resume


# BASE_DIR = os.path.dirname(
#     os.path.abspath(__file__)
# )


# TEMP_RESUME_DIR = os.path.join(
#     BASE_DIR,
#     "temp_resumes"
# )


# def download_resume(resume_url, application_id):

#     os.makedirs(
#         TEMP_RESUME_DIR,
#         exist_ok=True
#     )

#     resume_path = os.path.join(
#         TEMP_RESUME_DIR,
#         f"{application_id}.pdf"
#     )

#     print("Downloading resume...")
#     print("URL:", resume_url)

#     response = requests.get(
#         resume_url,
#         timeout=60
#     )

#     response.raise_for_status()

#     with open(
#         resume_path,
#         "wb"
#     ) as file:

#         file.write(
#             response.content
#         )

#     print(
#         "Resume downloaded:",
#         resume_path
#     )

#     return resume_path


# def prepare_candidate(
#     application_id,
#     resume_url
# ):

#     from interview.interview_session import (
#         DATA_DIR
#     )

#     candidate_folder = os.path.join(
#         DATA_DIR,
#         application_id
#     )

#     os.makedirs(
#         candidate_folder,
#         exist_ok=True
#     )

#     profile_path = os.path.join(
#         candidate_folder,
#         "profile.json"
#     )

#     plan_path = os.path.join(
#         candidate_folder,
#         "interview_plan.json"
#     )

#     # ------------------------------------------
#     # ALREADY PREPARED
#     # ------------------------------------------

#     if (
#         os.path.exists(profile_path)
#         and
#         os.path.exists(plan_path)
#     ):

#         print(
#             "Candidate already prepared."
#         )

#         return True


#     # ------------------------------------------
#     # DOWNLOAD RESUME
#     # ------------------------------------------

#     resume_path = download_resume(
#         resume_url,
#         application_id
#     )


#     # ------------------------------------------
#     # ANALYZE RESUME
#     # ------------------------------------------

#     print(
#         "Analyzing resume..."
#     )

#     profile = analyze_resume(
#         resume_path
#     )


#     # ------------------------------------------
#     # CREATE INTERVIEW PLAN
#     # ------------------------------------------

#     print(
#         "Creating interview plan..."
#     )

#     interview_plan = create_interview_plan(
#         profile
#     )


#     # ------------------------------------------
#     # SAVE PROFILE
#     # ------------------------------------------

#     import json

#     with open(
#         profile_path,
#         "w",
#         encoding="utf-8"
#     ) as file:

#         json.dump(
#             profile,
#             file,
#             indent=4,
#             ensure_ascii=False
#         )


#     # ------------------------------------------
#     # SAVE INTERVIEW PLAN
#     # ------------------------------------------

#     with open(
#         plan_path,
#         "w",
#         encoding="utf-8"
#     ) as file:

#         json.dump(
#             interview_plan,
#             file,
#             indent=4,
#             ensure_ascii=False
#         )


#     print(
#         "Candidate preparation completed."
#     )

#     return True


# def launch_interview(application_id):

#     print(
#         "\nStarting interview for:",
#         application_id
#     )

#     return start_interview(
#         application_id
#     )

import os
import json
import requests

from interview.interview_session import start_interview
from interview.interview_planner import create_interview_plan
from interview.resume_reader import analyze_resume




# ============================================================
# PREPARE CANDIDATE
# ============================================================

def prepare_candidate(
    application_id,
    resume_path,job_role
):

    from interview.interview_session import (
        DATA_DIR
    )

    print("\n====================================")
    print("PREPARING CANDIDATE")
    print("====================================")


    candidate_folder = os.path.join(
        DATA_DIR,
        application_id
    )


    os.makedirs(
        candidate_folder,
        exist_ok=True
    )


    profile_path = os.path.join(
        candidate_folder,
        "profile.json"
    )


    plan_path = os.path.join(
        candidate_folder,
        "interview_plan.json"
    )


    # ========================================================
    # CHECK CACHE
    # ========================================================

    if (
        os.path.exists(profile_path)
        and
        os.path.exists(plan_path)
    ):

        print(
            "Candidate already prepared."
        )

        print(
            "Using cached profile and interview plan."
        )

        return True


    # ========================================================
    # VALIDATE RESUME URL
    # ========================================================

    if not resume_path:

        raise Exception(
            "Resume URL is missing."
        )
        
    
    # ========================================================
    # ANALYZE RESUME
    # ========================================================

    print("\n====================================")
    print("ANALYZING RESUME")
    print("====================================")


    profile = analyze_resume(
        resume_path,
        application_id,
        job_role
    )
    
    print("launcher.py: job role in the prepare_candidate function: ", job_role)
    # ========================================================
    # CREATE INTERVIEW PLAN
    # ========================================================

    print("\n====================================")
    print("CREATING INTERVIEW PLAN")
    print("====================================")


    interview_plan = create_interview_plan(
        profile
    )


    # ========================================================
    # SAVE PROFILE
    # ========================================================

    with open(
        profile_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            profile,
            file,
            indent=4,
            ensure_ascii=False
        )


    print(
        "Profile saved:"
    )

    print(
        profile_path
    )


    # ========================================================
    # SAVE INTERVIEW PLAN
    # ========================================================

    with open(
        plan_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            interview_plan,
            file,
            indent=4,
            ensure_ascii=False
        )


    print(
        "Interview plan saved:"
    )

    print(
        plan_path
    )


    # ========================================================
    # COMPLETED
    # ========================================================

    print("\n====================================")
    print("CANDIDATE PREPARATION COMPLETED")
    print("====================================")


    return True


# ============================================================
# LAUNCH INTERVIEW
# ============================================================

def launch_interview(
    application_id
):

    print("\n====================================")
    print("STARTING INTERVIEW")
    print("====================================")

    print(
        "Application ID:",
        application_id
    )
    return start_interview(
        application_id
    )