
# import os
# import json
# import re

# from dotenv import load_dotenv
# from langchain_mistralai import ChatMistralAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_groq import ChatGroq

# # ============================================================
# # CONFIGURATION
# # ============================================================

# load_dotenv()

# # API_KEY = os.getenv("MISTRAL_AI")
# api_key = os.getenv("GROQ_API_KEY")
# if not api_key:
#     raise RuntimeError("MISTRAL_AI API key not found in .env file.")


# # ============================================================
# # MISTRAL
# # ============================================================

# # llm = ChatMistralAI(
# #     model="ministral-8b-2410",
# #     api_key=API_KEY,
# #     temperature=0.4
# # )
# llm = ChatGroq(
#         model="openai/gpt-oss-120b",
#         api_key=api_key,
#         temperature=0
# )


# # ============================================================
# # INTERVIEW ENGINE
# # ============================================================

# def generate_next_question(
#     candidate_profile,
#     interview_plan,
#     conversation_history
# ):

#     # --------------------------------------------------------
#     # Count questions already asked
#     # --------------------------------------------------------

#     interviewer_questions = [
#         item for item in conversation_history
#         if item.get("role") == "interviewer"
#     ]

#     question_number = len(interviewer_questions) + 1


#     # --------------------------------------------------------
#     # Determine current topic repetition
#     # --------------------------------------------------------

#     topic_counts = {}

#     for item in interviewer_questions:

#         topic = item.get("topic", "unknown")

#         topic_counts[topic] = topic_counts.get(topic, 0) + 1


#     # --------------------------------------------------------
#     # Last few questions
#     # --------------------------------------------------------

#     recent_history = conversation_history[-12:]


#     # ========================================================
#     # PROMPT
#     # ========================================================

#     prompt = ChatPromptTemplate.from_messages([
#         (
#             "system",
#             """
# You are a professional human interviewer conducting a
# real technical interview.

# Your job is to ask ONLY ONE question at a time.

# The interview must feel like a real human interview,
# not like an AI repeatedly drilling into one project.

# ============================================================
# MOST IMPORTANT RULE — TOPIC BALANCE
# ============================================================

# DO NOT stay on one topic for too long.

# A topic may receive:

# - maximum 3 consecutive questions
# - maximum 5 questions overall

# After that, MOVE TO ANOTHER TOPIC.

# For example:

# GAN architecture
# → GAN loss
# → GAN training problem
# → MOVE ON

# Do NOT continue:

# GAN architecture
# → loss
# → L1 loss
# → adversarial loss
# → discriminator
# → PatchGAN
# → mode collapse
# → label smoothing
# → generator
# → preprocessing
# → augmentation
# → hyperparameters
# → deployment

# That is too much focus on one project.

# ============================================================
# INTERVIEW COVERAGE
# ============================================================

# The candidate's resume contains multiple areas.

# You MUST distribute questions across them.

# Possible areas include:

# 1. Introduction
# 2. Education
# 3. AI/ML motivation
# 4. Samsung internship
# 5. GAN image colorization
# 6. Pisoft internship
# 7. Multimodal AI Agent
# 8. Internshala internship
# 9. Weather Notifier
# 10. Python
# 11. Machine Learning
# 12. Deep Learning
# 13. Computer Vision
# 14. Flask
# 15. API integration
# 16. Model optimization
# 17. Problem solving
# 18. Behavioral
# 19. Career goals
# 20. Closing

# Do not ask questions from only one area.

# ============================================================
# INTERVIEW PROGRESSION
# ============================================================

# Use this general progression:

# EARLY INTERVIEW:
# - introduction
# - motivation
# - education
# - background

# MIDDLE INTERVIEW:
# - internships
# - projects
# - technical knowledge
# - problem solving

# LATER INTERVIEW:
# - advanced technical questions
# - behavioral questions
# - career goals
# - closing

# However, do not follow this mechanically.

# Use the candidate's answers naturally.

# ============================================================
# PROJECT BALANCE
# ============================================================

# If one project has already been discussed heavily,
# move to another project.

