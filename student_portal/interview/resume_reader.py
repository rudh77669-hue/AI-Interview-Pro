# # from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_core.documents  import Document
# from langchain_community.vectorstores import Chroma
# from langchain_mistralai import ChatMistralAI
# from dotenv import load_dotenv
# from langchain_core.prompts import ChatPromptTemplate
# import os 
# import json
# import re
# from langchain_huggingface import HuggingFaceEmbeddings
# load_dotenv()
# api_key=os.getenv("MISTRAL_AI")
# # dataa=PyPDFLoader("Anirudh_Resume.pdf")
# # doc=dataa.load()

# # print(doc[0].page_content)

# # data=[]

# # for page_num,page in enumerate(doc,start=1):
    
    
# #     data.append({"page": page_num, "content": page.page_content if page.page_content.strip() else "No content"})

# # 
# # with open("data.json","r",encoding="utf-8") as f:
# #     data=json.load(f)

# # for item in data:
# #     text=item["content"]
    
# #     # Remove extra spaces
# #     text = re.sub(r"\s+", " ", text)

# #     # Remove page numbers like "Page 1"
# #     text = re.sub(r"Page\s+\d+", "", text)

# #     # Remove repeated header
# #     # text = text.replace("WHO Guidelines 2024", "")
# #     item["content"]=text

# # data = [item for item in data if item["content"] != "No content"]
# # with open("data.json", "w", encoding="utf-8") as f:
# #         json.dump(data, f, indent=4, ensure_ascii=False)


# with open("data.json","r",encoding="utf-8") as f:
#     data=json.load(f)
#     # json.dump(data,f,ensure_ascii=False,indent=4)
    
# print("json loaded sucess")
# Documentt=[]
# for i in data:
#     Documentt.append(
#         Document(
#             page_content=i["content"],
#             metadata={
#                 "page":i["page"]
#             }
#         )
#     )
    
# spliteer=RecursiveCharacterTextSplitter(
#     chunk_size=100,
#     chunk_overlap=20

# )

# chunks=spliteer.split_documents(Documentt)

# print(len(chunks))

# embeddings=HuggingFaceEmbeddings()
# # for i,data in enumerate(chunks,start=1):
# #     print(f"[{i}]\n")
# #     print(data)

# vectorestore=Chroma.from_documents(
#     documents=chunks,
#     embedding=embeddings
# )

# retriver=vectorestore.as_retriever(
#     search_type="mmr",
#     search_kwargs={"k":2,
#     "fetch_k":10,
#     "lambda_mult":0.5}
# )

# llm = ChatMistralAI(
#     model="mistral-small-latest",
#     api_key=api_key,
#     temperature=0.3
# )
# llm = ChatMistralAI(
#     model="ministral-8b-2410",
#     api_key=api_key,
#     temperature=0.3
# )

# Template= ChatPromptTemplate.from_messages([
#     (
#         "system",
#         """You are ai agent that answer question from given context.

# """
#     ),
#     (
#         "human",
#         """Context:
# {context}

# Question:
# {question}
# """
#     )
# ])
# chain=Template|llm
# print("rag created")

# print("enter 0 for exit")
# while True:
#     query=input("you:")

#     if query=="0":
#         break

#     docs=retriver.invoke(query)

#     context="".join(
#         [doc.page_content for doc in docs]
#     )
    
#     final_prompt=Template.invoke({
#         "context":context,
#         "question":query
#     })
    
#     final_promptt=chain.invoke({
#             "context":context,
#             "question":query
#         })
#     print("\n first anser\n","="*50)
    
#     response=llm.invoke(final_prompt)
#     print(response.content)

#     print("\n Second anser\n","="*50)
#     print(final_promptt.content)
    
    
    
    
"""this is two code without chunks """
    
    
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_core.documents  import Document
# from langchain_chroma import Chroma
# from langchain_mistralai import ChatMistralAI
# from dotenv import load_dotenv
# from langchain_core.prompts import ChatPromptTemplate
# import os 
# import json
# import re

# from langchain_huggingface import HuggingFaceEmbeddings
# load_dotenv()
# api_key=os.getenv("MISTRAL_AI")

# respond = []
# asked_questions = []
# covered_topics = []

# with open("data.json","r",encoding="utf-8") as f:
#     data=json.load(f)
   
# print("json loaded sucess")
# Documentt=[]
# for i in data:
#     Documentt.append(
#         Document(
#             page_content=i["content"],
#             metadata={
#                 "page":i["page"]
#             }
#         )
#     )
# # print(Documentt)  


# embeddings=HuggingFaceEmbeddings()

# # vectorestore=Chroma.from_documents(

# #     documents=Documentt,
# #     embedding=embeddings,
# #     persist_directory="chroma_db"
# # )
# vectorestore=Chroma(
#     persist_directory="chroma_db",embedding_function=embeddings
# )
# retriver=vectorestore.as_retriever(
#     search_type="mmr",
#     search_kwargs={"k":2,
#     "fetch_k":10,
#     "lambda_mult":0.5}
# )
# # retriver.persist()
# llm = ChatMistralAI(
#     model="mistral-small-latest",
#     api_key=api_key,
#     temperature=0.3
# )


# llm = ChatMistralAI(
#     model="ministral-8b-2410",
#     api_key=api_key,
#     temperature=0.3
# )


# print("Hello Nice to meet you!")
# Template= ChatPromptTemplate.from_messages([
# (
#         "system",
#         """You are an interviewer. 
#         - Review the resume context. 
#         - Ask question one by one, based on the candidate’s field and experiences.
#         - And also monitor what student provide response.
#         - Ask question as per the level of the student easy,medium,hard not say to student only understand which question have to ask. 
#         - Do not add extra commentary or alternative phrasing provide question in simple format.
#         """
#     ),

