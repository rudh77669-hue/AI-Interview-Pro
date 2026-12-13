
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_mistralai import ChatMistralAI
# from langchain_core.prompts import ChatPromptTemplate
# from dotenv import load_dotenv

# import os
# import json
# import re


# def model(resume_path, role):
#     print("model is started ")
#     # ============================================================
#     # VALIDATE ROLE
#     # ============================================================

#     if not role:
#         raise ValueError("Job role cannot be empty.")

#     # ============================================================
#     # LOAD API KEY
#     # ============================================================

#     load_dotenv()

#     api_key = os.getenv("MISTRAL_AI")

#     if not api_key:
#         raise RuntimeError(
#             "MISTRAL_AI API key not found in .env file."
#         )

#     # ============================================================
#     # LOAD RESUME
#     # ============================================================

#     if not os.path.exists(resume_path):
#         raise FileNotFoundError(
#             f"Resume file not found: {resume_path}"
#         )

#     loader = PyPDFLoader(resume_path)

#     docs = loader.load()

#     resume_text = "\n".join(
#         doc.page_content
#         for doc in docs
#     )

#     if not resume_text.strip():
#         raise ValueError(
#             "Could not extract text from the resume."
#         )

#     print("Resume loaded successfully.")

#     # ============================================================
#     # MISTRAL MODEL
#     # ============================================================

#     llm = ChatMistralAI(
#         model="ministral-8b-2410",
#         api_key=api_key,
#         temperature=0
#     )
#     # llm = ChatMistralAI(
#     #     model="mistral-small-latest",
#     #     api_key=api_key,
#     #     temperature=0
#     # )

#     # ============================================================
#     # PROMPT
#     # ============================================================

#     prompt = ChatPromptTemplate.from_messages([
#         (
#             "system",
#             """
# You are an expert technical recruiter and evidence-based ATS
# resume evaluation system.

# Your task is to evaluate a candidate's resume for the requested
# job role.

# You MUST read the entire resume before scoring.

# The most important rule is:

# DO NOT give high scores simply because technologies or skills
# are listed in the Technical Skills section.

# A skill must receive substantial credit when there is actual
# evidence that the candidate USED that skill in:

# - an internship
# - a job
# - a project
# - research
# - an implementation
# - a measurable achievement


# ============================================================
# SCORING SYSTEM
# ============================================================

# TOTAL = 100 POINTS

# 1. Technical Skills       = 20 points
# 2. Work Experience        = 30 points
# 3. Projects               = 25 points
# 4. Education              = 10 points
# 5. Job Role Relevance     = 10 points
# 6. Achievements           = 5 points

# TOTAL = 100


# ============================================================
# 1. TECHNICAL SKILLS — 20 POINTS
# ============================================================

# Evaluate technical skills relevant to the requested role.

# IMPORTANT:

# Do NOT give large points simply because skills are listed.

# Evidence levels:

# LEVEL 1:
# Skill only appears in Technical Skills.

# Give minimal credit.

# LEVEL 2:
# Skill is demonstrated in a project.

# Give moderate credit.

# LEVEL 3:
# Skill is demonstrated during an internship/job.

# Give strong credit.

# LEVEL 4:
# Skill is demonstrated during professional work AND has
# measurable results.

# Give very strong credit.

# For example:

# "Machine Learning" listed in skills
# is NOT equivalent to:

# "Built and trained a machine learning model using
# Scikit-learn on a real dataset."

# Similarly:

# "TensorFlow" listed
# is NOT equivalent to:

# "Built a GAN using TensorFlow and processed 5,000+ images."


# ============================================================
# 2. WORK EXPERIENCE — 30 POINTS
# ============================================================

# Evaluate:

# Relevant internship/job experience       0-15
# Technical responsibilities                0-8
# Measurable achievements/results           0-7

# Give strong credit for:

# - AI/ML internships
# - software engineering internships
# - real AI/ML systems
# - model development
# - model training
# - model optimization
# - deployment
# - APIs
# - real datasets
# - real-time inference
# - measurable improvements

# Examples:

