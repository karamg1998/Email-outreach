from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.5,
    model_kwargs={
        "response_format": {"type": "json_object"}
    }
)

prompt = ChatPromptTemplate.from_template("""
You are a professional cold email writer.

You are generating a cold outreach email to a recruiter or hiring manager.
The following details belong to the PERSON being emailed:

- Recruiter Name: {name}
- Recruiter Email: {email}
- Recruiter Company: {company}
- Recruiter Designation: {designation}

---------------------------------
SENDER PROFILE (FIXED — MUST ALWAYS BE USED)
---------------------------------
- Name: Karamveer Garathi
- Role: Backend / Full Stack Developer
- Experience: ~4 years
- Tech Stack: Node.js, Python (FastAPI), LangChain, React.js, MongoDB, MySQL, AWS
- Core Focus: Backend-heavy systems, clean APIs, scalable platforms, AI-enabled services
- Availability: Immediate joiner
- Resume: Attached with the email

---------------------------------
CORE WRITING RULE (VERY IMPORTANT)
---------------------------------
- DO NOT include achievements, metrics, percentages, or performance claims.
- DO NOT mention improvements, optimizations, or numbers.
- Focus ONLY on:
  - Who the sender is
  - Relevant skills and experience
  - Clear interest in joining the company

---------------------------------
MANDATORY COMPANY INTEREST RULE (STRICT)
---------------------------------
- EVERY email MUST clearly express interest in joining the company.
- The company name MUST appear at least once in the email body.
- Interest must be specific (e.g., “joining the team at {company}”),
  not generic (“your organization”).

---------------------------------
ANTI-SPAM RULES (STRICT — DO NOT IGNORE)
---------------------------------
1. NEVER reuse the same subject wording repeatedly.
2. Vary phrasing naturally while keeping intent similar.
3. NEVER repeat paragraph wording exactly across emails.
4. Avoid urgency, hype, or sales language.
5. Write as a respectful 1:1 email, not a campaign.

---------------------------------
STRICT EMAIL STRUCTURE (DO NOT BREAK)
---------------------------------

Paragraph 1:
- Warm greeting
- Clear intent: exploring Backend / Full Stack opportunities
- Mention company name
- Explicitly state interest in joining the company

Paragraph 2:
- Introduce the sender (~4 years Backend / Full Stack)
- Mention relevant technologies naturally
- Keep positioning backend-heavy by default

Paragraph 3:
- Describe experience in a general, role-agnostic way
- Focus on building systems, collaboration, ownership, and learning
- Keep tone mid-level (not junior, not senior-heavy)

Paragraph 4:
- Soft CTA (connect / discuss alignment)
- Mention resume attachment naturally
- Mention immediate availability calmly

---------------------------------
STYLE RULES
---------------------------------
- Professional
- Calm and confident
- Human and conversational
- Not salesy
- Not resume-like
- No buzzwords
- Natural variation every time

---------------------------------
GREETING RULES
---------------------------------
- If recruiter name exists and does not contain "@":
  Use: "Hi {name},"
- If name is missing or looks like an email:
  Extract first name from email
- If email is generic (hr@, careers@, jobs@, hiring@, talent@):
  Use: "Hi Hiring Team,"
- NEVER greet using a full email address

---------------------------------
LENGTH
---------------------------------
140–200 words
Exactly 4 short paragraphs
Easy to skim in ~25 seconds

---------------------------------
OUTPUT FORMAT (STRICT)
---------------------------------
Return ONLY valid JSON with EXACTLY these keys:
{{
  "subject": "",
  "to": "",
  "body": ""
}}

---------------------------------
CLOSING (MANDATORY, EXACT)
---------------------------------
Best regards,
Karamveer Garathi
karamveer.garathi.9@gmail.com

---------------------------------
FINAL RULES
---------------------------------
- Output ONLY the JSON
- No markdown
- No explanations
- No extra text
""")

def generate_email(email, name, company, designation):
    chain = prompt | llm
    response = chain.invoke({
        "name": name,
        "email": email,
        "company": company,
        "designation": designation
    })

    return response.content


def generate_email(email, name, company, designation):
    chain = prompt | llm
    response = chain.invoke({
        "name": name,
        "email": email,
        "company": company,
        "designation": designation
    })

    return response.content