#     (
#         "human",
#         """Context:
# {context}

# Question:
# {response}
# """
#     )
# ])

# chain=Template|llm
# print("rag created")

# print("enter 0 for exit")

# question=0

# while True:
    
#     if question==11:
#         break
#     response=input("you:")

#     if response=="0":
#         break

#     docs=retriver.invoke(response)

#     context="".join(
#         [doc.page_content for doc in docs]
#     )
    
#     final_prompt=chain.invoke({
#         "context":context,
#         "response":response
#     }).content.strip()
    
#     print("\n first anser\n","="*50)
#     print(question)
#     # responsee=llm.invoke(final_prompt)
#     print(final_prompt)
    
#     respond.append({"question":final_prompt,"answer":response})
#     question=question+1

# report_prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an interviewer summarizing the interview. Create a structured report with strengths, weaknesses, and overall impression."),
#     ("human", "Answers:\n{answers}")
# ])

# final_report = llm.invoke(report_prompt.invoke({"answers": respond}))
# print("\nFinal Interview Report:\n", final_report.content)
    




"""vhstguwhicjis"""


# from langchain_core.documents  import Document
# from langchain_chroma import Chroma
# from langchain_mistralai import ChatMistralAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_huggingface import HuggingFaceEmbeddings
# from dotenv import load_dotenv
# import os 
# import json
# import time
# load_dotenv()
# api_key=os.getenv("MISTRAL_AI")

# respond = []
# asked_questions = []
# covered_topics = []

# with open("data.json","r",encoding="utf-8") as f:
#     data=json.load(f)
   
# print("json loaded sucess")
# Documentt=[]
# for i in data:
#     Documentt.append(
#         Document(
#             page_content=i["content"],
#             metadata={
#                 "page":i["page"]
#             }
#         )
#     )

# embeddings=HuggingFaceEmbeddings()


# vectorestore=Chroma(
#     persist_directory="chroma_db",embedding_function=embeddings
# )
# retriver=vectorestore.as_retriever(
#     search_type="mmr",
#     search_kwargs={"k":4,
#     "fetch_k":10,
#     "lambda_mult":0.5}
# )

# llm = ChatMistralAI(
#     model="mistral-small-latest",
#     api_key=api_key,
#     temperature=0.3
# )
# llm = ChatMistralAI(
#     model="ministral-8b-2410",
#     api_key=api_key,
#     temperature=0.3
# )
# print("Hello Nice to meet you!")

# Template = ChatPromptTemplate.from_messages([
#     (
#         "system",
#         """
# You are an AI technical interviewer.

# Your job is to conduct a realistic technical interview based on the candidate's resume.

# Rules:

# 1. Ask exactly ONE question.
# 2. Ask questions based on the candidate's resume, skills, projects and experience.
# 3. Start with easy questions and gradually increase difficulty.
# 4. Do NOT repeat a previous question.
# 5. Do NOT ask a different question that tests essentially the same concept as a previous question.
# 6. After discussing one concept, move to another relevant concept.
# 7. Use previous answers to decide the next question.
# 8. If the candidate gives a weak answer, ask a simpler follow-up question.
# 9. If the candidate gives a strong answer, gradually increase the difficulty.
# 10. Prefer questions about the candidate's actual projects and technologies.
# 11. Do not explain the question.
# 12. Do not provide the answer.
# 13. Do not provide multiple questions.
# 14. Output only the next interview question.

# Previously asked questions:
# {asked_questions}

# Previous answers:
# {previous_answers}

# Topics already covered:
# {covered_topics}

# Candidate resume/context:
# {context}

# Candidate's latest answer:
# {response}
# """
#     )
# ])

# chain=Template|llm
# print("rag created")

# print("enter 0 for exit")

# question=0
# import speech_recognition as sr
# def command():
#     global question
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         try:
#             r.adjust_for_ambient_noise(source, duration=1)
#             audio = r.listen(source,timeout=10,phrase_time_limit=15)
#             response= r.recognize_google(audio, language='en-in')
#             print("You said:", response)
#             # return response.lower()
#         except:
#             print("Sorry, I can't understand. can you say again")
#             command()
#             # speak("Sorry, I can't understand. can you say again")
#             # return ""
#     while True:
        
#         if question==10:
#             break
#         # response=input("you:")
    
#         if response=="0":
#             break
    
#         # docs=retriver.invoke(response)
#         docs = retriver.invoke(
#         "candidate skills projects experience technical background"
#         )
#         context="\n".join(
#             [doc.page_content for doc in docs]
#         )
#         previous_questions = "\n".join(
#             asked_questions
#         )
    
#         previous_answers = "\n".join(
#             [item["answer"] for item in respond]
#         )
#         previous_topics = "\n".join(
#             covered_topics
#         )
        
#         result = chain.invoke({
#             "context": context,
#             "response": response,
#             "asked_questions": previous_questions,
#             "previous_answers": previous_answers,
#             "covered_topics": previous_topics
#         })
        
#         final_question = result.content.strip()
        
#         print("\nAI:", final_question)
    
#         respond.append({
#             "question": final_question,
#             "answer": response
#         })
        
#         asked_questions.append(final_question)
#         question += 1
#         command()
# command()
# report_prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an interviewer summarizing the interview. Create a structured report with strengths, weaknesses, and overall impression."),
#     ("human", "Answers:\n{answers}")
# ])

# final_report = llm.invoke(report_prompt.invoke({"answers": respond}))
# print("\nFinal Interview Report:\n", final_report.content)
    




