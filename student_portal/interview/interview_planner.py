import os
import json
import re

from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate


def create_interview_plan(candidate_profile):

    # ============================================================
    # LOAD API KEY
    # ============================================================

    load_dotenv()

    api_key = os.getenv("MISTRAL_AI")

    if not api_key:
        raise RuntimeError(
            "MISTRAL_AI API key not found in .env file."
        )

    # ============================================================
    # MODEL
    # ============================================================

    llm = ChatMistralAI(
        model="ministral-8b-2410",
        api_key=api_key,
        temperature=0,
        response_format={"type": "json_object"}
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
You are a senior professional technical interviewer.

Your task is to create an interview PLAN for a candidate.

You are NOT generating the actual interview questions yet.

The future interviewer will use this plan to dynamically
generate questions during the interview.

The interview must feel like a real professional interview,
not like a random technical quiz.

============================================================
INTERVIEW PRINCIPLES
============================================================

1. Start with a natural introduction.

2. Understand the candidate's background.

3. Discuss relevant experience from the resume.

4. Deeply investigate important projects.

5. Verify important technical claims.

6. Ask technical questions relevant to the candidate's field.

7. Increase difficulty when the candidate demonstrates strong
   understanding.

8. Decrease or adjust difficulty when the candidate struggles.

9. Use follow-up questions based on the candidate's answers.

10. Avoid asking questions about technologies that have no
    relevance to the candidate's background.

11. Avoid repeating the same topic unnecessarily.

12. Do not ask every skill listed on the resume.

13. Prioritize demonstrated experience over merely listed skills.

14. The interview should evaluate actual understanding rather
    than memorization.

15. The interviewer should be able to challenge claims made
    on the resume.

============================================================
INTERVIEW STAGES
============================================================

The plan can contain these stages:

1. introduction
2. background
3. experience
4. project_deep_dive
5. technical
6. problem_solving
7. behavioral
8. closing

Not every stage needs the same number of questions.

The plan should be customized to the candidate.

============================================================
TOPIC PRIORITY
============================================================

Give highest priority to:

1. Real internship/work experience
2. Major projects
3. Skills strongly demonstrated in those experiences
4. Technical fundamentals relevant to the candidate's field
5. Skills listed but not demonstrated

============================================================
FOLLOW-UP STRATEGY
============================================================

For important topics, specify what the interviewer should
investigate.

For example:

Candidate project:
GAN image colorization

Possible investigation areas:

- architecture
- candidate's personal contribution
- training process
- dataset
- preprocessing
- loss functions
- evaluation
- hyperparameter tuning
- problems encountered
- optimization
- deployment or practical considerations

Do NOT generate the actual questions.

Only define the areas to investigate.

============================================================
OUTPUT
============================================================

Return ONLY valid JSON.

Use exactly this structure:

{{
    "interview_goal": "",

    "candidate_focus": [],

    "stages": [
        {{
            "stage": "",
            "purpose": "",
            "priority": "",
            "topics": [],
            "skills_to_verify": [],
            "suggested_question_count": 0
        }}
    ],

    "deep_dive_topics": [
        {{
            "topic": "",
            "reason": "",
            "areas_to_investigate": []
        }}
    ],

    "technical_topics": [
        {{
            "topic": "",
            "difficulty_start": "",
            "reason": ""
        }}
    ],

    "verification_targets": [],

    "topics_to_avoid": []
}}

IMPORTANT:

Do not generate questions.

Do not invent information.

Use ONLY the candidate profile provided.

Return ONLY JSON.
"""
        ),

        (
            "human",
            """
CANDIDATE PROFILE:

{candidate_profile}
"""
        )
    ])

    # ============================================================
    # CHAIN
    # ============================================================

    chain = prompt | llm

    # ============================================================
    # CONVERT PROFILE TO JSON
    # ============================================================

    profile_json = json.dumps(
        candidate_profile,
        indent=2,
        ensure_ascii=False
    )

    # ============================================================
    # CALL MODEL
    # ============================================================

    print("\nCreating interview plan...")

    try:

        response = chain.invoke({
            "candidate_profile": profile_json
        })

    except Exception as e:

        raise RuntimeError(
            f"Mistral API error: {str(e)}"
        )

    # ============================================================
    # GET RESPONSE
    # ============================================================

    raw_response = response.content.strip()

    print("\nMistral interview plan:")
    print(raw_response)

    # ============================================================
    # CLEAN MARKDOWN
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
    raw_response = re.sub(
        r'\\(?!["\\/bfnrtu])',
        '',
        raw_response
    )
    # ============================================================
    # PARSE JSON
    # ============================================================

    try:

        plan = json.loads(raw_response)

    except json.JSONDecodeError:

        match = re.search(
            r"\{.*\}",
            raw_response,
            re.DOTALL
        )

        if not match:

            raise ValueError(
                "Mistral did not return valid JSON."
            )

        try:

            plan = json.loads(
                match.group()
            )

        except json.JSONDecodeError:

            raise ValueError(
                "Invalid JSON returned by Mistral."
            )

    return plan