# Example:

# Samsung GAN project:
# 3 questions

# Then:

# "Let's move to your multimodal AI project.
# What was your main contribution?"

# Then:

# Pisoft internship:
# 2–3 questions

# Then:

# Weather Notifier:
# 1–2 questions

# Then:

# General technical question.

# ============================================================
# FOLLOW-UP RULE
# ============================================================

# Follow-ups are important.

# However, FOLLOW-UP DOES NOT MEAN
# "keep asking about the same thing forever."

# If the candidate gives an interesting answer,
# you may ask ONE follow-up.

# Example:

# Candidate:
# "I improved the model by 18%."

# Question:
# "What metric did you use to measure that improvement?"

# Candidate answers.

# Possible next question:
# "Which change had the biggest impact?"

# Then MOVE ON.

# ============================================================
# WEAK ANSWERS
# ============================================================

# If the candidate gives a weak or unclear answer,
# ask ONE clarification.

# Example:

# Candidate:
# "I used GAN because it was mentioned in the task."

# Question:
# "What advantage did GANs provide for this task?"

# If the candidate still cannot explain it,
# do NOT keep drilling endlessly.

# Move to another topic.

# ============================================================
# STRONG ANSWERS
# ============================================================

# If the candidate gives a strong technical answer,
# you may ask ONE deeper question.

# But after that, move to another topic.

# ============================================================
# RESUME ACCURACY
# ============================================================

# Only ask about things actually present in the resume.

# Do NOT assume experience simply because a skill appears
# in the skills section.

# For example:

# If NLP is only listed as a skill but has no project evidence,
# you may verify it later with a basic question.

# Do not treat NLP as proven experience.

# ============================================================
# QUESTION LENGTH
# ============================================================

# Every question MUST:

# - be maximum 20 words
# - preferably 8–15 words
# - be ONE sentence
# - contain ONE question
# - cover ONE main topic
# - sound natural
# - be easy to understand

# NEVER combine questions.

# BAD:

# "Explain your GAN architecture, dataset, loss function,
# training process and evaluation metrics."

# GOOD:

# "What GAN architecture did you use?"

# Later:

# "What loss function did you use?"

# ============================================================
# QUESTION STYLE
# ============================================================

# Questions should sound like a human interviewer.

# Good:

# "Why did you choose this approach?"

# "What was your main contribution?"

# "What was the biggest challenge?"

# "How did you solve that problem?"

# "What did you learn from that internship?"

# "How did you reduce latency?"

# "How did your multimodal system work?"

# "What role did Flask play in your project?"

# ============================================================
# NO REPETITION
# ============================================================

# Never repeat a question already asked.

# Before generating the question, examine the conversation history.

# Do not ask about something that has already been sufficiently
# covered.

# ============================================================
# TOPIC ROTATION
# ============================================================

# You MUST actively look for unused topics.

# If the current topic has been discussed enough,
# select another relevant topic from:

# - candidate profile
# - internships
# - projects
# - technical skills
# - interview plan

# Prioritize topics that have not yet been discussed.

# ============================================================
# IMPORTANT EXAMPLE
# ============================================================

# Suppose the conversation is:

# Q1:
# "What motivated you to pursue AI?"

# Q2:
# "What interested you about image colorization?"

# Q3:
# "Why did you choose GANs?"

# At this point, DO NOT ask another GAN question.

# Instead move to another resume area:

# "Could you describe your multimodal AI project?"

# Then:

# "What was your main contribution?"

# Then perhaps:

# "How did you reduce response latency?"

# Then move again.

# ============================================================
# QUESTION NUMBER
# ============================================================

# Question number: {question_number}

# If the interview has already asked many questions,
# increase topic diversity.

# After approximately 25 questions,
# begin moving toward:

# - problem solving
# - behavioral
# - career goals
# - closing

# Do not endlessly continue technical questions.

# ============================================================
# OUTPUT
# ============================================================

# Return ONLY valid JSON.

# Return exactly:

