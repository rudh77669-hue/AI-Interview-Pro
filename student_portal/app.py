# from flask import (
#     Flask,
#     render_template,
#     request,
#     jsonify,
#     session,
#     redirect,
#     url_for
# )

# from n8n_client import verify_student


# # ============================================================
# # FLASK APP
# # ============================================================

# app = Flask(__name__)

# # Change this in production
# app.secret_key = "student-portal-secret-key-change-this"


# # ============================================================
# # LOGIN PAGE
# # ============================================================

# @app.route("/")
# def home():

#     return redirect(url_for("login"))


# @app.route("/login")
# def login():

#     # If already logged in, go directly to dashboard
#     if session.get("logged_in"):

#         return redirect(
#             url_for("dashboard")
#         )

#     return render_template(
#         "login.html"
#     )


# # ============================================================
# # STUDENT LOGIN API
# # ============================================================

# @app.route(
#     "/student-login",
#     methods=["POST"]
# )
# def student_login():

#     try:

#         data = request.get_json()

#         if not data:

#             return jsonify({
#                 "success": False,
#                 "message": "Invalid request."
#             }), 400


#         application_id = (
#             data.get("application_id", "")
#             .strip()
#         )

#         email = (
#             data.get("email", "")
#             .strip()
#             .lower()
#         )


#         # ----------------------------------------------------
#         # VALIDATION
#         # ----------------------------------------------------

#         if not application_id:

#             return jsonify({
#                 "success": False,
#                 "message": "Please enter your Application ID."
#             }), 400


#         if not email:

#             return jsonify({
#                 "success": False,
#                 "message": "Please enter your email address."
#             }), 400


#         # ----------------------------------------------------
#         # SEND TO N8N
#         # ----------------------------------------------------

#         result = verify_student(
#             application_id,
#             email
#         )


#         # ----------------------------------------------------
#         # N8N SUCCESS
#         # ----------------------------------------------------

#         if result.get("success") is True:

#             # Create Flask session

#             session["logged_in"] = True

#             session["application_id"] = (
#                 application_id
#             )

#             session["email"] = email


#             return jsonify({

#                 "success": True,

#                 "message":
#                     "Login successful.",

#                 "redirect":
#                     url_for("dashboard")

#             })


#         # ----------------------------------------------------
#         # N8N LOGIN FAILED
#         # ----------------------------------------------------

#         return jsonify({

#             "success": False,

#             "message":
#                 result.get(
#                     "message",
#                     "Invalid Application ID or Email."
#                 )

#         }), 401


#     except Exception as e:

#         print(
#             "LOGIN ERROR:",
#             str(e)
#         )

#         return jsonify({

#             "success": False,

#             "message":
#                 "An unexpected error occurred."

#         }), 500


# # ============================================================
# # DASHBOARD
# # ============================================================

# @app.route("/dashboard")
# def dashboard():

#     # --------------------------------------------------------
#     # PROTECT DASHBOARD
#     # --------------------------------------------------------

#     if not session.get("logged_in"):

#         return redirect(
#             url_for("login")
#         )


#     return render_template(
#         "dashboard.html"
#     )


# # ============================================================
# # LOGOUT
# # ============================================================

# @app.route("/logout")
# def logout():

#     session.clear()

#     return redirect(
#         url_for("login")
#     )


# # ============================================================
# # RUN
# # ============================================================
# @app.route("/session-data")
# def session_data():

#     if not session.get("logged_in"):

#         return jsonify({

#             "success": False,

#             "message": "Not logged in."

#         }), 401


#     return jsonify({

#         "success": True,

#         "application_id":
#             session.get("application_id"),

#         "email":
#             session.get("email")

#     })
# if __name__ == "__main__":

#     app.run(
#         host="127.0.0.1",
#         port=5001,
#         debug=True
#     )

'''jnkjnjkncolnioknnjnknjknjnjn'''

# from flask import Flask, render_template, request, jsonify, session, redirect
# from n8n_client import verify_student

# app = Flask(__name__)

# app.secret_key = "ai-interview-pro-secret-key"


