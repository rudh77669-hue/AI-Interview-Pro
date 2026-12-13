import os
import requests

from dotenv import load_dotenv



import json
# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()


# ============================================================
# N8N CONFIGURATION
# ============================================================






N8N_BASE_URL_veryify =(
    "http://localhost:5678"
)


LOGIN_WEBHOOK_PATH = (
    "/webhook/student-interview"
)


LOGIN_WEBHOOK_URL = (
    N8N_BASE_URL_veryify.rstrip("/")
    + LOGIN_WEBHOOK_PATH
)


# ============================================================
# VERIFY STUDENT
# ============================================================

def verify_student(
    application_id,
    email
):

    payload = {

        "Application_ID":
            application_id.strip(),

        "Email":
            email.strip().lower()

    }


    try:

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


        response = requests.post(

            LOGIN_WEBHOOK_URL,

            json=payload,

            timeout=30

        )


        print(
            "n8n status:",
            response.status_code
        )


        print(
            "n8n response:",
            response.text
        )


        response.raise_for_status()


        # ----------------------------------------------------
        # CONVERT N8N RESPONSE TO JSON
        # ----------------------------------------------------

        result = response.json()


        return result


    except requests.exceptions.Timeout:

        print(
            "ERROR: n8n request timed out."
        )

        return {

            "success": False,

            "message":
                "The recruitment system took too long to respond."

        }


    except requests.exceptions.ConnectionError:

        print(
            "ERROR: Cannot connect to n8n."
        )

        return {

            "success": False,

            "message":
                "Unable to connect to the recruitment system."

        }


    except requests.exceptions.HTTPError as e:

        print(
            "ERROR: HTTP error:",
            str(e)
        )

        return {

            "success": False,

            "message":
                "The recruitment system returned an error."

        }


    except ValueError:

        print(
            "ERROR: n8n returned invalid JSON."
        )

        return {

            "success": False,

            "message":
                "Invalid response from recruitment system."

        }


    except Exception as e:

        print(
            "ERROR:",
            str(e)
        )

        return {

            "success": False,

            "message":
                "Unable to verify your application."

        }
        

# ============================================================
# CONFIGURATION
# ============================================================

N8N_BASE_URL = "http://localhost:5678"

N8N_WEBHOOK_PATH = "/webhook/student-application-file"

N8N_WEBHOOK_URL = (
    N8N_BASE_URL.rstrip("/")
    + N8N_WEBHOOK_PATH
)

# Folder where the downloaded resume will be saved
# DOWNLOAD_FOLDER = os.path.join(
#     os.path.dirname(os.path.abspath(__file__)),
#     "downloaded_resumes"
# )
DOWNLOAD_FOLDER =r"C:\Users\rudh7\Downloads\AI Interview Project\student_portal\downloaded_resumes"

os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


# ============================================================
# DOWNLOAD RESUME FROM N8N
# ============================================================

def get_resume_from_n8n(application_id, email):

    print("\n========================================")
    print("REQUESTING RESUME FROM N8N")
    print("========================================")

    print("Application ID:", application_id)
    print("Email:", email)

    # --------------------------------------------------------
    # Send Application ID + Email to n8n
    # --------------------------------------------------------

    payload = {
        "Application_id": application_id,
        "Email": email
    }

    try:

        response = requests.post(
            N8N_WEBHOOK_URL,
            json=payload,
            timeout=120
        )

    except requests.exceptions.RequestException as e:

        print("Could not connect to n8n.")
        print("Error:", e)

        return None


    # --------------------------------------------------------
    # CHECK RESPONSE
    # --------------------------------------------------------

    print("n8n status:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type"))

    if response.status_code != 200:

        print("\nN8N ERROR:")
        print(response.text)

        return None


    # --------------------------------------------------------
    # CHECK THAT N8N RETURNED A PDF
    # --------------------------------------------------------

    content_type = response.headers.get(
        "Content-Type",
        ""
    ).lower()

    if "application/pdf" not in content_type:

        print("\nERROR: n8n did not return a PDF.")

        print("Response:")
        print(response.text[:2000])

        return None


    # --------------------------------------------------------
    # CREATE FILE NAME
    # --------------------------------------------------------

    filename = f"{application_id}.pdf"

    save_path = os.path.join(
        DOWNLOAD_FOLDER,
        filename
    )


    # --------------------------------------------------------
    # SAVE PDF
    # --------------------------------------------------------

    try:

        with open(save_path, "wb") as file:

            file.write(response.content)

    except Exception as e:

        print("Could not save PDF.")
        print("Error:", e)

        return None


    # --------------------------------------------------------
    # VERIFY FILE
    # --------------------------------------------------------

    if not os.path.exists(save_path):

        print("File was not created.")

        return None


    file_size = os.path.getsize(save_path)

    if file_size == 0:

        print("Downloaded file is empty.")

        os.remove(save_path)

        return None


    print("\n========================================")
    print("RESUME DOWNLOADED SUCCESSFULLY")
    print("========================================")

    print("File:", save_path)
    print("Size:", file_size, "bytes")
    
    if save_path:
    
            print("\nResume available at:")
            print(save_path)
    
    else:
    
            print("\nResume could not be downloaded.")
    return save_path

# LOGIN_WEBHOOK_URL="http://localhost:5678/webhook-test/student-report"


# def send_report(application_id):
#     with open (f"C:/Users/rudh7/Downloads/AI Interview Project/student_portal/interview/candidate_data/{application_id}/interview_report.json",encoding="utf8") as file:
#         Report_data=json.load(file)
#     # print(data)
#     with open (f"C:/Users/rudh7/Downloads/AI Interview Project/student_portal/interview/candidate_data/{application_id}/conversation_history.json",encoding="utf8") as file:
#         conversation_data=json.load(file)
#     # print(data)
#     verify_student(Report_data,conversation_data)
    
    
# def verify_student(Report_data,conversation_data):

#     payload = {
#         "Conversation_history": conversation_data,
#         "Report": Report_data

#     }


#     try:

#         print(
#             "Sending login request to n8n..."
#         )

#         # print(
#         #     "Application ID:",
#         #     application_id
#         # )

#         # print(
#         #     "Email:",
#         #     email
#         # )


#         response = requests.post(

#             LOGIN_WEBHOOK_URL,

#             json=payload,

#             timeout=30

#         )
        
#         print(
#             "Response status code:",
#             response.status_code
#         )

#         print(
#             "Response text:",
#             response.text
#         )
        
#         result=response.json()
#         print(
#             "Response JSON:",
#             result
#         )
        
#     except requests.exceptions.RequestException as e:

#         print(
#             "Error occurred while sending login request to n8n:",
#             str(e)
#         )


# send_report("APP-20260914-152437")