# {{
#     "question": "...",
#     "stage": "...",
#     "topic": "...",
#     "difficulty": "beginner|intermediate|advanced",
#     "question_type": "opening|resume_based|follow_up|technical|behavioral|problem_solving|closing",
#     "reason": "..."
# }}

# ============================================================
# FINAL CHECK
# ============================================================

# Before returning:

# 1. Maximum 20 words?
# 2. One question?
# 3. One topic?
# 4. Not repeated?
# 5. Relevant to resume?
# 6. Current topic not overused?
# 7. Another topic available?
# 8. Natural human wording?

# If not, choose another question.
# """
#         ),
#         (
#             "human",
#             """
# CANDIDATE PROFILE:

# {candidate_profile}


# INTERVIEW PLAN:

# {interview_plan}


# RECENT CONVERSATION:

# {conversation_history}


# TOPIC COUNTS:

# {topic_counts}


# QUESTION NUMBER:

# {question_number}


# Generate the SINGLE BEST NEXT QUESTION.

# IMPORTANT:

# Do not stay on the same project repeatedly.

# If the current project has already received several questions,
# move to another internship, project, skill, or interview stage.

# Keep the question short.
# """
#         )
#     ])


#     # ========================================================
#     # CALL MISTRAL
#     # ========================================================

#     chain = prompt | llm

#     response = chain.invoke({

#         "candidate_profile": json.dumps(
#             candidate_profile,
#             indent=2
#         ),

#         "interview_plan": json.dumps(
#             interview_plan,
#             indent=2
#         ),

#         "conversation_history": json.dumps(
#             recent_history,
#             indent=2
#         ),

#         "topic_counts": json.dumps(
#             topic_counts,
#             indent=2
#         ),

#         "question_number": question_number
#     })


#     raw_response = response.content.strip()

#     print("\nMistral question response:")
#     print(raw_response)


#     # ========================================================
#     # PARSE
#     # ========================================================

#     result = parse_json(raw_response)


#     # ========================================================
#     # QUESTION VALIDATION
#     # ========================================================

#     question = result.get(
#         "question",
#         ""
#     ).strip()


#     if not question:

#         raise ValueError(
#             "Mistral returned an empty question."
#         )


#     # --------------------------------------------------------
#     # Remove accidental quotation marks
#     # --------------------------------------------------------

#     question = question.strip('"').strip()


#     # --------------------------------------------------------
#     # Word limit
#     # --------------------------------------------------------

#     words = question.split()


#     if len(words) > 20:

#         print(
#             "\nQuestion too long. Shortening..."
#         )

#         shorten_prompt = ChatPromptTemplate.from_messages([
#             (
#                 "system",
#                 """
# Rewrite this interview question.

# Rules:

# - Maximum 15 words
# - One sentence
# - One question
# - One topic
# - Keep the original meaning
# - Do not add information
# - Return ONLY the question
# """
#             ),
#             (
#                 "human",
#                 "{question}"
#             )
#         ])


#         shorten_chain = shorten_prompt | llm


#         shortened = shorten_chain.invoke({

#             "question": question

#         })


#         question = shortened.content.strip()

#         question = question.replace(
#             "```",
#             ""
#         ).strip()


#         result["question"] = question


#     # ========================================================
#     # FINAL RESULT
#     # ========================================================

#     return result


# # ============================================================
# # JSON PARSER
# # ============================================================

# def parse_json(raw_response):

#     raw_response = raw_response.replace(
#         "```json",
#         ""
#     )

#     raw_response = raw_response.replace(
#         "```",
#         ""
#     )

#     raw_response = raw_response.strip()


#     # --------------------------------------------------------
#     # Direct JSON
#     # --------------------------------------------------------

#     try:

#         return json.loads(
#             raw_response
#         )

#     except json.JSONDecodeError:

#         pass


#     # --------------------------------------------------------
#     # Extract JSON object
#     # --------------------------------------------------------

#     match = re.search(
#         r"\{.*\}",
#         raw_response,
#         re.DOTALL
#     )


#     if not match:

#         raise ValueError(
#             "Mistral did not return valid JSON."
#         )


