# from flask import Flask, request, jsonify
# import os
# from datetime import datetime
# from Resume_Score import model
# app = Flask(__name__)

# UPLOAD_FOLDER = "received_resumes"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# @app.route("/parse-resume", methods=["POST"])
# def parse_resume():

#     # Check whether n8n sent a file
#     if "file" not in request.files:
#         return jsonify({
#             "success": False,
#             "message": "No file received"
#         }), 400

#     file = request.files["file"]

#     if file.filename == "":
#         return jsonify({
#             "success": False,
#             "message": "Empty filename"
#         }), 400

#     # Save the received PDF
#     filename = file.filename
#     save_path = os.path.join(UPLOAD_FOLDER, filename)

#     file.save(save_path)

#     print("\n================================")
#     print("RESUME RECEIVED FROM N8N")
#     print("Filename:", filename)
#     print("Saved at:", save_path)
#     print("================================\n")
#     role=input("enter job role")
#     result=model(save_path,role)
#     print("\nscore of the resume:\n",result)
#     return jsonify({
#         "success": True,
#         "message": "Resume received successfully",
#         "filename": filename,
#         "saved_path": save_path,
#         "Score":result
#     })


# @app.route("/", methods=["GET"])
# def home():
#     return "Resume API is running"


# if __name__ == "__main__":
#     app.run(
#         host="0.0.0.0",
#         port=5000,
#         debug=True
#     )
# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from werkzeug.utils import secure_filename

# from Resume_Score import model

# import os
# import uuid
# import traceback


# # ============================================================
# # FLASK APP
# # ============================================================

# app = Flask(__name__)

# CORS(app)


# # ============================================================
# # CONFIGURATION
# # ============================================================

# UPLOAD_FOLDER = os.path.join(
#     os.path.dirname(os.path.abspath(__file__)),
#     "temp_resumes"
# )

# os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# # Maximum resume size = 10 MB
# app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024


# ALLOWED_EXTENSIONS = {
#     "pdf"
# }


# # ============================================================
# # HELPER
# # ============================================================

# def allowed_file(filename):

#     if not filename:
#         return False

#     return (
#         "." in filename
#         and filename.rsplit(".", 1)[1].lower()
#         in ALLOWED_EXTENSIONS
#     )


# # ============================================================
# # HEALTH CHECK
# # ============================================================

# @app.route("/", methods=["GET"])
# def home():

#     return jsonify({
#         "success": True,
#         "service": "AI Interview Pro Resume Scoring API",
#         "status": "running",
#         "endpoint": "/parse-resume",
#         "method": "POST"
#     })


# # ============================================================
# # RESUME PARSE + SCORE
# # ============================================================

# @app.route("/parse-resume", methods=["POST"])
# def parse_resume():

#     temp_file = None

#     try:

#         print("\n==========================================")
#         print("      RESUME SCORING REQUEST")
#         print("==========================================")

#         # ----------------------------------------------------
#         # CHECK FILE
#         # ----------------------------------------------------

#         if "file" not in request.files:

#             return jsonify({
#                 "success": False,
#                 "error": "Resume file is missing. Expected field: file"
#             }), 400

#         file = request.files["file"]

#         if not file or not file.filename:

#             return jsonify({
#                 "success": False,
#                 "error": "No resume file was uploaded."
#             }), 400

#         # ----------------------------------------------------
#         # CHECK PDF
#         # ----------------------------------------------------

#         if not allowed_file(file.filename):

#             return jsonify({
#                 "success": False,
#                 "error": "Only PDF resume files are allowed."
#             }), 400

#         # ----------------------------------------------------
#         # GET ROLE
#         # ----------------------------------------------------

#         role = request.form.get("role", "").strip()

#         if not role:

#             return jsonify({
#                 "success": False,
#                 "error": "Job role is missing. n8n must send form field: role"
#             }), 400

#         # ----------------------------------------------------
#         # DISPLAY INFORMATION
#         # ----------------------------------------------------

#         print("Resume:", file.filename)
#         print("Role:", role)

#         # ----------------------------------------------------
#         # CREATE TEMPORARY FILE
#         # ----------------------------------------------------

#         original_name = secure_filename(
#             file.filename
#         )

#         unique_name = (
#             str(uuid.uuid4())
#             + "_"
#             + original_name
#         )

#         temp_file = os.path.join(
#             app.config["UPLOAD_FOLDER"],
#             unique_name
#         )

#         file.save(temp_file)

#         print("Temporary file:")
#         print(temp_file)

#         # ----------------------------------------------------
#         # CHECK FILE EXISTS
#         # ----------------------------------------------------

#         if not os.path.exists(temp_file):

#             raise FileNotFoundError(
#                 "Temporary resume file could not be created."
#             )

#         # ----------------------------------------------------
#         # CALL RESUME SCORE MODEL
#         # ----------------------------------------------------

#         print("\nCalling Resume_Score.model()...")

#         result = model(
#             temp_file,
#             role
#         )

#         print("\nResume scoring completed.")

#         print("Result:")
#         print(result)

#         # ----------------------------------------------------
#         # GET FINAL SCORE
#         # ----------------------------------------------------

#         score = result.get("Score")

#         if score is None:

#             raise ValueError(
#                 "Resume_Score.py did not return Score."
#             )

#         score = int(score)

#         # ----------------------------------------------------
#         # RETURN FORMAT REQUIRED BY N8N
#         # ----------------------------------------------------
#         #
#         # IMPORTANT:
#         #
#         # Your n8n Score get node uses:
#         #
#         # Number($json.Score.Score)
#         #
#         # Therefore Score must be an OBJECT.
#         #
#         # ----------------------------------------------------

#         response_data = {

#             "success": True,

#             "Score": {

#                 "Score": score,

