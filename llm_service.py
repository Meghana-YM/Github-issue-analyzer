# Handles prompt engineering and OpenAI API integration
import os
import json
from typing import Dict, Any
from groq import Groq


def analyze_issue(issue_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Sends issue data to Groq to generate a structured analysis.
    """
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY environment variable not found.")

    client = Groq(api_key=api_key)

    system_prompt = """You are an expert software engineering assistant. 
Analyze the GitHub issue provided and return ONLY a valid JSON object with the following structure:
{
  "summary": "A one-sentence summary of the user's problem or request.",
  "type": "bug | feature_request | documentation | question | other",
  "priority_score": "A score from 1 (low) to 5 (critical), with a short justification.",
  "suggested_labels": ["2-3 relevant GitHub labels"],
  "potential_impact": "Brief description of impact if the issue is a bug."
}

Do NOT output markdown code blocks (like ```json).  
Just the raw JSON string.  
Do NOT include any explanations or extra text.  
Ensure valid JSON syntax.
"""

    user_content = f"""
Title: {issue_data.get('title')}
Author: {issue_data.get('user')}
State: {issue_data.get('state')}

Body:
{(issue_data.get('body') or "")[:8000]}

Comments Snippets:
{str(issue_data.get('comments', ""))[:4000]}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            temperature=0.2,
            max_tokens=500
        )

        content = response.choices[0].message.content.strip()

        # Strip markdown if model misbehaves
        if content.startswith("```"):
            content = content.split("```")[1]
        if content.endswith("```"):
            content = content[:-3]

        return json.loads(content.strip())

    except json.JSONDecodeError:
        raise Exception("AI failed to generate valid JSON. Raw Output:\n" + content)

    except Exception as e:
        raise Exception(f"Groq API Error: {str(e)}")