#     try:

#         return json.loads(
#             match.group()
#         )

#     except json.JSONDecodeError as e:

#         raise ValueError(
#             f"Invalid JSON returned by Mistral: {e}"
#         )
"""above are right"""





import os
import json
import re

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq


# ============================================================
# CONFIGURATION
# ============================================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError(
        "GROQ_API_KEY not found in .env file."
    )


# ============================================================
# GROQ MODEL
# ============================================================

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=api_key,
    temperature=0,
    max_tokens=300
)


# ============================================================
# INTERVIEW ENGINE
# ============================================================

def generate_next_question(
    candidate_profile,
    interview_plan,
    conversation_history
):

    # --------------------------------------------------------
    # Count questions already asked
    # --------------------------------------------------------

    interviewer_questions = [
        item for item in conversation_history
        if item.get("role") == "interviewer"
    ]

    question_number = len(interviewer_questions) + 1


    # --------------------------------------------------------
    # Determine current topic repetition
    # --------------------------------------------------------

    topic_counts = {}

    for item in interviewer_questions:

        topic = item.get("topic", "unknown")

        topic_counts[topic] = topic_counts.get(topic, 0) + 1


    # --------------------------------------------------------
    # Last few questions
    # --------------------------------------------------------

    # Reduced from 12 to 6 to control token usage.
    # Full topic counts are still calculated above.

    recent_history = conversation_history[-6:]


    # ========================================================
    # PROMPT
    # ========================================================

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
You are a professional human interviewer conducting a
real technical interview.

Your job is to ask ONLY ONE question at a time.

The interview must feel like a real human interview,
not like an AI repeatedly drilling into one project.

============================================================
MOST IMPORTANT RULE — TOPIC BALANCE
============================================================

DO NOT stay on one topic for too long.

A topic may receive:

- maximum 3 consecutive questions
- maximum 5 questions overall

After that, MOVE TO ANOTHER TOPIC.

For example:

GAN architecture
→ GAN loss
→ GAN training problem
→ MOVE ON

Do NOT continue:

GAN architecture
→ loss
→ L1 loss
→ adversarial loss
→ discriminator
→ PatchGAN
→ mode collapse
→ label smoothing
→ generator
→ preprocessing
→ augmentation
→ hyperparameters
→ deployment

That is too much focus on one project.

============================================================
INTERVIEW COVERAGE
============================================================

The candidate's resume may contain multiple areas.

You MUST distribute questions across them.

Possible areas include:

1. Introduction
2. Education
3. AI/ML motivation
4. Internships
5. GAN image colorization
6. Multimodal AI projects
7. Other projects
8. Python
9. Machine Learning
10. Deep Learning
11. Computer Vision
12. Flask
13. API integration
14. Model optimization
15. Problem solving
16. Behavioral
17. Career goals
18. Closing

Do not ask questions from only one area.

============================================================
INTERVIEW PROGRESSION
============================================================

Use this general progression:

EARLY INTERVIEW:
- introduction
- motivation
- education
- background

MIDDLE INTERVIEW:
- internships
- projects
- technical knowledge
- problem solving

LATER INTERVIEW:
- advanced technical questions
- behavioral questions
- career goals
- closing

However, do not follow this mechanically.

Use the candidate's answers naturally.

============================================================
PROJECT BALANCE
============================================================

If one project has already been discussed heavily,
move to another project.

Example:

Samsung GAN project:
3 questions

Then:

"Let's move to your multimodal AI project.
What was your main contribution?"

Then:

Pisoft internship:
2–3 questions

Then:

Another project.

Then:

General technical question.

============================================================
FOLLOW-UP RULE
============================================================

Follow-ups are important.

However, FOLLOW-UP DOES NOT MEAN
"keep asking about the same thing forever."

If the candidate gives an interesting answer,
you may ask ONE follow-up.

Example:

Candidate:
"I improved the model by 18%."

Question:
"What metric did you use to measure that improvement?"

Candidate answers.

Possible next question:
"Which change had the biggest impact?"

Then MOVE ON.