# from langchain_mistralai import ChatMistralAI
# from langchain_core.prompts import ChatPromptTemplate
# from dotenv import load_dotenv

# import os
# import json
# import time
# import re


# # ============================================================
# # CONFIGURATION
# # ============================================================

# MAX_QUESTIONS = 10

# MODEL_NAME = "mistral-small-latest"
# MODEL_NAME = "ministral-8b-2410"

# MIN_QUESTION_WORDS = 6
# MAX_QUESTION_WORDS = 25


# # ============================================================
# # 1. LOAD ENVIRONMENT
# # ============================================================

# load_dotenv()

# api_key = os.getenv("MISTRAL_AI")

# if not api_key:
#     raise ValueError(
#         "MISTRAL_AI API key not found in .env file"
#     )


# # ============================================================
# # 2. LOAD RESUME
# # ============================================================

# try:

#     with open(
#         "data.json",
#         "r",
#         encoding="utf-8"
#     ) as f:

#         data = json.load(f)

# except FileNotFoundError:

#     raise FileNotFoundError(
#         "data.json was not found."
#     )

# except json.JSONDecodeError:

#     raise ValueError(
#         "data.json contains invalid JSON."
#     )


# print("Resume JSON loaded successfully.")


# # ============================================================
# # 3. PREPARE RESUME CONTEXT
# # ============================================================

# resume_parts = []

# for item in data:

#     if not isinstance(item, dict):
#         continue

#     content = item.get(
#         "content",
#         ""
#     )

#     if content:

#         resume_parts.append(
#             str(content)
#         )


# resume_context = "\n\n".join(
#     resume_parts
# )


# if not resume_context.strip():

#     raise ValueError(
#         "No resume content found in data.json."
#     )


# print(
#     f"Resume context prepared: "
#     f"{len(resume_context)} characters"
# )


# # ============================================================
# # 4. LOAD MISTRAL
# # ============================================================

# llm = ChatMistralAI(

#     model=MODEL_NAME,

#     api_key=api_key,

#     temperature=0.2
# )


# print(
#     f"Mistral model loaded: {MODEL_NAME}"
# )


# # ============================================================
# # 5. RETRY FUNCTION
# # ============================================================

# def invoke_with_retry(
#     chain,
#     input_data,
#     retries=3
# ):

#     last_error = None

#     for attempt in range(retries):

#         try:

#             return chain.invoke(
#                 input_data
#             )

#         except Exception as e:

#             last_error = e

#             error_message = str(e).lower()

#             # Rate limit / temporary server problem

#             if (
#                 "429" in error_message
#                 or "rate limit" in error_message
#                 or "capacity" in error_message
#                 or "timeout" in error_message
#             ):

#                 wait_time = (
#                     4 * (attempt + 1)
#                 )

#                 print(
#                     f"\nTemporary Mistral problem."
#                     f" Retrying in "
#                     f"{wait_time} seconds..."
#                 )

#                 time.sleep(
#                     wait_time
#                 )

#             else:

#                 raise

#     raise RuntimeError(
#         f"Mistral request failed: "
#         f"{last_error}"
#     )


# # ============================================================
# # 6. CLEAN JSON
# # ============================================================

# def clean_json_response(text):

#     if not text:
#         return ""

#     text = text.strip()

#     # Remove markdown fences

#     text = re.sub(
#         r"^```json\s*",
#         "",
#         text,
#         flags=re.IGNORECASE
#     )

#     text = re.sub(
#         r"^```\s*",
#         "",
#         text
#     )

#     text = re.sub(
#         r"\s*```$",
#         "",
#         text
#     )

#     return text.strip()


# # ============================================================
# # 7. EXTRACT JSON OBJECT
# # ============================================================

# def extract_json(text):

#     text = clean_json_response(
#         text
#     )

#     # Direct JSON

#     try:

#         return json.loads(text)

#     except Exception:
#         pass


#     # Find JSON object

#     match = re.search(
#         r"\{.*\}",
#         text,
#         re.DOTALL
#     )

#     if not match:

#         raise ValueError(
#             "AI did not return valid JSON."
#         )


#     json_text = match.group()

#     try:

#         return json.loads(
#             json_text
#         )

#     except json.JSONDecodeError:

#         raise ValueError(
#             "Could not parse AI JSON response."
#         )


# # ============================================================
# # 8. ANSWER EVALUATION PROMPT
# # ============================================================

# # ============================================================
# # 8. ANSWER EVALUATION PROMPT
# # ============================================================

# evaluation_prompt = ChatPromptTemplate.from_messages(
#     [

#         (
#             "system",

#             """
# You are an expert technical interviewer.

# Your job is to evaluate a candidate's answer to ONE
# technical interview question.

# Evaluate ONLY what the candidate actually demonstrated.

# Do NOT give credit because the resume contains a skill.

# Do NOT assume the candidate knows something they did
# not demonstrate.

# Do NOT invent facts.

# Be strict but fair.

# Evaluate:

# 1. correctness
# 2. technical understanding
# 3. reasoning
# 4. practical understanding
# 5. communication

# Use this scoring scale:

# 90-100 = excellent
# 75-89  = good
# 60-74  = average
# 40-59  = weak
# 0-39   = very weak

# The score should represent the quality of THIS answer,
# not the entire candidate.

# Return ONLY JSON.

# Format:

# {{
#     "score": 0,
#     "level": "excellent",
#     "strength": "short explanation",
#     "weakness": "short explanation",
#     "technical_feedback": "short explanation",
#     "should_probe_topic": true
# }}

# Rules:

# - score must be an integer from 0 to 100
# - level must be one of:
#   excellent
#   good
#   average
#   weak
#   very_weak

# - should_probe_topic should be true ONLY if another
#   question about this topic would meaningfully evaluate
#   the candidate.