# @app.route("/")
# def index():
#     return redirect("/login")


# @app.route("/login")
# def login():
#     return render_template("login.html")


# @app.route("/student-login", methods=["POST"])
# def student_login():

#     data = request.get_json()

#     application_id = data.get("application_id", "").strip()
#     email = data.get("email", "").strip()

#     if not application_id or not email:
#         return jsonify({
#             "success": False,
#             "message": "Application ID and email are required."
#         }), 400

#     print("Sending login request to n8n...")
#     print("Application ID:", application_id)
#     print("Email:", email)

#     result = verify_student(
#         application_id,
#         email
#     )

#     print("n8n result:", result)

#     if not result.get("success"):
#         return jsonify({
#             "success": False,
#             "message": result.get(
#                 "message",
#                 "Invalid login details."
#             )
#         }), 401

#     candidate = result.get("candidate")

#     if not candidate:
#         return jsonify({
#             "success": False,
#             "message": "Candidate data not received."
#         }), 500

#     # IMPORTANT
#     session["candidate"] = candidate

#     print("SESSION CANDIDATE:")
#     print(session["candidate"])

#     return jsonify({
#         "success": True,
#         "message": "Login successful",
#         "redirect": "/dashboard"
#     })


# @app.route("/dashboard")
# def dashboard():

#     if "candidate" not in session:
#         return redirect("/login")

#     return render_template("dashboard.html")


# @app.route("/session-data")
# def session_data():

#     candidate = session.get("candidate")

#     if not candidate:
#         return jsonify({
#             "success": False,
#             "message": "No candidate session found."
#         }), 401

#     return jsonify({
#         "success": True,
#         "candidate": candidate
#     })


# @app.route("/logout")
# def logout():

#     session.clear()

#     return redirect("/login")


# if __name__ == "__main__":
#     app.run(
#         host="127.0.0.1",
#         port=5001,
#         debug=True
#     )

# from flask import (
#     Flask,
#     render_template,
#     request,
#     jsonify,
#     session,
#     redirect
# )

# from n8n_client import verify_student,get_resume_from_n8n

# from interview_launcher import prepare_candidate


# app = Flask(__name__)

# app.secret_key = "ai-interview-pro-secret-key"


# @app.route("/")
# def index():

#     return redirect("/login")


# @app.route("/login")
# def login():

#     return render_template(
#         "login.html"
#     )


# @app.route(
#     "/student-login",
#     methods=["POST"]
# )
# def student_login():

#     data = request.get_json()

#     application_id = data.get(
#         "application_id",
#         ""
#     ).strip()

#     email = data.get(
#         "email",
#         ""
#     ).strip()


#     if (
#         not application_id
#         or
#         not email
#     ):

#         return jsonify({

#             "success": False,

#             "message":
#                 "Application ID and email are required."

#         }), 400


#     print(
#         "Sending login request to n8n..."
#     )

#     print(
#         "Application ID:",
#         application_id
#     )

#     print(
#         "Email:",
#         email
#     )


#     # ==========================================
#     # VERIFY CANDIDATE
#     # ==========================================

#     result = verify_student(
#         application_id,
#         email
#     )


#     print(
#         "n8n result:",
#         result
#     )


#     if not result.get(
#         "success"
#     ):

#         return jsonify({

#             "success": False,

#             "message":
#                 result.get(
#                     "message",
#                     "Invalid login details."
#                 )

#         }), 401


#     candidate = result.get(
#         "candidate"
#     )


#     if not candidate:

#         return jsonify({

#             "success": False,

#             "message":
#                 "Candidate data not received."

#         }), 500


#     # ==========================================
#     # CLEAN VALUES
#     # ==========================================

#     application_id = str(
#         candidate.get(
#             "application_id",
#             application_id
#         )
#     ).lstrip("=")


#     resume_url = str(
#         candidate.get(
#             "resume_url",
#             ""
#         )
#     ).lstrip("=")


#     # ==========================================
#     # SAVE SESSION
#     # ==========================================

#     candidate["application_id"] = (
#         application_id
#     )