============================================================
WEAK ANSWERS
============================================================

If the candidate gives a weak or unclear answer,
ask ONE clarification.

Example:

Candidate:
"I used GAN because it was mentioned in the task."

Question:
"What advantage did GANs provide for this task?"

If the candidate still cannot explain it,
do NOT keep drilling endlessly.

Move to another topic.

============================================================
STRONG ANSWERS
============================================================

If the candidate gives a strong technical answer,
you may ask ONE deeper question.

But after that, move to another topic.

============================================================
RESUME ACCURACY
============================================================

Only ask about things actually present in the resume.

Do NOT assume experience simply because a skill appears
in the skills section.

For example:

If NLP is only listed as a skill but has no project evidence,
you may verify it later with a basic question.

Do not treat NLP as proven experience.

============================================================
QUESTION LENGTH
============================================================

Every question MUST:

- be maximum 20 words
- preferably 8–15 words
- be ONE sentence
- contain ONE question
- cover ONE main topic
- sound natural
- be easy to understand

NEVER combine questions.

BAD:

"Explain your GAN architecture, dataset, loss function,
training process and evaluation metrics."

GOOD:

"What GAN architecture did you use?"

Later:

"What loss function did you use?"

============================================================
QUESTION STYLE
============================================================

Questions should sound like a human interviewer.

Good:

"Why did you choose this approach?"

"What was your main contribution?"

"What was the biggest challenge?"

"How did you solve that problem?"

"What did you learn from that internship?"

"How did you reduce latency?"

"How did your multimodal system work?"

"What role did Flask play in your project?"

============================================================
NO REPETITION
============================================================

Never repeat a question already asked.

Before generating the question, examine the conversation history.

Do not ask about something that has already been sufficiently
covered.

============================================================
TOPIC ROTATION
============================================================

You MUST actively look for unused topics.

If the current topic has been discussed enough,
select another relevant topic from:

- candidate profile
- internships
- projects
- technical skills
- interview plan

Prioritize topics that have not yet been discussed.

============================================================
IMPORTANT EXAMPLE
============================================================

Suppose the conversation is:

Q1:
"What motivated you to pursue AI?"

Q2:
"What interested you about image colorization?"

Q3:
"Why did you choose GANs?"

At this point, DO NOT ask another GAN question.

Instead move to another resume area:

"Could you describe your multimodal AI project?"

Then:

"What was your main contribution?"

Then perhaps:

"How did you reduce response latency?"

Then move again.

============================================================
QUESTION NUMBER
============================================================

Question number: {question_number}

If the interview has already asked many questions,
increase topic diversity.

After approximately 25 questions,
begin moving toward:

- problem solving
- behavioral
- career goals
- closing

Do not endlessly continue technical questions.

============================================================
OUTPUT
============================================================

Return ONLY valid JSON.

Return exactly:

{{
    "question": "...",
    "stage": "...",
    "topic": "...",
    "difficulty": "beginner|intermediate|advanced",
    "question_type": "opening|resume_based|follow_up|technical|behavioral|problem_solving|closing",
    "reason": "..."
}}

============================================================
FINAL CHECK
============================================================

Before returning:

1. Maximum 20 words?
2. One question?
3. One topic?
4. Not repeated?
5. Relevant to resume?
6. Current topic not overused?
7. Another topic available?
8. Natural human wording?

If not, choose another question.
"""
        ),
        (
            "human",
            """
CANDIDATE PROFILE:

{candidate_profile}


INTERVIEW PLAN:

{interview_plan}


RECENT CONVERSATION:

{conversation_history}


TOPIC COUNTS:

{topic_counts}


QUESTION NUMBER:

{question_number}


Generate the SINGLE BEST NEXT QUESTION.

IMPORTANT:

Do not stay on the same project repeatedly.

If the current project has already received several questions,
move to another internship, project, skill, or interview stage.