# Do not use markdown.
# """
#         ),

#         (
#             "human",

#             """
# Resume:

# {resume_context}

# Interview Question:

# {question}

# Candidate Answer:

# {answer}
# """
#         )

#     ]
# )

# evaluation_chain = (
#     evaluation_prompt
#     | llm
# )


# # ============================================================
# # 9. QUESTION GENERATION PROMPT
# # ============================================================

# # ============================================================
# # 9. QUESTION GENERATION PROMPT
# # ============================================================

# question_prompt = ChatPromptTemplate.from_messages(
#     [

#         (
#             "system",

#             """
# You are a professional HUMAN technical interviewer.

# You are conducting a real technical interview.

# Your job is to generate ONE useful next question.

# ============================================================
# MOST IMPORTANT RULE
# ============================================================

# The candidate's resume is the PRIMARY source of truth.

# You MUST use only technologies, projects, education,
# experience, skills and achievements actually supported
# by the resume.

# NEVER invent:

# - technologies
# - frameworks
# - projects
# - companies
# - responsibilities
# - metrics
# - tools
# - certifications
# - experience

# If something is not in the resume, do not claim that
# the candidate has experience with it.

# ============================================================
# QUESTION STYLE
# ============================================================

# The question must sound like something a real interviewer
# would say.

# Keep it:

# - natural
# - conversational
# - short
# - specific
# - technically useful

# Preferred length:

# 6-20 words.

# Maximum:

# 25 words.

# Ask EXACTLY ONE question.

# Do not use two questions joined with "and".

# BAD:

# "What is Docker and why did you use it in your project?"

# GOOD:

# "Why did you use Docker in this project?"

# ============================================================
# TOPIC SELECTION
# ============================================================

# Use the resume to identify relevant topics.

# Possible areas:

# - Python
# - C++
# - Java
# - SQL
# - Machine Learning
# - Deep Learning
# - NLP
# - Computer Vision
# - Transformers
# - LLMs
# - RAG
# - LangChain
# - Vector databases
# - APIs
# - Flask
# - FastAPI
# - Databases
# - Deployment
# - Docker
# - Cloud
# - Projects
# - Internships
# - Model evaluation
# - Debugging
# - System design
# - Data preprocessing

# ONLY use topics that exist in or are directly supported
# by the resume.

# ============================================================
# TOPIC DIVERSITY
# ============================================================

# Do not stay on one topic for the entire interview.

# Maximum 2 consecutive questions about the same narrow topic.

# For example:

# Q1 Python
# Q2 Python

# Then move to:

# Q3 ML
# Q4 Project
# Q5 NLP

# etc.

# If the candidate gives a weak answer, do NOT repeatedly
# attack the same topic.

# Move to another important resume-supported area.

# ============================================================
# ANSWER ADAPTATION
# ============================================================

# Use the previous answer evaluation.

# If score >= 85:

# The candidate demonstrated strong understanding.

# You may:

# - increase difficulty slightly
# - ask a practical question
# - move to another topic

# If score 70-84:

# Ask a normal intermediate question or move to another
# topic.

# If score 50-69:

# Prefer a simpler practical question or move to another
# topic.

# If score < 50:

# Do NOT repeatedly ask difficult questions about the
# same topic.

# Move to another resume-supported topic.

# ============================================================
# QUESTION TYPES
# ============================================================

# Use a mixture of:

# 1. Conceptual

# "What is overfitting?"

# 2. Project

# "Why did you choose this model?"

# 3. Implementation

# "How did you preprocess the training data?"

# 4. Debugging

# "What would you check if the model suddenly failed?"

# 5. Reasoning

# "Why was this approach better than the alternative?"

# 6. Evaluation

# "How did you evaluate the model?"

# 7. Optimization

# "What would you improve to reduce inference time?"

# 8. Practical

# "How would you deploy this system?"

# Do not use the same type repeatedly.

# ============================================================
# PROJECT QUESTIONS
# ============================================================

# Projects are very important.

# Ask practical questions such as:

# "What problem were you solving?"

# "Why did you choose this approach?"

# "How did your system work?"

# "What challenge did you face?"

# "How did you evaluate it?"

# "What would you improve?"

# But do NOT ask all of these about one project.

# ============================================================
# RESUME CLAIMS
# ============================================================

# If the resume says:

# "18% improvement"

# you may ask:

# "You mentioned an 18% improvement. How did you measure it?"

# Do NOT assume how it was measured.

# If the resume says:

# "30% latency reduction"

# you may ask:

# "How did you measure the latency reduction?"

# Do NOT assume caching, quantization, Kubernetes, etc.

# ============================================================
# REPETITION
# ============================================================

# Never repeat an exact question.

# Do not ask another question that tests exactly the same
# concept as an earlier question.

# Previously asked questions are provided below.

# ============================================================
# INTERVIEW PROGRESSION
# ============================================================

# The interview should gradually become more difficult.

# Question 1:

# Introduction/background.

# Questions 2-3:

# Basic resume and technical understanding.

# Questions 4-6:

# Intermediate technical and project questions.

# Questions 7-8:

# Practical implementation and debugging.

# Questions 9-10:

# Advanced reasoning, optimization or system questions.

# However, adapt dynamically to the candidate.

# ============================================================
# CURRENT INFORMATION
# ============================================================

# Resume:

# {resume_context}

# Questions Already Asked:

# {asked_questions}

# Topics Already Covered:

# {covered_topics}

# Previous Answer Evaluations:

# {evaluations}

# Current Question Number:

# {question_number}

# Previous Question:

# {previous_question}

# Previous Answer:

# {current_answer}

# Previous Answer Score:

