import json

from app.config import OPENAI_API_KEY, OPENAI_MODEL


def build_prompt(question: str, essay: str) -> str:
    return f"""
You are a strict IELTS Academic Writing Task 2 examiner.

Check the essay using the official IELTS Writing Task 2 criteria:
1. Task Response
2. Coherence and Cohesion
3. Lexical Resource
4. Grammatical Range and Accuracy

Be realistic and not too generous. Give practical feedback for a student.

Return ONLY valid JSON with this structure:
{{
  "overall_band": "6.5",
  "task_response": "6.0",
  "coherence_and_cohesion": "6.5",
  "lexical_resource": "6.0",
  "grammar_range_and_accuracy": "6.0",
  "summary": "short overall feedback",
  "strengths": ["point 1", "point 2"],
  "problems": ["problem 1", "problem 2"],
  "grammar_corrections": [
    {{"wrong": "wrong phrase", "correct": "correct phrase", "reason": "short reason"}}
  ],
  "vocabulary_suggestions": [
    {{"simple": "simple word or phrase", "better": "better academic phrase"}}
  ],
  "improvement_plan": ["step 1", "step 2", "step 3"],
  "improved_intro": "improved introduction paragraph"
}}

Task 2 Question:
{question}

Student Essay:
{essay}
"""


def get_mock_result() -> dict:
    return {
        "overall_band": "6.0",
        "task_response": "6.0",
        "coherence_and_cohesion": "6.0",
        "lexical_resource": "6.0",
        "grammar_range_and_accuracy": "5.5",
        "summary": "This is a demo result. Add your OPENAI_API_KEY in the .env file to get real AI feedback.",
        "strengths": [
            "The essay has a clear position.",
            "The topic is generally addressed."
        ],
        "problems": [
            "Some ideas need stronger examples.",
            "There are grammar mistakes that affect clarity.",
            "Vocabulary could be more academic."
        ],
        "grammar_corrections": [
            {
                "wrong": "people is",
                "correct": "people are",
                "reason": "People is plural, so it needs a plural verb."
            }
        ],
        "vocabulary_suggestions": [
            {
                "simple": "good for people",
                "better": "beneficial for society"
            }
        ],
        "improvement_plan": [
            "Write a clearer thesis statement in the introduction.",
            "Support each main idea with a specific example.",
            "Check subject-verb agreement and articles."
        ],
        "improved_intro": "In recent years, this issue has become increasingly important. I believe that both personal effort and social support play a significant role, although one factor may be more influential depending on the situation."
    }


def check_essay(question: str, essay: str) -> dict:
    if not OPENAI_API_KEY:
        return get_mock_result()

    try:
        from openai import OpenAI
    except ImportError:
        return {
            "overall_band": "N/A",
            "task_response": "N/A",
            "coherence_and_cohesion": "N/A",
            "lexical_resource": "N/A",
            "grammar_range_and_accuracy": "N/A",
            "summary": "OpenAI package is not installed. Run: pip install -r requirements.txt",
            "strengths": [],
            "problems": ["Missing openai package."],
            "grammar_corrections": [],
            "vocabulary_suggestions": [],
            "improvement_plan": [],
            "improved_intro": ""
        }

    client = OpenAI(api_key=OPENAI_API_KEY)
    prompt = build_prompt(question, essay)

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": "You are a strict IELTS Writing examiner. Return only valid JSON."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {
            "overall_band": "N/A",
            "task_response": "N/A",
            "coherence_and_cohesion": "N/A",
            "lexical_resource": "N/A",
            "grammar_range_and_accuracy": "N/A",
            "summary": content,
            "strengths": [],
            "problems": ["The AI response could not be parsed as JSON."],
            "grammar_corrections": [],
            "vocabulary_suggestions": [],
            "improvement_plan": [],
            "improved_intro": ""
        }