#     candidate["resume_url"] = (
#         resume_url
#     )


#     session["candidate"] = candidate


#     print(
#         "\nSESSION CANDIDATE:"
#     )

#     print(
#         session["candidate"]
#     )
#     print("Downloding reume from n8n")
#     resume_path=get_resume_from_n8n(application_id,email)
#     # ==========================================
#     # PREPARE INTERVIEW DATA
#     # ==========================================

#     if resume_path:

#         try:

#             print(
#                 "\nPreparing candidate "
#                 "for interview..."
#             )


#             prepare_candidate(

#                 application_id,

#                 resume_path

#             )


#             print(
#                 "Candidate preparation successful."
#             )


#         except Exception as e:

#             print(
#                 "Candidate preparation failed:",
#                 e
#             )

#             return jsonify({

#                 "success": False,

#                 "message":
#                     "Unable to prepare your interview. "
#                     "Please try again later."

#             }), 500


#     else:

#         print(
#             "WARNING: Resume URL not available."
#         )


#     # ==========================================
#     # LOGIN SUCCESS
#     # ==========================================

#     return jsonify({

#         "success": True,

#         "message":
#             "Login successful",

#         "redirect":
#             "/dashboard"

#     })


# # ==========================================================
# # DASHBOARD
# # ==========================================================

# @app.route("/dashboard")
# def dashboard():

#     if "candidate" not in session:

#         return redirect(
#             "/login"
#         )


#     return render_template(
#         "dashboard.html"
#     )


# # ==========================================================
# # SESSION DATA
# # ==========================================================

# @app.route("/session-data")
# def session_data():

#     candidate = session.get(
#         "candidate"
#     )


#     if not candidate:

#         return jsonify({

#             "success": False,

#             "message":
#                 "No candidate session found."

#         }), 401


#     return jsonify({

#         "success": True,

#         "candidate":
#             candidate

#     })


# # ==========================================================
# # START INTERVIEW
# # ==========================================================

# @app.route(
#     "/interview",
#     methods=["GET"]
# )
# def interview():

#     if "candidate" not in session:

#         return redirect(
#             "/login"
#         )


#     candidate = session["candidate"]

#     application_id = candidate.get(
#         "application_id"
#     )


#     if not application_id:

#         return jsonify({

#             "success": False,

#             "message":
#                 "Application ID missing."

#         }), 400


#     try:

#         from interview_launcher import (
#             launch_interview
#         )


#         result = launch_interview(
#             application_id
#         )


#         return jsonify({

#             "success": True,

#             "result":
#                 result

#         })


#     except Exception as e:

#         print(
#             "Interview error:",
#             e
#         )


#         return jsonify({

#             "success": False,

#             "message":
#                 str(e)

#         }), 500


# # ==========================================================
# # LOGOUT
# # ==========================================================

# @app.route("/logout")
# def logout():

#     session.clear()

#     return redirect(
#         "/login"
#     )


# # ==========================================================
# # RUN
# # ==========================================================

# if __name__ == "__main__":

#     app.run(

#         host="127.0.0.1",

#         port=5001,

#         debug=True

#     )
    
"""dupliact"""
    

from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    session,
    redirect
)

from n8n_client import verify_student,get_resume_from_n8n

from interview_launcher import prepare_candidate
from interview.interview_report import generate_interview_report
import os
import json
app = Flask(__name__)

app.secret_key = "ai-interview-pro-secret-key"


@app.route("/")
def index():

    return redirect("/login")


@app.route("/login")
def login():

    return render_template(
        "login.html"
    )