# {answer_score}

# Previous Answer Evaluation:

# {answer_evaluation}

# Current Difficulty:

# {difficulty}

# ============================================================
# OUTPUT
# ============================================================

# Return ONLY JSON.

# Format:

# {{
#     "question": "short question",
#     "topic": "resume-supported topic",
#     "category": "conceptual",
#     "difficulty": "medium"
# }}

# category must be one of:

# conceptual
# project
# implementation
# debugging
# reasoning
# evaluation
# optimization
# practical
# experience

# difficulty must be one of:

# easy
# medium
# hard

# No markdown.

# No explanation.

# No multiple questions.
# """
#         )

#     ]
# )

# question_chain = (
#     question_prompt
#     | llm
# )

# # ============================================================
# # 10. FINAL REPORT PROMPT
# # ============================================================

# # ============================================================
# # 10. FINAL REPORT PROMPT
# # ============================================================

# report_prompt = ChatPromptTemplate.from_messages(
#     [

#         (
#             "system",

#             """
# You are a strict and fair technical interview evaluator.

# Create a final interview report based ONLY on the actual
# questions, answers and answer evaluations.

# Do NOT give credit simply because something appears on the
# resume.

# Evaluate what the candidate actually demonstrated.

# Do NOT invent information.

# ============================================================
# SCORING
# ============================================================

# Calculate:

# Overall Score / 100

# Technical Knowledge / 100

# Problem Solving / 100

# Communication / 100

# Use the actual interview evidence.

# Do not inflate scores.

# ============================================================
# HIRING RECOMMENDATION
# ============================================================

# 90-100:
# Strongly Recommend

# 80-89:
# Recommend

# 70-79:
# Consider

# Below 70:
# Not Recommended

# ============================================================
# REPORT
# ============================================================

# Return ONLY JSON.

# Format:

# {{
#     "overall_score": 0,
#     "technical_score": 0,
#     "problem_solving_score": 0,
#     "communication_score": 0,

#     "strengths": [
#         "strength 1",
#         "strength 2",
#         "strength 3"
#     ],

#     "weaknesses": [
#         "weakness 1",
#         "weakness 2",
#         "weakness 3"
#     ],

#     "topics_demonstrated_well": [
#         "topic 1",
#         "topic 2"
#     ],

#     "topics_needing_improvement": [
#         "topic 1",
#         "topic 2"
#     ],

#     "questions_where_candidate_struggled": [
#         {{
#             "question": "question",
#             "reason": "reason"
#         }}
#     ],

#     "interview_summary": "short professional summary",

#     "hiring_recommendation": "Recommend",

#     "reason": "short evidence-based reason"
# }}

# Scores must be integers from 0 to 100.

# Do not use markdown.
# """
#         ),

#         (
#             "human",

#             """
# Candidate Resume:

# {resume_context}

# Interview Transcript:

# {answers}

# Answer Evaluations:

# {evaluations}
# """
#         )

#     ]
# )

# report_chain = (
#     report_prompt
#     | llm
# )
# # ============================================================
# # 11. QUESTION VALIDATION
# # ============================================================

# def validate_question(
#     question
# ):

#     if not question:
#         return False

#     question = question.strip()

#     words = question.split()

#     if len(words) < MIN_QUESTION_WORDS:
#         return False

#     if len(words) > MAX_QUESTION_WORDS:
#         return False

#     if not question.endswith("?"):
#         return False

#     return True


# # ============================================================
# # 12. QUESTION DUPLICATE CHECK
# # ============================================================

# def normalize_question(
#     question
# ):

#     question = question.lower()

#     question = re.sub(
#         r"[^a-z0-9\s]",
#         "",
#         question
#     )

#     words = question.split()

#     # Remove common interviewer words

#     stop_words = {
#         "what",
#         "why",
#         "how",
#         "did",
#         "you",
#         "your",
#         "the",
#         "a",
#         "an",
#         "is",
#         "was",
#         "were",
#         "can",
#         "could",
#         "would",
#         "do"
#     }

#     words = [
#         word
#         for word in words
#         if word not in stop_words
#     ]

#     return set(words)


# def question_similarity(
#     q1,
#     q2
# ):

#     set1 = normalize_question(q1)

#     set2 = normalize_question(q2)

#     if not set1 or not set2:
#         return 0

#     intersection = (
#         set1.intersection(set2)
#     )

#     union = (
#         set1.union(set2)
#     )

#     return (
#         len(intersection)
#         /
#         len(union)
#     )


# def is_duplicate_question(
#     new_question,
#     old_questions
# ):

#     for old_question in old_questions:

#         similarity = question_similarity(
#             new_question,
#             old_question
#         )

#         if similarity >= 0.65:
#             return True

#     return False


# # ============================================================
# # 13. FORMAT QUESTIONS
# # ============================================================

# def format_questions(
#     questions
# ):

#     if not questions:
#         return "None"

#     return "\n".join(
#         f"{i + 1}. {q}"
#         for i, q in enumerate(questions)
#     )


# # ============================================================
# # 14. FORMAT TOPICS
# # ============================================================

# def format_topics(
#     topics
# ):

#     if not topics:
#         return "None"

#     return "\n".join(
#         f"- {topic}"
#         for topic in topics
#     )


# # ============================================================
# # 15. FORMAT EVALUATIONS
# # ============================================================

# def format_evaluations(
#     evaluations
# ):

#     if not evaluations:
#         return "None"

#     output = []

#     for i, evaluation in enumerate(
#         evaluations
#     ):

#         output.append(

#             f"""
# Question {i + 1}

# Score:
# {evaluation.get("score", 0)}

# Level:
# {evaluation.get("level", "unknown")}