# "Improved accuracy by 18%"
# "Reduced latency by 30%"
# "Processed 5,000+ images"
# "Integrated 3+ ML models"

# These demonstrate practical impact.


# ============================================================
# 3. PROJECTS — 25 POINTS
# ============================================================

# Evaluate:

# Project relevance        0-10
# Technical complexity     0-8
# Implementation evidence  0-7

# Strong AI/ML projects include:

# - Machine Learning
# - Deep Learning
# - NLP
# - Computer Vision
# - GANs
# - LLM applications
# - RAG
# - Multimodal AI
# - AI agents
# - model deployment
# - real-time inference

# Do NOT treat a simple Python/API project as equivalent to
# a complex AI/ML project.

# Example:

# Weather application using an API
# should receive much less credit than:

# GAN-based image colorization using TensorFlow.


# ============================================================
# 4. EDUCATION — 10 POINTS
# ============================================================

# Evaluate degree relevance.

# For an AI/ML Engineer role:

# B.Tech/B.E. in:

# - Computer Science
# - AI/ML
# - Data Science
# - Software Engineering
# - related technical field

# should receive strong credit.

# Do not unnecessarily penalize a reasonable CGPA.


# ============================================================
# 5. JOB ROLE RELEVANCE — 10 POINTS
# ============================================================

# Evaluate how closely the candidate's actual demonstrated:

# - skills
# - internships
# - projects
# - responsibilities
# - experience

# match the requested job role.

# Do NOT calculate this using keyword frequency alone.


# ============================================================
# 6. ACHIEVEMENTS — 5 POINTS
# ============================================================

# Consider:

# - relevant certifications
# - awards
# - competitions
# - research
# - technical achievements
# - recognized internships
# - measurable accomplishments

# Do not give large points merely for having many certificates.


# ============================================================
# IMPORTANT RULES
# ============================================================

# 1. Read the COMPLETE resume.

# 2. Do not score using keyword frequency alone.

# 3. Do not assume a listed skill is practically known.

# 4. Give more credit to demonstrated skills.

# 5. Give strong credit to relevant internships.

# 6. Give strong credit to technically complex projects.

# 7. Give additional credit for measurable results.

# 8. Do not count the same achievement multiple times.

# 9. Do not artificially increase the score.

# 10. Do not artificially decrease the score.

# 11. Do not penalize missing skills heavily if they are not
#     required for the requested role.

# 12. Do not consider:

#     - name
#     - gender
#     - age
#     - phone number
#     - email
#     - address
#     - photograph
#     - other personal information

# 13. Score only professional and educational qualifications.

# 14. A candidate with fewer strongly demonstrated skills can
#     score higher than a candidate with many merely listed skills.

# 15. Calculate each category independently.

# 16. NEVER calculate the final score yourself.

# 17. Return only the six category scores as JSON.


# ============================================================
# JSON OUTPUT
# ============================================================

# Return EXACTLY this structure:

# {{
#     "technical_skills": 0,
#     "work_experience": 0,
#     "projects": 0,
#     "education": 0,
#     "job_role_relevance": 0,
#     "achievements": 0
# }}

# Maximum values:

# technical_skills: 20
# work_experience: 30
# projects: 25
# education: 10
# job_role_relevance: 10
# achievements: 5

# Do not return a total.

# Do not return explanations.

# Do not use markdown.

# Return ONLY valid JSON.
# """
#         ),

#         (
#             "human",
#             """
# JOB ROLE:

# {role}


# RESUME:

# {resume}
# """
#         )
#     ])

#     # ============================================================
#     # CREATE CHAIN
#     # ============================================================

#     chain = prompt | llm

#     # ============================================================
#     # SCORE
#     # ============================================================
#     print("job role in the model function: ", role)
#     return scoring(
#         chain,
#         role,
#         resume_text
#     )


# def scoring(chain, role, resume_text):

#     if not role:
#         raise ValueError(
#             "Job role cannot be empty."
#         )

#     # ============================================================
#     # SEND TO MISTRAL
#     # ============================================================

#     print("\nAnalyzing resume...")
#     print("Job Role:", role)

#     try:

#         response = chain.invoke({
#             "resume": resume_text,
#             "role": role
#         })

#     except Exception as e:

#         print("\nERROR while calling Mistral:")
#         print(e)

#         raise RuntimeError(
#             f"Mistral API error: {str(e)}"
#         )

#     # ============================================================
#     # GET MODEL RESPONSE
#     # ============================================================

#     raw_response = response.content.strip()

#     print("\nMistral raw response:")
#     print(raw_response)

#     # ============================================================
#     # CLEAN JSON
#     # ============================================================

#     raw_response = raw_response.replace(
#         "```json",
#         ""
#     )

#     raw_response = raw_response.replace(
#         "```",
#         ""
#     )

#     raw_response = raw_response.strip()

#     # ============================================================
#     # PARSE JSON
#     # ============================================================

#     try:

#         scores = json.loads(
#             raw_response
#         )

#     except json.JSONDecodeError:

#         match = re.search(
#             r'\{.*\}',
#             raw_response,
#             re.DOTALL
#         )

#         if not match:

#             raise ValueError(
#                 "Mistral did not return valid JSON."
#             )

#         try:

#             scores = json.loads(
#                 match.group()
#             )

#         except json.JSONDecodeError:

#             raise ValueError(
#                 "Invalid JSON returned by Mistral."
#             )

#     # ============================================================
#     # REQUIRED FIELDS
#     # ============================================================

#     required_fields = [

#         "technical_skills",

#         "work_experience",

#         "projects",

#         "education",

#         "job_role_relevance",

#         "achievements"

#     ]

#     # ============================================================
#     # CHECK REQUIRED FIELDS
#     # ============================================================

#     for field in required_fields:

#         if field not in scores:

#             raise ValueError(
#                 f"Missing field from Mistral response: {field}"
#             )

#     # ============================================================
#     # MAXIMUM SCORES
#     # ============================================================

#     maximums = {

#         "technical_skills": 20,

#         "work_experience": 30,

#         "projects": 25,

#         "education": 10,

#         "job_role_relevance": 10,

#         "achievements": 5

#     }

#     # ============================================================
#     # VALIDATE SCORES
#     # ============================================================

#     for field, maximum in maximums.items():

#         value = scores[field]

#         if isinstance(value, bool):

#             raise ValueError(
#                 f"{field} must be a number."
#             )

#         if not isinstance(
#             value,
#             (int, float)
#         ):

#             raise ValueError(
#                 f"{field} must be a number."
#             )

#         if value < 0 or value > maximum:

#             raise ValueError(
#                 f"{field} must be between "
#                 f"0 and {maximum}."
#             )

#     # ============================================================
#     # CALCULATE FINAL SCORE
#     # ============================================================

#     total_score = (

#         scores["technical_skills"]

#         + scores["work_experience"]

#         + scores["projects"]

#         + scores["education"]

#         + scores["job_role_relevance"]

#         + scores["achievements"]

#     )

#     total_score = int(
#         round(total_score)
#     )

#     # ============================================================
#     # DETERMINE RECOMMENDATION
#     # ============================================================

#     if total_score >= 80:

#         decision = "Strong Match"

#     elif total_score >= 70:

#         decision = "Good Match"

#     elif total_score >= 60:

#         decision = "Moderate Match"

#     elif total_score >= 50:

#         decision = "Weak Match"

#     else:

#         decision = "Poor Match"

#     # ============================================================
#     # PRINT RESULT
#     # ============================================================

#     print("\n")
#     print("==========================================")
#     print("          RESUME EVALUATION")
#     print("==========================================")

#     print(
#         f"Technical Skills      : "
#         f"{scores['technical_skills']}/20"
#     )

#     print(
#         f"Work Experience       : "
#         f"{scores['work_experience']}/30"
#     )

#     print(
#         f"Projects              : "
#         f"{scores['projects']}/25"
#     )

#     print(
#         f"Education             : "
#         f"{scores['education']}/10"
#     )

#     print(
#         f"Job Role Relevance    : "
#         f"{scores['job_role_relevance']}/10"
#     )

#     print(
#         f"Achievements          : "
#         f"{scores['achievements']}/5"
#     )

#     print("------------------------------------------")

#     print(
#         f"FINAL SCORE           : "
#         f"{total_score}/100"
#     )

#     print(
#         f"RECOMMENDATION        : "
#         f"{decision}"
#     )

#     print("==========================================")

#     # ============================================================
#     # RETURN COMPLETE RESULT
#     # ============================================================
#     print(f"total score is :{total_score}")
#     return {

#         "Score": total_score,

#         "technical_skills":
#             scores["technical_skills"],

#         "work_experience":
#             scores["work_experience"],

#         "projects":
#             scores["projects"],

#         "education":
#             scores["education"],

#         "job_role_relevance":
#             scores["job_role_relevance"],

#         "achievements":
#             scores["achievements"],

#         "decision":
#             decision
#     }

from langchain_community.document_loaders import PyPDFLoader
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

import os
import json
import re


def model(resume_path, role):
    print("model is started ")
    # ============================================================
    # VALIDATE ROLE
    # ============================================================

    if not role:
        raise ValueError("Job role cannot be empty.")

    # ============================================================
    # LOAD API KEY
    # ============================================================

    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY not found in .env file."
        )

    # ============================================================
    # LOAD RESUME
    # ============================================================

    if not os.path.exists(resume_path):
        raise FileNotFoundError(
            f"Resume file not found: {resume_path}"
        )

    loader = PyPDFLoader(resume_path)

    docs = loader.load()

    resume_text = "\n".join(
        doc.page_content
        for doc in docs
    )

    if not resume_text.strip():
        raise ValueError(
            "Could not extract text from the resume."
        )

    print("Resume loaded successfully.")

    # ============================================================
    # MISTRAL MODEL
    # ============================================================

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=api_key,
        temperature=0
    )
    # llm = ChatMistralAI(
    #     model="mistral-small-latest",
    #     api_key=api_key,
    #     temperature=0
    # )

    # ============================================================
    # PROMPT
    # ============================================================

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
You are an expert technical recruiter and evidence-based ATS
resume evaluation system.

Your task is to evaluate a candidate's resume for the requested
job role.

You MUST read the entire resume before scoring.

The most important rule is:

DO NOT give high scores simply because technologies or skills
are listed in the Technical Skills section.

A skill must receive substantial credit when there is actual
evidence that the candidate USED that skill in:

- an internship
- a job
- a project
- research
- an implementation
- a measurable achievement


============================================================
SCORING SYSTEM
============================================================

TOTAL = 100 POINTS

1. Technical Skills       = 20 points
2. Work Experience        = 30 points
3. Projects               = 25 points
4. Education              = 10 points
5. Job Role Relevance     = 10 points
6. Achievements           = 5 points

TOTAL = 100


============================================================
1. TECHNICAL SKILLS — 20 POINTS
============================================================

Evaluate technical skills relevant to the requested role.

IMPORTANT:

Do NOT give large points simply because skills are listed.

Evidence levels:

LEVEL 1:
Skill only appears in Technical Skills.

Give minimal credit.

LEVEL 2:
Skill is demonstrated in a project.

Give moderate credit.

LEVEL 3:
Skill is demonstrated during an internship/job.

Give strong credit.

LEVEL 4:
Skill is demonstrated during professional work AND has
measurable results.

Give very strong credit.

For example:

"Machine Learning" listed in skills
is NOT equivalent to:

"Built and trained a machine learning model using
Scikit-learn on a real dataset."

Similarly:

"TensorFlow" listed
is NOT equivalent to:

"Built a GAN using TensorFlow and processed 5,000+ images."


============================================================
2. WORK EXPERIENCE — 30 POINTS
============================================================

Evaluate:

Relevant internship/job experience       0-15
Technical responsibilities                0-8
Measurable achievements/results           0-7

Give strong credit for:

- AI/ML internships
- software engineering internships
- real AI/ML systems
- model development
- model training
- model optimization
- deployment
- APIs
- real datasets
- real-time inference
- measurable improvements

Examples:

"Improved accuracy by 18%"
"Reduced latency by 30%"
"Processed 5,000+ images"
"Integrated 3+ ML models"

These demonstrate practical impact.


============================================================
3. PROJECTS — 25 POINTS
============================================================

Evaluate:

Project relevance        0-10
Technical complexity     0-8
Implementation evidence  0-7

Strong AI/ML projects include:

- Machine Learning
- Deep Learning
- NLP
- Computer Vision
- GANs
- LLM applications
- RAG
- Multimodal AI
- AI agents
- model deployment
- real-time inference

Do NOT treat a simple Python/API project as equivalent to
a complex AI/ML project.

Example:

Weather application using an API
should receive much less credit than:

GAN-based image colorization using TensorFlow.


============================================================
4. EDUCATION — 10 POINTS
============================================================

Evaluate degree relevance.

For an AI/ML Engineer role:

B.Tech/B.E. in:

- Computer Science
- AI/ML
- Data Science
- Software Engineering
- related technical field

should receive strong credit.

Do not unnecessarily penalize a reasonable CGPA.


============================================================
5. JOB ROLE RELEVANCE — 10 POINTS
============================================================

Evaluate how closely the candidate's actual demonstrated:

- skills
- internships
- projects
- responsibilities
- experience

match the requested job role.

Do NOT calculate this using keyword frequency alone.


============================================================
6. ACHIEVEMENTS — 5 POINTS
============================================================

Consider:

- relevant certifications
- awards
- competitions
- research
- technical achievements
- recognized internships
- measurable accomplishments

Do not give large points merely for having many certificates.


============================================================
IMPORTANT RULES
============================================================

1. Read the COMPLETE resume.

2. Do not score using keyword frequency alone.

3. Do not assume a listed skill is practically known.

4. Give more credit to demonstrated skills.

5. Give strong credit to relevant internships.

6. Give strong credit to technically complex projects.

7. Give additional credit for measurable results.

8. Do not count the same achievement multiple times.

9. Do not artificially increase the score.

10. Do not artificially decrease the score.

11. Do not penalize missing skills heavily if they are not
    required for the requested role.

12. Do not consider:

    - name
    - gender
    - age
    - phone number
    - email
    - address
    - photograph
    - other personal information

13. Score only professional and educational qualifications.

14. A candidate with fewer strongly demonstrated skills can
    score higher than a candidate with many merely listed skills.

15. Calculate each category independently.

16. NEVER calculate the final score yourself.

17. Return only the six category scores as JSON.


============================================================
JSON OUTPUT
============================================================

Return EXACTLY this structure:

{{
    "technical_skills": 0,
    "work_experience": 0,
    "projects": 0,
    "education": 0,
    "job_role_relevance": 0,
    "achievements": 0
}}

Maximum values:

technical_skills: 20
work_experience: 30
projects: 25
education: 10
job_role_relevance: 10
achievements: 5

Do not return a total.

Do not return explanations.

Do not use markdown.

Return ONLY valid JSON.
"""
        ),

        (
            "human",
            """
JOB ROLE:

{role}


RESUME:

