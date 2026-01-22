import os
import json
from flask import Flask, render_template, request
from dotenv import load_dotenv
from github_client import parse_repo_url, get_issue_details
from llm_service import analyze_issue

# Load environment variables (for GROQ_API_KEY now)
load_dotenv()

app = Flask(__name__)

# Custom filter for pretty printing JSON in templates 
@app.template_filter('pretty_json')
def pretty_json(value):
    return json.dumps(value, indent=2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    # 1. INPUT VALIDATION
    repo_url = request.form.get('repo_url', '').strip()
    issue_number = request.form.get('issue_number', '').strip()

    if not repo_url:
        return render_template('index.html', error="Please provide a Repository URL.")
    
    if not issue_number:
        return render_template('index.html', error="Please provide an Issue Number.")

    if not issue_number.isdigit():
        return render_template('index.html', error="Issue Number must be a valid integer.")

    try:
        # 2. GITHUB API ERROR HANDLING
        parsed_url = parse_repo_url(repo_url)
        if not parsed_url:
            return render_template(
                'index.html',
                error="Invalid GitHub URL. Expected format: https://github.com/owner/repo"
            )

        try:
            issue_data = get_issue_details(
                parsed_url['owner'],
                parsed_url['repo'],
                int(issue_number)
            )
        except Exception as e:
            error_msg = str(e)
            if "404" in error_msg:
                return render_template(
                    'index.html',
                    error=f"Issue #{issue_number} not found in {parsed_url['owner']}/{parsed_url['repo']}."
                )
            elif "403" in error_msg:
                return render_template(
                    'index.html',
                    error="GitHub API rate limit exceeded. Please try again later."
                )
            else:
                raise e

        if not issue_data.get('title') and not issue_data.get('body'):
            return render_template(
                'index.html',
                error="The specified issue seems to be empty or inaccessible."
            )

        # 3. AI SERVICE ERROR HANDLING (GROQ)
        # CHANGED HERE
        if not os.environ.get("GROQ_API_KEY"):
            return render_template(
                'index.html',
                error="System Configuration Error: GROQ_API_KEY is missing."
            )

        # Analyze with Groq AI
        try:
            analysis_result = analyze_issue(issue_data)
        except Exception as e:
            error_msg = str(e)
            if "429" in error_msg:
                return render_template(
                    'index.html',
                    error="Groq API quota exceeded or service busy. Please try again later."
                )
            raise e

        return render_template('result.html', result=analysis_result)

    except Exception as e:
        print(f"Error processing request: {e}")
        return render_template(
            'index.html',
            error=f"An unexpected error occurred: {str(e)}"
        )

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