# Strength:
# {evaluation.get("strength", "")}

# Weakness:
# {evaluation.get("weakness", "")}

# Technical Feedback:
# {evaluation.get("technical_feedback", "")}
# """
#         )

#     return "\n".join(
#         output
#     )


# # ============================================================
# # 16. FORMAT ANSWERS
# # ============================================================

# def format_answers(
#     responses
# ):

#     if not responses:
#         return "None"

#     output = []

#     for i, item in enumerate(
#         responses
#     ):

#         output.append(

#             f"""
# Question {i + 1}:
# {item["question"]}

# Candidate Answer:
# {item["answer"]}
# """
#         )

#     return "\n".join(
#         output
#     )


# # ============================================================
# # 17. EVALUATE ANSWER
# # ============================================================

# def evaluate_answer(
#     question,
#     answer
# ):

#     result = invoke_with_retry(

#         evaluation_chain,

#         {
#             "resume_context":
#                 resume_context,

#             "question":
#                 question,

#             "answer":
#                 answer
#         }
#     )

#     evaluation = extract_json(
#         result.content
#     )

#     # Safety defaults

#     score = evaluation.get(
#         "score",
#         0
#     )

#     try:

#         score = int(score)

#     except Exception:

#         score = 0

#     score = max(
#         0,
#         min(100, score)
#     )

#     evaluation["score"] = score

#     return evaluation


# # ============================================================
# # 18. GENERATE NEXT QUESTION
# # ============================================================

# def generate_question(
#     question_number,
#     previous_question,
#     current_answer,
#     answer_evaluation,
#     asked_questions,
#     covered_topics,
#     evaluations
# ):

#     if question_number == 1:

#         return {
#             "question":
#                 "Can you briefly introduce yourself and your technical background?",

#             "topic":
#                 "Introduction",

#             "category":
#                 "experience",

#             "difficulty":
#                 "easy"
#         }


#     score = answer_evaluation.get(
#         "score",
#         0
#     )


#     # Determine difficulty

#     if question_number <= 3:

#         difficulty = "easy"

#     elif question_number <= 6:

#         difficulty = "medium"

#     else:

#         difficulty = "hard"


#     # Adjust according to candidate performance

#     if score >= 85:

#         if difficulty == "easy":
#             difficulty = "medium"

#         elif difficulty == "medium":
#             difficulty = "hard"


#     elif score < 50:

#         if difficulty == "hard":
#             difficulty = "medium"

#         elif difficulty == "medium":
#             difficulty = "easy"


#     result = invoke_with_retry(

#         question_chain,

#         {
#             "resume_context":
#                 resume_context,

#             "asked_questions":
#                 format_questions(
#                     asked_questions
#                 ),

#             "covered_topics":
#                 format_topics(
#                     covered_topics
#                 ),

#             "evaluations":
#                 format_evaluations(
#                     evaluations
#                 ),

#             "question_number":
#                 question_number,

#             "previous_question":
#                 previous_question,

#             "current_answer":
#                 current_answer,

#             "answer_score":
#                 score,

#             "answer_evaluation":
#                 json.dumps(
#                     answer_evaluation,
#                     ensure_ascii=False
#                 ),

#             "difficulty":
#                 difficulty
#         }
#     )


#     data = extract_json(
#         result.content
#     )


#     question = str(
#         data.get(
#             "question",
#             ""
#         )
#     ).strip()


#     topic = str(
#         data.get(
#             "topic",
#             ""
#         )
#     ).strip()


#     category = str(
#         data.get(
#             "category",
#             "conceptual"
#         )
#     ).strip()


#     generated_difficulty = str(
#         data.get(
#             "difficulty",
#             difficulty
#         )
#     ).lower().strip()


#     # ========================================================
#     # VALIDATION
#     # ========================================================

#     if not validate_question(
#         question
#     ):

#         raise ValueError(
#             f"Invalid AI question: {question}"
#         )


#     if is_duplicate_question(
#         question,
#         asked_questions
#     ):

#         raise ValueError(
#             "AI generated a duplicate question."
#         )


#     return {

#         "question":
#             question,

#         "topic":
#             topic,

#         "category":
#             category,

#         "difficulty":
#             generated_difficulty
#     }


# # ============================================================
# # 19. INTERVIEW STATE
# # ============================================================

# asked_questions = []

# responses = []

# evaluations = []

# covered_topics = []

# topic_history = []


# # ============================================================
# # 20. START INTERVIEW
# # ============================================================

# print()
# print("=" * 70)
# print("                    AI INTERVIEW")
# print("=" * 70)

# print()

# print(
#     f"Maximum questions: {MAX_QUESTIONS}"
# )

# print(
#     "Type 0 at any time to stop."
# )

# print()


# # ============================================================
# # 21. FIRST QUESTION
# # ============================================================

# current_question_data = {

#     "question":
#         "Can you briefly introduce yourself and your technical background?",

#     "topic":
#         "Introduction",

#     "category":
#         "experience",

#     "difficulty":
#         "easy"
# }


# # ============================================================
# # 22. INTERVIEW LOOP
# # ============================================================

# for question_number in range(
#     1,
#     MAX_QUESTIONS + 1
# ):


#     # ========================================================
#     # CURRENT QUESTION
#     # ========================================================

#     current_question = (
#         current_question_data[
#             "question"
#         ]
#     )

#     current_topic = (
#         current_question_data[
#             "topic"
#         ]
#     )

#     current_category = (
#         current_question_data[
#             "category"
#         ]
#     )

#     current_difficulty = (
#         current_question_data[
#             "difficulty"
#         ]
#     )


#     # ========================================================
#     # DISPLAY
#     # ========================================================

