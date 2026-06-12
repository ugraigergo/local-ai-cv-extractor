import ollama
import json

def extract_data_from_text(cv_text: str) -> dict:
    prompt = f"""
    Task: Extract personal and professional information from the following CV text.
    You MUST respond ONLY with a raw JSON object matching the requested schema.
    
    Strict JSON Template:
    {{
        "name": "Full name",
        "email": "Email address",
        "phone_number": "Phone number if exists, otherwise null",
        "professional_experience": [
            {{
                "company": "Company name",
                "role": "Position",
                "years": "Duration",
                "technologies": ["Tech", "list"]
            }}
        ],
        "academic_projects": [
            {{
                "title": "Project title",
                "description": "Short summary",
                "technologies": ["Tech", "list"]
            }}
        ]
    }}

    CV Text:
    {cv_text}
    """

    response = ollama.chat(
        model='gemma2:2b',
        messages=[{'role': 'user', 'content': prompt}],
        format='json'
    )

    return json.loads(response['message']['content'])