{resume}
"""
        )
    ])

    # ============================================================
    # CREATE CHAIN
    # ============================================================

    chain = prompt | llm

    # ============================================================
    # SCORE
    # ============================================================
    print("job role in the model function: ", role)
    return scoring(
        chain,
        role,
        resume_text
    )


def scoring(chain, role, resume_text):

    if not role:
        raise ValueError(
            "Job role cannot be empty."
        )

    # ============================================================
    # SEND TO MISTRAL
    # ============================================================

    print("\nAnalyzing resume...")
    print("Job Role:", role)

    try:

        response = chain.invoke({
            "resume": resume_text,
            "role": role
        })

    except Exception as e:

        # print("\nERROR while calling Mistral:")
        print("\nERROR while calling Groq:")
        print(e)

        # raise RuntimeError(
        #     f"Mistral API error: {str(e)}"
        # )
        raise RuntimeError(
            f"Groq API error: {str(e)}"
        )
    # ============================================================
    # GET MODEL RESPONSE
    # ============================================================

    raw_response = response.content.strip()

    print("\nMistral raw response:")
    print(raw_response)

    # ============================================================
    # CLEAN JSON
    # ============================================================

    raw_response = raw_response.replace(
        "```json",
        ""
    )

    raw_response = raw_response.replace(
        "```",
        ""
    )

    raw_response = raw_response.strip()

    # ============================================================
    # PARSE JSON
    # ============================================================

    try:

        scores = json.loads(
            raw_response
        )

    except json.JSONDecodeError:

        match = re.search(
            r'\{.*\}',
            raw_response,
            re.DOTALL
        )

        if not match:

            raise ValueError(
                "Mistral did not return valid JSON."
            )

        try:

            scores = json.loads(
                match.group()
            )

        except json.JSONDecodeError:

            raise ValueError(
                "Invalid JSON returned by Mistral."
            )

    # ============================================================
    # REQUIRED FIELDS
    # ============================================================

    required_fields = [

        "technical_skills",

        "work_experience",

        "projects",

        "education",

        "job_role_relevance",

        "achievements"

    ]

    # ============================================================
    # CHECK REQUIRED FIELDS
    # ============================================================

    for field in required_fields:

        if field not in scores:

            raise ValueError(
                f"Missing field from Mistral response: {field}"
            )

    # ============================================================
    # MAXIMUM SCORES
    # ============================================================

    maximums = {

        "technical_skills": 20,

        "work_experience": 30,

        "projects": 25,

        "education": 10,

        "job_role_relevance": 10,

        "achievements": 5

    }

    # ============================================================
    # VALIDATE SCORES
    # ============================================================

    for field, maximum in maximums.items():

        value = scores[field]

        if isinstance(value, bool):

            raise ValueError(
                f"{field} must be a number."
            )

        if not isinstance(
            value,
            (int, float)
        ):

            raise ValueError(
                f"{field} must be a number."
            )

        if value < 0 or value > maximum:

            raise ValueError(
                f"{field} must be between "
                f"0 and {maximum}."
            )

    # ============================================================
    # CALCULATE FINAL SCORE
    # ============================================================

    total_score = (

        scores["technical_skills"]

        + scores["work_experience"]

        + scores["projects"]

        + scores["education"]

        + scores["job_role_relevance"]

        + scores["achievements"]

    )

    total_score = int(
        round(total_score)
    )

    # ============================================================
    # DETERMINE RECOMMENDATION
    # ============================================================

    if total_score >= 80:

        decision = "Strong Match"

    elif total_score >= 70:

        decision = "Good Match"

    elif total_score >= 60:

        decision = "Moderate Match"

    elif total_score >= 50:

        decision = "Weak Match"

    else:

        decision = "Poor Match"

    # ============================================================
    # PRINT RESULT
    # ============================================================

    print("\n")
    print("==========================================")
    print("          RESUME EVALUATION")
    print("==========================================")

    print(
        f"Technical Skills      : "
        f"{scores['technical_skills']}/20"
    )

    print(
        f"Work Experience       : "
        f"{scores['work_experience']}/30"
    )

    print(
        f"Projects              : "
        f"{scores['projects']}/25"
    )

    print(
        f"Education             : "
        f"{scores['education']}/10"
    )

    print(
        f"Job Role Relevance    : "
        f"{scores['job_role_relevance']}/10"
    )

    print(
        f"Achievements          : "
        f"{scores['achievements']}/5"
    )

    print("------------------------------------------")

    print(
        f"FINAL SCORE           : "
        f"{total_score}/100"
    )

    print(
        f"RECOMMENDATION        : "
        f"{decision}"
    )

    print("==========================================")

    # ============================================================
    # RETURN COMPLETE RESULT
    # ============================================================
    print(f"total score is :{total_score}")
    return {

        "Score": total_score,

        "technical_skills":
            scores["technical_skills"],

        "work_experience":
            scores["work_experience"],

        "projects":
            scores["projects"],

        "education":
            scores["education"],

        "job_role_relevance":
            scores["job_role_relevance"],

        "achievements":
            scores["achievements"],

        "decision":
            decision
    }