#                 "technical_skills":
#                     result.get(
#                         "technical_skills",
#                         0
#                     ),

#                 "work_experience":
#                     result.get(
#                         "work_experience",
#                         0
#                     ),

#                 "projects":
#                     result.get(
#                         "projects",
#                         0
#                     ),

#                 "education":
#                     result.get(
#                         "education",
#                         0
#                     ),

#                 "job_role_relevance":
#                     result.get(
#                         "job_role_relevance",
#                         0
#                     ),

#                 "achievements":
#                     result.get(
#                         "achievements",
#                         0
#                     ),

#                 "decision":
#                     result.get(
#                         "decision",
#                         ""
#                     )
#             }

#         }

#         print("\n==========================================")
#         print("FINAL SCORE:", score)
#         print("==========================================")

#         return jsonify(
#             response_data
#         ), 200

#     # ========================================================
#     # FILE TOO LARGE
#     # ========================================================

#     except Exception as e:

#         print("\n==========================================")
#         print("ERROR")
#         print("==========================================")

#         print(str(e))

#         traceback.print_exc()

#         return jsonify({

#             "success": False,

#             "error": str(e)

#         }), 500

#     # ========================================================
#     # CLEAN TEMP FILE
#     # ========================================================

#     finally:

#         if temp_file and os.path.exists(temp_file):

#             try:

#                 os.remove(temp_file)

#                 print(
#                     "Temporary resume deleted."
#                 )

#             except Exception as cleanup_error:

#                 print(
#                     "Could not delete temporary file:",
#                     cleanup_error
#                 )


# # ============================================================
# # FILE SIZE ERROR
# # ============================================================

# @app.errorhandler(413)
# def request_entity_too_large(error):

#     return jsonify({

#         "success": False,

#         "error":
#             "Resume file is too large. Maximum size is 10 MB."

#     }), 413


# # ============================================================
# # START SERVER
# # ============================================================

# if __name__ == "__main__":

#     print("\n==========================================")
#     print("       AI INTERVIEW PRO API")
#     print("==========================================")

#     print(
#         "Server running on:"
#     )

#     print(
#         "http://localhost:5000"
#     )

#     print(
#         "Parse endpoint:"
#     )

#     print(
#         "POST http://localhost:5000/parse-resume"
#     )

#     print("==========================================\n")

#     app.run(
#         host="0.0.0.0",
#         port=5000,
#         debug=True
#     )

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from werkzeug.utils import secure_filename

from Resume_Score import model
import os
import traceback

app = Flask(__name__)
CORS(app)

# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "temp_resumes")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

ALLOWED_EXTENSIONS = {"pdf"}


# ============================================================
# CHECK FILE TYPE
# ============================================================

def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# ============================================================
# FRONTEND
# ============================================================

@app.route("/")
def home():

    return render_template("index.html")


# ============================================================
# HEALTH CHECK
# ============================================================

@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "success": True,
        "status": "running",
        "service": "AI Interview Pro Resume Scoring API"
    })


# ============================================================
# RESUME SCORING API
# ============================================================

@app.route("/parse-resume", methods=["POST"])
def parse_resume():

    temp_path = None

    try:

        # ----------------------------------------------------
        # CHECK FILE
        # ----------------------------------------------------

        if "file" not in request.files:

            return jsonify({
                "success": False,
                "error": "No resume file received."
            }), 400

        file = request.files["file"]

        if file.filename == "":

            return jsonify({
                "success": False,
                "error": "No resume selected."
            }), 400

        if not allowed_file(file.filename):

            return jsonify({
                "success": False,
                "error": "Only PDF resumes are supported."
            }), 400

        # ----------------------------------------------------
        # GET ROLE
        # ----------------------------------------------------

        role = request.form.get("role", "").strip()

        if not role:

            return jsonify({
                "success": False,
                "error": "Job role is required."
            }), 400

        # ----------------------------------------------------
        # SAVE TEMP PDF
        # ----------------------------------------------------

        filename = secure_filename(file.filename)

        temp_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )

        file.save(temp_path)

        print("\n==========================================")
        print("RESUME SCORING REQUEST")
        print("==========================================")
        print("File :", filename)
        print("Role :", role)

        # ----------------------------------------------------
        # RUN MISTRAL RESUME SCORING
        # ----------------------------------------------------

        result = model(
            temp_path,
            role
        )
        
        def role():
            return role
            
        # ----------------------------------------------------
        # RETURN RESULT
        # ----------------------------------------------------

        print("Score:", result["Score"])
        print("==========================================\n")

        return jsonify({

            "success": True,

            "Score": result["Score"],

            "technical_skills":
                result["technical_skills"],

            "work_experience":
                result["work_experience"],

            "projects":
                result["projects"],

            "education":
                result["education"],

            "job_role_relevance":
                result["job_role_relevance"],

            "achievements":
                result["achievements"],

            "decision":
                result["decision"]

        })

    except Exception as e:

        print("\n==========================================")
        print("ERROR")
        print("==========================================")

        traceback.print_exc()

        return jsonify({

            "success": False,

            "error": str(e)

        }), 500

    finally:

        # ----------------------------------------------------
        # DELETE TEMP FILE
        # ----------------------------------------------------

        if temp_path and os.path.exists(temp_path):

            try:

                os.remove(temp_path)

            except Exception:

                pass


# ============================================================
# RUN SERVER
# ============================================================

if __name__ == "__main__":

    print("\n==========================================")
    print("       AI INTERVIEW PRO")
    print("==========================================")

    print("Frontend:")
    print("http://localhost:5000")

    print("\nResume API:")
    print("http://localhost:5000/parse-resume")

    print("\nHealth:")
    print("http://localhost:5000/health")

    print("\nServer starting...")
    print("==========================================\n")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )