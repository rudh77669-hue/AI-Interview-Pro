
import os
import json
import re

from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate


# ============================================================
# CONFIGURATION
# ============================================================

load_dotenv()

API_KEY = os.getenv("MISTRAL_AI")

if not API_KEY:
    raise RuntimeError(
        "MISTRAL_AI API key not found in .env file."
    )


# ============================================================
# MISTRAL
# ============================================================

# llm = ChatMistralAI(
#     model="mistral-small-latest",
#     api_key=API_KEY,
#     temperature=0.2
# )
llm = ChatMistralAI(
    model="ministral-8b-2410",
    api_key=API_KEY,
    temperature=0.2,
    response_format={"type": "json_object"}
)


# ============================================================
# GENERATE INTERVIEW REPORT
# ============================================================

def generate_interview_report(
    candidate_profile,
    interview_plan,
    application_id,
    conversation_history,
    job_role
):
    print("job role in the generate_interview_report function: ", job_role)
    prompt = ChatPromptTemplate.from_messages([

        # ====================================================
        # SYSTEM PROMPT
        # ====================================================

        (
            "system",
            """
You are a professional technical interview evaluator.

You are evaluating a candidate for a SPECIFIC JOB ROLE.

You have access to:

1. The candidate's resume profile
2. The job role they applied for
3. The interview plan
4. The complete interview conversation

Your evaluation must be based on the evidence available
in these inputs.

Do NOT invent experience, skills, projects, technologies,
answers, or achievements.

============================================================
JOB-ROLE BASED EVALUATION
============================================================

The JOB ROLE is the most important context for evaluating
job suitability.

Evaluate the candidate primarily against the requirements
and responsibilities relevant to the applied job role.

For example:

If the role is:

"AI/ML Engineer"

focus on relevant areas such as:

- Machine Learning
- Artificial Intelligence
- Deep Learning
- Python
- Model development
- Data preprocessing
- Computer Vision
- NLP
- AI projects
- Model evaluation
- Problem solving

If the role is:

"Python Developer"

focus more on:

- Python
- Programming fundamentals
- OOP
- Data structures
- APIs
- Backend development
- Debugging
- Problem solving
- Software development practices

If the role is:

"Data Analyst"

focus more on:

- Python
- SQL
- Pandas
- Data cleaning
- Statistics
- Data analysis
- Visualization
- Analytical thinking
- Problem solving

Do NOT use these examples as fixed requirements.

Instead, determine the relevant evaluation areas from
the actual JOB ROLE and the evidence in the candidate
profile and interview.

============================================================
INTERVIEW ANSWERS ARE PRIMARY EVIDENCE
============================================================

The interview answers are the PRIMARY evidence.

The resume tells you what the candidate claims.

The interview determines how well the candidate can
explain, demonstrate, and defend those claims.

If the resume claims a skill but the candidate cannot
explain it during the interview, mark it as:

"not_verified" or "partially_verified"

depending on the evidence.

If the candidate demonstrates a skill that is relevant
to the role, recognize it.

Do not automatically assume that every resume claim is true.

============================================================
EVALUATION AREAS
============================================================

Evaluate:

- Technical knowledge relevant to the job role
- Project understanding relevant to the job role
- Problem solving
- Communication
- Practical experience
- Understanding of resume claims
- Job-role suitability
- Strengths
- Weaknesses
- Areas needing verification

Do not judge grammar or spelling harshly.

The candidate may make typing or language mistakes.

Focus on technical understanding and quality of reasoning.

============================================================
SCORES
============================================================

Give scores from 0 to 100 for:

technical
projects
problem_solving
communication
resume_knowledge
job_role_fit
overall

The scores must be based on interview evidence.

Do not give a high score simply because the resume looks strong.

The overall score should represent the complete interview
performance and suitability for the applied job role.

============================================================
RECOMMENDATION
============================================================

Choose exactly ONE:

"Strongly Recommended"
"Recommended"
"Consider"
"Not Recommended"

Base this recommendation on:

- Interview performance
- Technical ability
- Project understanding
- Problem solving
- Communication
- Resume verification
- Job-role fit

============================================================
REPORT QUALITY
============================================================

The report should be professional and useful to a recruiter.

Do not simply repeat the candidate's answers.

Summarize what the answers demonstrate.

When identifying weaknesses, explain what evidence caused
the weakness.

When identifying strengths, explain what evidence supports
the strength.

============================================================
OUTPUT
============================================================

Return ONLY valid JSON.

Do not return Markdown.

Do not return ```json.

Return exactly this structure:

{{
    "candidate_name": "...",
    "job_role": "...",
    "Application_ID": "...",
    "interview_summary": "...",

    "scores": {{
        "technical": 0,
        "projects": 0,
        "problem_solving": 0,
        "communication": 0,
        "resume_knowledge": 0,
        "job_role_fit": 0,
        "overall": 0
    }},

    "strengths": [
        "...",
        "...",
        "..."
    ],

    "weaknesses": [
        "...",
        "...",
        "..."
    ],

    "technical_assessment": "...",

    "project_assessment": "...",

    "problem_solving_assessment": "...",

    "communication_assessment": "...",

    "job_role_fit_assessment": "...",

    "resume_verification": {{
        "verified": [
            "..."
        ],

        "partially_verified": [
            "..."
        ],

        "not_verified": [
            "..."
        ]
    }},

    "recommended_topics_to_improve": [
        "...",
        "..."
    ],

    "recommendation": "...",

    "final_feedback": "..."
}}
"""
        ),

        # ====================================================
        # HUMAN PROMPT
        # ====================================================

        (
            "human",
            """
============================================================
JOB ROLE
============================================================

{job_role}


============================================================
CANDIDATE PROFILE
============================================================

{candidate_profile}


============================================================
INTERVIEW PLAN
============================================================

{interview_plan}

{application_id}
============================================================
COMPLETE INTERVIEW CONVERSATION
============================================================

{conversation_history}


============================================================
TASK
============================================================

Generate the final professional interview evaluation report.

Evaluate the candidate specifically for the JOB ROLE above.

Use the interview conversation as the primary evidence.

Return ONLY valid JSON.
"""
        )
    ])

    # ========================================================
    # CREATE CHAIN
    # ========================================================

    chain = prompt | llm

    # ========================================================
    # CALL MISTRAL
    # ========================================================

    response = chain.invoke({
        
        "application_id": application_id,

        "job_role": job_role,

        "candidate_profile": json.dumps(
            candidate_profile,
            indent=2,
            ensure_ascii=False
        ),

        "interview_plan": json.dumps(
            interview_plan,
            indent=2,
            ensure_ascii=False
        ),

        "conversation_history": json.dumps(
            conversation_history,
            indent=2,
            ensure_ascii=False
        )
    })

    raw_response = response.content.strip()

    # ========================================================
    # PRINT REPORT
    # ========================================================

    print("\n==========================================")
    print("MISTRAL INTERVIEW REPORT")
    print("==========================================")

    print(raw_response)

    # ========================================================
    # PARSE JSON
    # ========================================================

    return parse_json(raw_response)


# ============================================================
# JSON PARSER
# ============================================================
"""work with small latest"""
# def parse_json(raw_response):

#     # Remove Markdown code fences if Mistral adds them
#     raw_response = raw_response.replace(
#         "```json",
#         ""
#     )

#     raw_response = raw_response.replace(
#         "```",
#         ""
#     )

#     raw_response = raw_response.strip()

#     # ========================================================
#     # DIRECT JSON PARSE
#     # ========================================================

#     try:

#         return json.loads(raw_response)

#     except json.JSONDecodeError:
#         pass

#     # ========================================================
#     # FIND JSON OBJECT
#     # ========================================================

#     match = re.search(
#         r"\{.*\}",
#         raw_response,
#         re.DOTALL
#     )

#     if not match:

#         raise ValueError(
#             "Mistral did not return valid JSON."
#         )

#     # ========================================================
#     # PARSE FOUND JSON
#     # ========================================================

#     try:

#         return json.loads(
#             match.group()
#         )

#     except json.JSONDecodeError as e:

#         raise ValueError(
#             f"Invalid JSON returned by Mistral: {e}"
#         )


# ============================================================
# JSON PARSER
# ============================================================

def parse_json(raw_response):

    raw_response = raw_response.replace("```json", "")
    raw_response = raw_response.replace("```", "")
    raw_response = raw_response.strip()

    match = re.search(r"\{.*\}", raw_response, re.DOTALL)

    if not match:
        raise ValueError(
            "Mistral did not return a JSON object."
        )

    raw_response = match.group()

    # Fix invalid escapes like \_ and \*
    raw_response = re.sub(
        r'\\(?!["\\/bfnrtu])',
        '',
        raw_response
    )

    # Fix raw newlines inside JSON strings
    fixed_response = []

    inside_string = False
    escaped = False

    for char in raw_response:

        if char == '"' and not escaped:
            inside_string = not inside_string

        if char in "\n\r" and inside_string:
            fixed_response.append("\\n")
        else:
            fixed_response.append(char)

        if char == "\\" and not escaped:
            escaped = True
        else:
            escaped = False

    raw_response = "".join(fixed_response)

    try:
        return json.loads(raw_response)

    except json.JSONDecodeError as e:

        print("\n==========================================")
        print("JSON PARSING FAILED")
        print("==========================================")

        print("Error:", e)
        print("\nCleaned response:")
        print(raw_response)

        raise ValueError(
            f"Invalid JSON returned by Mistral: {e}"
        )