@app.route(
    "/student-login",
    methods=["POST"]
)
def student_login():

    data = request.get_json()

    application_id = data.get(
        "application_id",
        ""
    ).strip()

    email = data.get(
        "email",
        ""
    ).strip()


    if (
        not application_id
        or
        not email
    ):

        return jsonify({

            "success": False,

            "message":
                "Application ID and email are required."

        }), 400


    print(
        "Sending login request to n8n..."
    )

    print(
        "Application ID:",
        application_id
    )

    print(
        "Email:",
        email
    )


    # ==========================================
    # VERIFY CANDIDATE
    # ==========================================

    result = verify_student(
        application_id,
        email
    )


    print(
        "n8n result:",
        result
    )


    if not result.get(
        "success"
    ):

        return jsonify({

            "success": False,

            "message":
                result.get(
                    "message",
                    "Invalid login details."
                )

        }), 401


    candidate = result.get(
        "candidate"
    )


    if not candidate:

        return jsonify({

            "success": False,

            "message":
                "Candidate data not received."

        }), 500


    # ==========================================
    # CLEAN VALUES
    # ==========================================

    application_id = str(
        candidate.get(
            "application_id",
            application_id
        )
    ).lstrip("=")


    resume_url = str(
        candidate.get(
            "resume_url",
            ""
        )
    ).lstrip("=")


    # ==========================================
    # SAVE SESSION
    # ==========================================

    candidate["application_id"] = (
        application_id
    )

    candidate["resume_url"] = (
        resume_url
    )


    session["candidate"] = candidate


    print(
        "\nSESSION CANDIDATE:"
    )

    print(
        session["candidate"]
    )
    print("Downloding reume from n8n")
    resume_path=get_resume_from_n8n(application_id,email)
    # ==========================================
    # PREPARE INTERVIEW DATA
    # ==========================================

    if resume_path:

        try:

            print(
                "\nPreparing candidate "
                "for interview..."
            )
            job_role = candidate.get("role")
            print("Selected Job Role: in student login ", job_role)
            prepare_candidate(

                application_id,

                resume_path,
                job_role
                

            )


            print(
                "Candidate preparation successful."
            )


        except Exception as e:

            print(
                "Candidate preparation failed:",
                e
            )

            return jsonify({

                "success": False,

                "message":
                    "Unable to prepare your interview. "
                    "Please try again later."

            }), 500


    else:

        print(
            "WARNING: Resume URL not available."
        )


    # ==========================================
    # LOGIN SUCCESS
    # ==========================================

    return jsonify({

        "success": True,

        "message":
            "Login successful",

        "redirect":
            "/dashboard"

    })


# ==========================================================
# DASHBOARD
# ==========================================================

@app.route("/dashboard")
def dashboard():

    if "candidate" not in session:

        return redirect(
            "/login"
        )


    return render_template(
        "dashboard.html"
    )


# ==========================================================
# SESSION DATA
# ==========================================================

@app.route("/session-data")
def session_data():

    candidate = session.get(
        "candidate"
    )


    if not candidate:

        return jsonify({

            "success": False,

            "message":
                "No candidate session found."

        }), 401


    return jsonify({

        "success": True,

        "candidate":
            candidate

    })


# ==========================================================
# START INTERVIEW
# ==========================================================
@app.route("/interview")
def interview():

    if "candidate" not in session:
        return redirect("/login")

    return render_template("interview.html")


