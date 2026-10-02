import json
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_resume(resume_text, user_goal):

    prompt = f"""
You are a strict ATS resume analyzer, senior software engineer, and hiring manager.

IMPORTANT RULES:

1. Respond ONLY with valid JSON.
2. Do NOT write introductions.
3. Do NOT explain your reasoning.
4. Do NOT use Markdown.
5. Do NOT use code blocks.
6. Do NOT add notes before or after the JSON.
7. Keep every list concise.
8. Maximum 5 items per list.
9. Maximum 15 words per item.
10. If information is missing, return an empty list.
11. Never invent skills not present in the resume.
12. Extract only technical skills, tools, technologies, programming languages, software, or role-specific skills that are explicitly present in the resume AND relevant to the user's goal.
13. Do NOT include soft skills such as teamwork, communication, leadership, adaptability, punctuality, time management, problem-solving, creativity, or similar general personality traits.
14. Do NOT treat soft skills as relevant professional skills, even when they are useful for the user's goal.
15. If the resume contains only soft skills and no relevant technical or role-specific skills, return an empty "skills" list.
16. Remove unrelated technologies and unrelated skills.
17. Identify real skill gaps based on the user's goal.
18. Generate the roadmap only from the missing skills.
19. Make the output different based on the user's goal.
20. Follow the JSON format EXACTLY.
21. Your response MUST start with '{{' and end with '}}'.

Example:
If the user's goal is "Data Analyst" and the resume contains only "teamwork, punctuality, adaptability, problem-solving", then "skills" MUST be [].

User Goal:
{user_goal}

Return ONLY this JSON:

{{
"skills": [],
"missing_skills": [],
"roadmap": []
}}

Resume:
{resume_text}
"""

    try:

        response = model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                temperature=0.1,
                max_output_tokens=3000,
                response_mime_type="application/json"
            )
        )

        content = response.text.strip()

        print(content)

        start = content.find("{")
        end = content.rfind("}") + 1

        if start == -1 or end == 0:
            raise ValueError("Invalid response from Gemini")

        content = content[start:end]

        result = json.loads(content)

        return result

    except Exception as e:

        return {
            "skills": [],
            "missing_skills": [],
            "roadmap": [],
            "error": str(e)
        }