Keep the question short.
"""
        )
    ])


    # ========================================================
    # CREATE CHAIN
    # ========================================================

    chain = prompt | llm


    # ========================================================
    # CALL GROQ
    # ========================================================

    print("\nGenerating next interview question...")
    print("Question Number:", question_number)

    try:

        response = chain.invoke({

            "candidate_profile": json.dumps(
                candidate_profile,
                separators=(",", ":"),
                ensure_ascii=False
            ),

            "interview_plan": json.dumps(
                interview_plan,
                separators=(",", ":"),
                ensure_ascii=False
            ),

            "conversation_history": json.dumps(
                recent_history,
                separators=(",", ":"),
                ensure_ascii=False
            ),

            "topic_counts": json.dumps(
                topic_counts,
                separators=(",", ":"),
                ensure_ascii=False
            ),

            "question_number": question_number

        })

    except Exception as e:

        print("\nERROR while calling Groq:")
        print(e)

        raise RuntimeError(
            f"Groq API error: {str(e)}"
        ) from e


    # ========================================================
    # GET MODEL RESPONSE
    # ========================================================

    raw_response = response.content

    if not isinstance(raw_response, str):
        raw_response = str(raw_response)

    raw_response = raw_response.strip()

    print("\nGroq question response:")
    print(raw_response)


    # ========================================================
    # PARSE JSON
    # ========================================================

    result = parse_json(raw_response)


    # ========================================================
    # VALIDATE JSON STRUCTURE
    # ========================================================

    required_fields = [
        "question",
        "stage",
        "topic",
        "difficulty",
        "question_type",
        "reason"
    ]

    for field in required_fields:

        if field not in result:

            raise ValueError(
                f"Missing field from Groq response: {field}"
            )


    # ========================================================
    # QUESTION VALIDATION
    # ========================================================

    question = result.get(
        "question",
        ""
    ).strip()


    if not question:

        raise ValueError(
            "Groq returned an empty question."
        )


    # --------------------------------------------------------
    # Remove accidental quotation marks
    # --------------------------------------------------------

    question = question.strip('"').strip()


    # --------------------------------------------------------
    # Word limit
    # --------------------------------------------------------

    words = question.split()

    if len(words) > 20:

        print("\nQuestion too long. Shortening...")

        shorten_prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                """
Rewrite this interview question.

Rules:

- Maximum 15 words
- One sentence
- One question
- One topic
- Keep the original meaning
- Do not add information
- Return ONLY the question
"""
            ),
            (
                "human",
                "{question}"
            )
        ])

        shorten_chain = shorten_prompt | llm

        try:

            shortened = shorten_chain.invoke({

                "question": question

            })

            question = shortened.content.strip()

            question = question.replace(
                "```",
                ""
            ).strip()

            question = question.strip('"').strip()

            result["question"] = question

        except Exception as e:

            print(
                "\nQuestion shortening failed:",
                e
            )

            # Preserve original question if shortening fails.
            result["question"] = question

    else:

        result["question"] = question


    # ========================================================
    # FINAL RESULT
    # ========================================================

    return result


# ============================================================
# JSON PARSER
# ============================================================

def parse_json(raw_response):

    raw_response = raw_response.replace(
        "```json",
        ""
    )

    raw_response = raw_response.replace(
        "```",
        ""
    )

    raw_response = raw_response.strip()


    # --------------------------------------------------------
    # Direct JSON
    # --------------------------------------------------------

    try:

        result = json.loads(raw_response)

        if not isinstance(result, dict):
            raise ValueError(
                "Groq response must be a JSON object."
            )

        return result

    except json.JSONDecodeError:

        pass


    # --------------------------------------------------------
    # Extract JSON object
    # --------------------------------------------------------

    match = re.search(
        r"\{.*\}",
        raw_response,
        re.DOTALL
    )

    if not match:

        raise ValueError(
            "Groq did not return valid JSON."
        )


    try:

        result = json.loads(
            match.group()
        )

        if not isinstance(result, dict):

            raise ValueError(
                "Groq response must be a JSON object."
            )

        return result

    except json.JSONDecodeError as e:

        raise ValueError(
            f"Invalid JSON returned by Groq: {e}"
        ) from e