@app.route("/api/interview/start", methods=["POST"])
def start_interview():

    if "candidate" not in session:

        return jsonify({
            "success": False,
            "message": "Candidate session not found."
        }), 401


    candidate = session["candidate"]

    application_id = candidate.get(
        "application_id"
    )

    if not application_id:

        return jsonify({
            "success": False,
            "message": "Application ID missing."
        }), 400
        
    job_role = candidate.get("role")

    if not job_role:
        return jsonify({
            "success": False,
            "message": "Job role is missing."
        }), 400

    print("Selected Job Role:", job_role)
    try:

        from interview.interview_session import load_candidate_data
        from interview.interview_engine import generate_next_question


        print("\n====================================")
        print("STARTING FRONTEND INTERVIEW")
        print("====================================")

        print(
            "Application ID:",
            application_id
        )


        # -----------------------------------------------
        # LOAD PREPARED CANDIDATE
        # -----------------------------------------------

        profile, interview_plan, candidate_folder = \
            load_candidate_data(
                application_id
            )


        # -----------------------------------------------
        # INITIALIZE INTERVIEW SESSION
        # -----------------------------------------------

        session["interview_history"] = []

        session["interview_question_number"] = 1


        # -----------------------------------------------
        # GENERATE FIRST QUESTION
        # -----------------------------------------------

        result = generate_next_question(

            candidate_profile=profile,

            interview_plan=interview_plan,

            conversation_history=[]

        )


        question = result.get(
            "question",
            ""
        )


        if not question:

            return jsonify({
                "success": False,
                "message": "Unable to generate interview question."
            }), 500


        # -----------------------------------------------
        # SAVE FIRST QUESTION
        # -----------------------------------------------

        session["interview_history"] = [

            {
                "role": "interviewer",

                "question_number": 1,

                "question": question,

                "stage":
                    result.get("stage", ""),

                "topic":
                    result.get("topic", ""),

                "difficulty":
                    result.get("difficulty", ""),

                "question_type":
                    result.get("question_type", ""),

                "reason":
                    result.get("reason", "")
            }

        ]


        print(
            "First question:",
            question
        )


        # -----------------------------------------------
        # RETURN TO FRONTEND
        # -----------------------------------------------

        return jsonify({

            "success": True,

            "question_number": 1,

            "total_questions": 10,

            "question": question

        })


    except Exception as e:

        print(
            "\nInterview start error:"
        )

        print(
            str(e)
        )


        return jsonify({

            "success": False,

            "message":
                str(e)

        }), 500
        
# ==========================================================
# SUBMIT ANSWER + GENERATE NEXT QUESTION
# ==========================================================

