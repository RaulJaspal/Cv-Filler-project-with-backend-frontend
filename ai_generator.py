import openai
openai.api_key = "YOUR_OPENAI_API_KEY"

def generate_answer(question, cv_text):
    prompt = f"""
You are an assistant that fills job applications.
The applicant's CV content is below:

{cv_text}

Question: {question}

Generate a concise, professional answer based on the CV content.
"""
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )
    return response.choices[0].message.content.strip()