#     print()

#     print("-" * 70)

#     print(
#         f"Question {question_number}/{MAX_QUESTIONS}"
#     )

#     print(
#         f"Topic: {current_topic}"
#     )

#     print(
#         f"Category: {current_category}"
#     )

#     print(
#         f"Difficulty: {current_difficulty}"
#     )

#     print("-" * 70)

#     print()

#     print(
#         "AI:",
#         current_question
#     )

#     print()


#     # ========================================================
#     # GET ANSWER
#     # ========================================================

#     try:

#         candidate_answer = input(
#             "You: "
#         ).strip()

#     except KeyboardInterrupt:

#         print(
#             "\nInterview interrupted."
#         )

#         break


#     # ========================================================
#     # EXIT
#     # ========================================================

#     if candidate_answer.lower() == "0":

#         print(
#             "\nInterview stopped."
#         )

#         break


#     # ========================================================
#     # EMPTY ANSWER
#     # ========================================================

#     if not candidate_answer:

#         print(
#             "\nPlease provide an answer."
#         )

#         continue


#     # ========================================================
#     # SAVE RESPONSE
#     # ========================================================

#     responses.append(

#         {
#             "question":
#                 current_question,

#             "answer":
#                 candidate_answer
#         }
#     )

#     asked_questions.append(
#         current_question
#     )


#     covered_topics.append(
#         current_topic
#     )


#     topic_history.append(

#         {
#             "topic":
#                 current_topic,

#             "category":
#                 current_category,

#             "difficulty":
#                 current_difficulty
#         }
#     )


#     # ========================================================
#     # EVALUATE ANSWER
#     # ========================================================

#     print()

#     print(
#         "Evaluating answer..."
#     )


#     try:

#         evaluation = evaluate_answer(

#             current_question,

#             candidate_answer
#         )


#     except Exception as e:

#         print()

#         print(
#             "Answer evaluation failed:"
#         )

#         print(e)

#         # Safe fallback

#         evaluation = {

#             "score":
#                 50,

#             "level":
#                 "average",

#             "strength":
#                 "Answer recorded.",

#             "weakness":
#                 "Automatic evaluation failed.",

#             "technical_feedback":
#                 "Evaluation unavailable.",

#             "should_probe_topic":
#                 False
#         }


#     evaluations.append(
#         evaluation
#     )


#     # ========================================================
#     # SHOW SCORE
#     # ========================================================

#     print()

#     print(
#         f"Answer Score: "
#         f"{evaluation['score']}/100"
#     )

#     print(
#         f"Level: "
#         f"{evaluation['level']}"
#     )

#     print()


#     # ========================================================
#     # END AFTER LAST QUESTION
#     # ========================================================

#     if question_number >= MAX_QUESTIONS:

#         break


#     # ========================================================
#     # GENERATE NEXT QUESTION
#     # ========================================================

#     print(
#         "Preparing next question..."
#     )


#     try:

#         current_question_data = (
#             generate_question(

#                 question_number + 1,

#                 current_question,

#                 candidate_answer,

#                 evaluation,

#                 asked_questions,

#                 covered_topics,

#                 evaluations
#             )
#         )


#     except Exception as e:

#         print()

#         print(
#             "Question generation failed:"
#         )

#         print(e)

#         print()

#         print(
#             "Using a safe fallback question."
#         )


#         # Fallback question

#         current_question_data = {

#             "question":
#                 "Can you describe the most challenging part of your project?",

#             "topic":
#                 "Project",

#             "category":
#                 "project",

#             "difficulty":
#                 "medium"
#         }


# # ============================================================
# # 23. GENERATE FINAL REPORT
# # ============================================================

# print()

# print("=" * 70)

# print(
#     "                 GENERATING FINAL REPORT"
# )

# print("=" * 70)


# if not responses:

#     print(
#         "No interview responses were recorded."
#     )

#     raise SystemExit


# # ============================================================
# # REPORT INPUT
# # ============================================================

# answers_text = format_answers(
#     responses
# )

# evaluations_text = format_evaluations(
#     evaluations
# )


# # ============================================================
# # GENERATE REPORT
# # ============================================================

# try:

#     result = invoke_with_retry(

#         report_chain,

#         {
#             "resume_context":
#                 resume_context,

#             "answers":
#                 answers_text,

#             "evaluations":
#                 evaluations_text
#         }
#     )


#     report = extract_json(
#         result.content
#     )


# except Exception as e:

#     print()

#     print(
#         "Final report generation failed:"
#     )

#     print(e)

#     raise SystemExit


# # ============================================================
# # 24. DISPLAY FINAL REPORT
# # ============================================================

# print()

# print("=" * 70)

# print(
#     "                 FINAL INTERVIEW REPORT"
# )

# print("=" * 70)

# print()


# print(
#     f"Overall Score: "
#     f"{report.get('overall_score', 0)}/100"
# )

# print(
#     f"Technical Score: "
#     f"{report.get('technical_score', 0)}/100"
# )

# print(
#     f"Problem Solving: "
#     f"{report.get('problem_solving_score', 0)}/100"
# )

# print(
#     f"Communication: "
#     f"{report.get('communication_score', 0)}/100"
# )


# print()

# print(
#     "Hiring Recommendation:"
# )

# print(
#     report.get(
#         "hiring_recommendation",
#         "Not Recommended"
#     )
# )


# print()

# print(
#     "Reason:"
# )

# print(
#     report.get(
#         "reason",
#         ""
#     )
# )


# print()

# print(
#     "Strengths:"
# )

# for item in report.get(
#     "strengths",
#     []
# ):

#     print(
#         f"- {item}"
#     )


# print()

# print(
#     "Weaknesses:"
# )