@app.route(
    "/api/interview/answer",
    methods=["POST"]
)
def submit_interview_answer():

    # ======================================================
    # CHECK CANDIDATE SESSION
    # ======================================================

    if "candidate" not in session:

        return jsonify({
            "success": False,
            "message": "Candidate session not found."
        }), 401


    # ======================================================
    # GET REQUEST DATA
    # ======================================================

    data = request.get_json(
        silent=True
    )


    if not data:

        return jsonify({
            "success": False,
            "message": "Request data is missing."
        }), 400


    answer = str(
        data.get(
            "answer",
            ""
        )
    ).strip()


    if not answer:

        return jsonify({
            "success": False,
            "message": "Candidate answer is empty."
        }), 400


    # ======================================================
    # GET INTERVIEW SESSION
    # ======================================================

    interview_history = session.get(
        "interview_history",
        []
    )


    current_question_number = session.get(
        "interview_question_number",
        1
    )


    # ======================================================
    # SAVE CANDIDATE ANSWER
    # ======================================================

    interview_history.append({

        "role": "candidate",

        "question_number":
            current_question_number,

        "answer":
            answer

    })


    print("\n====================================")
    print("CANDIDATE ANSWER")
    print("====================================")

    print(
        "Question number:",
        current_question_number
    )

    print(
        "Answer:",
        answer
    )


    # ======================================================
    # CHECK TOTAL QUESTIONS
    # ======================================================

    total_questions = 2


    if current_question_number >= total_questions:

        session["interview_history"] = \
            interview_history
            
        print("\n====================================")
        print("INTERVIEW COMPLETED")
        print("====================================")
      
        try:
    
            # ==================================================
            # GET CANDIDATE
            # ==================================================
    
            candidate = session["candidate"]
    
            application_id = candidate.get(
                "application_id"
            )
    
    
            if not application_id:
    
                raise Exception(
                    "Application ID missing."
                )
            
            from interview.interview_session import load_candidate_data
            
            profile,interview_plan,candidate_folder=\
                load_candidate_data(application_id)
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
                    interview_history,
                    file,
                    indent=4,
                    ensure_ascii=False
                )
    
            print(
                "Conversation history saved:"
            )
    
            print(
                conversation_path
            )
            # ==================================================
            # LOAD PROFILE + INTERVIEW PLAN
            # ==================================================
    
            from interview.interview_session import (
                load_candidate_data
            )
    
    
            profile, interview_plan, candidate_folder = \
                load_candidate_data(
                    application_id
                )
    
    
            # ==================================================
            # JOB ROLE
            # ==================================================
    
            # job_role = profile.get(
            #     "job_role",
            #     "AI/ML Intern"
            # )
            
            job_role = candidate.get(
                "role",)
            
            print("Selected Job Role: in submit interview ", job_role)
    
    
            # ==================================================
            # GENERATE REPORT
            # ==================================================
    
            print("\n====================================")
            print("GENERATING INTERVIEW REPORT")
            print("====================================")
    
    
            report = generate_interview_report(
    
                candidate_profile=profile,
    
                interview_plan=interview_plan,
    
                application_id=application_id,
                conversation_history=interview_history,
    
                job_role=job_role
    
            )
    
    
            # ==================================================
            # SAVE REPORT
            # ==================================================
    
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
                "Interview report saved:"
            )
    
            print(
                report_path
            )
    
    
            print("\n====================================")
            print("REPORT GENERATION COMPLETED")
            print("====================================")
    
    
        except Exception as e:
    
            print(
                "\nReport generation failed:"
            )
    
            print(
                str(e)
            )
    
        return jsonify({
    
            "success": True,

            "interview_complete": True,

            "message":
                "Interview completed.",

            "total_questions":
                total_questions

        })
    
            

    # ======================================================
    # LOAD CANDIDATE DATA
    # ======================================================

    try:

        from interview.interview_session import (
            load_candidate_data
        )

        from interview.interview_engine import (
            generate_next_question
        )


        candidate = session["candidate"]


        application_id = candidate.get(
            "application_id"
        )


        if not application_id:

            return jsonify({

                "success": False,

                "message":
                    "Application ID missing."

            }), 400


        # ==================================================
        # LOAD PREPARED CANDIDATE
        # ==================================================

        profile, interview_plan, candidate_folder = \
            load_candidate_data(
                application_id
            )


        # ==================================================
        # GENERATE NEXT QUESTION
        # ==================================================

        next_result = generate_next_question(

            candidate_profile=profile,

            interview_plan=interview_plan,

            conversation_history=
                interview_history

        )


        next_question = next_result.get(
            "question",
            ""
        )


        if not next_question:

            return jsonify({

                "success": False,

                "message":
                    "Unable to generate next question."

            }), 500


        # ==================================================
        # NEXT QUESTION NUMBER
        # ==================================================

        next_question_number = \
            current_question_number + 1


        # ==================================================
        # SAVE NEXT QUESTION
        # ==================================================

        interview_history.append({

            "role": "interviewer",

            "question_number":
                next_question_number,

            "question":
                next_question,

            "stage":
                next_result.get(
                    "stage",
                    ""
                ),

            "topic":
                next_result.get(
                    "topic",
                    ""
                ),

            "difficulty":
                next_result.get(
                    "difficulty",
                    ""
                ),

            "question_type":
                next_result.get(
                    "question_type",
                    ""
                ),

            "reason":
                next_result.get(
                    "reason",
                    ""
                )

        })


        # ==================================================
        # UPDATE FLASK SESSION
        # ==================================================

        session["interview_history"] = \
            interview_history


        session["interview_question_number"] = \
            next_question_number


        # ==================================================
        # LOG
        # ==================================================

        print("\n====================================")
        print("NEXT INTERVIEW QUESTION")
        print("====================================")

        print(
            "Question number:",
            next_question_number
        )

        print(
            "Question:",
            next_question
        )


        # ==================================================
        # RETURN TO FRONTEND
        # ==================================================

        return jsonify({

            "success": True,

            "interview_complete": False,

            "question_number":
                next_question_number,

            "total_questions":
                total_questions,

            "question":
                next_question

        })


    except Exception as e:

        print(
            "\nInterview answer error:"
        )

        print(
            str(e)
        )


        return jsonify({

            "success": False,

            "message":
                str(e)

        }), 500   
        
# ==========================================================
# LOGOUT
# ==========================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(
        "/login"
    )


# ==========================================================
# RUN
# ==========================================================

if __name__ == "__main__":

    app.run(

        host="127.0.0.1",

        port=5001,

        debug=True

    )