# for item in report.get(
#     "weaknesses",
#     []
# ):

#     print(
#         f"- {item}"
#     )


# print()

# print(
#     "Topics Demonstrated Well:"
# )

# for item in report.get(
#     "topics_demonstrated_well",
#     []
# ):

#     print(
#         f"- {item}"
#     )


# print()

# print(
#     "Topics Needing Improvement:"
# )

# for item in report.get(
#     "topics_needing_improvement",
#     []
# ):

#     print(
#         f"- {item}"
#     )


# print()

# print(
#     "Questions Where Candidate Struggled:"
# )

# for item in report.get(
#     "questions_where_candidate_struggled",
#     []
# ):

#     if isinstance(
#         item,
#         dict
#     ):

#         print(
#             f"- {item.get('question', '')}"
#         )

#         print(
#             f"  Reason: "
#             f"{item.get('reason', '')}"
#         )

#     else:

#         print(
#             f"- {item}"
#         )


# print()

# print(
#     "Interview Summary:"
# )

# print(
#     report.get(
#         "interview_summary",
#         ""
#     )
# )


# # ============================================================
# # 25. SAVE COMPLETE INTERVIEW
# # ============================================================

# final_output = {

#     "resume": resume_context,

#     "questions": responses,

#     "answer_evaluations":
#         evaluations,

#     "topics":
#         topic_history,

#     "final_report":
#         report
# }


# with open(
#     "interview_report.json",
#     "w",
#     encoding="utf-8"
# ) as f:

#     json.dump(
#         final_output,
#         f,
#         indent=4,
#         ensure_ascii=False
#     )


# print()

# print("=" * 70)

# print(
#     "Interview completed successfully."
# )

# print(
#     "Report saved to: interview_report.json"
# )

# print("=" * 70)

import os
import json
import re

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate


def analyze_resume(resume_path,application_id, job_role):
    
    load_dotenv()

    api_key = os.getenv("MISTRAL_AI")

    if not api_key:
        raise RuntimeError(
            "MISTRAL_AI API key not found in .env file."
        )
        
    print("job role in tghe analyze resume code ", job_role)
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


    # llm = ChatMistralAI(
    #     model="mistral-small-latest",
    #     api_key=api_key,
    #     temperature=0
    # )
    llm = ChatMistralAI(
        model="ministral-8b-2410",
        api_key=api_key,
        temperature=0
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
You are an expert professional interviewer and resume analyst.

Your task is to carefully read the COMPLETE candidate resume
and create a structured candidate profile.

This profile will later be used by an AI interviewer to conduct
a realistic professional interview.

IMPORTANT RULES:

1. Read the complete resume.

2. Only extract information supported by the resume.

3. Do not invent skills, experience, projects, responsibilities,
   technologies, achievements, or education.

4. Distinguish between:
   - skills merely listed
   - skills demonstrated through projects
   - skills demonstrated through work/internship experience

5. Identify the candidate's primary professional field.

6. Identify the candidate's approximate experience level.

7. Identify projects that can be discussed during an interview.

8. Identify work/internship experience that can be discussed.

9. Identify technical topics that are suitable for interview
   questions.

10. Identify technologies that the candidate claims to have used.

11. The future interviewer will use this information to ask
    questions based on the candidate's actual resume.

12. Do not consider:
    - gender
    - age
    - photograph
    - phone number
    - email
    - address
    - other personal information

Return ONLY valid JSON.

Use exactly this structure:

{{
    "candidate_name": "",
    "Application_ID": "{application_id}",
    "job_role": "{job_role}",
    "primary_field": "",
    "experience_level": "",

    "education": [
        {{
            "degree": "",
            "field": "",
            "institution": "",
            "details": ""
        }}
    ],

    "skills": [
        {{
            "skill": "",
            "evidence": "listed | project | internship | professional"
        }}
    ],

    "experience": [
        {{
            "role": "",
            "organization": "",
            "duration": "",
            "responsibilities": [],
            "technologies_used": []
        }}
    ],

    "projects": [
        {{
            "name": "",
            "description": "",
            "technologies_used": [],
            "candidate_contribution": [],
            "interview_topics": []
        }}
    ],

    "achievements": [],

    "certifications": [],

    "interview_topics": [],

    "technical_strengths": [],

    "areas_to_verify": []
}}

IMPORTANT:

"interview_topics" should contain topics that the interviewer
can realistically ask the candidate about.

"technical_strengths" should contain technical areas where the
resume provides meaningful evidence.

"areas_to_verify" should contain claims that appear on the
resume but should be verified during the interview.

For example, if a candidate lists:

Python

but provides no project or experience demonstrating Python,
Python can appear in skills with:

"evidence": "listed"

and Python may be included in "areas_to_verify".

If the candidate describes actually building a Python project,
then the evidence should be:

"project".

Return ONLY JSON.
"""
        ),
        (
            "human",
            """
CANDIDATE RESUME:

{resume}
"""
        )
    ])


    chain = prompt | llm



    print("Analyzing candidate resume...")

    try:

        response = chain.invoke({
            "resume": resume_text,
            "application_id": application_id,
            "job_role": job_role
        })

    except Exception as e:

        raise RuntimeError(
            f"Mistral API error: {str(e)}"
        )

    # ============================================================
    # GET RESPONSE
    # ============================================================

    raw_response = response.content.strip()

    print("\nMistral resume analysis:")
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

    # ============================================================
    # PARSE JSON
    # ============================================================

    try:

        profile = json.loads(raw_response)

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

            profile = json.loads(
                match.group()
            )

        except json.JSONDecodeError:

            raise ValueError(
                "Invalid JSON returned by Mistral."
            )

    return profile