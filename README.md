# AI-Powered GitHub Issue Analyzer

An AI-powered web application that analyzes GitHub issues and generates a structured JSON summary including issue type, priority score, suggested labels, and potential impact.
This project helps developers and maintainers quickly understand and triage GitHub issues using Groq AI.

# Features

1.AI-driven GitHub issue analysis using Groq AI

2.Fetches real-time issue data from public GitHub repositories

3.Strict JSON output suitable for automation and reporting

4.Robust input validation and error handling

5.Clean and minimal UI for fast usability

6.Secure API key handling via environment variables or .env file

7.Uses Groq’s free & fast inference models

# System Design Overview

-app.py
  Acts as the main Flask server and orchestrates the workflow.

-github_client.py
  Fetches issue title, body, and comments using the GitHub REST API.

-llm_service.py
  Handles prompt engineering and communication with the Groq API.

This separation of concerns ensures a clean, logical, and maintainable system design.

# Edge Cases Handled

The application gracefully handles:

1.Empty repository URL

2.Invalid GitHub repository URL

3.Private GitHub repositories

4.Non-existent issue numbers

5.Issues with no comments

6.Issues with empty descriptions

7.Very long issue bodies or large comment threads

AI API errors (rate limits, connection resets, invalid model)

# Tech Stack

Backend: Flask (Python)

AI Model: Groq LLaMA 3.1 (llama-3.1-8b-instant)

External API: GitHub REST API

Frontend: HTML + CSS (Jinja templates)

Dependency Management: requirements.txt

# Setup & Run (Under 5 Minutes)
1.Prerequisites

Python 3.9 or higher

Internet connection

Groq API Key

2.Installation

Clone the repository and navigate into the project directory:

git clone <repository_url>
cd githubproj


# (Optional but recommended) Create and activate a virtual environment:

python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate


# Install dependencies:

pip install -r requirements.txt
(if error occurs regarding module not found(groq) then 
pip install groq
 to install the module (type it in terminal))

3.Groq API Key Configuration (Mandatory)

Create your Groq API key from:
https://console.groq.com

# Recommended method: use a .env file.

Create a file named .env in the project root:

GROQ_API_KEY=gsk_your_real_groq_key_here


# Our application already loads it using:

from dotenv import load_dotenv
load_dotenv()


So no extra terminal commands are required.

Alternative (PowerShell):

setx GROQ_API_KEY "gsk_your_real_groq_key_here"


Restart your terminal after setting.

4.Run the Application

Start the Flask server:

python app.py


# Open your browser and navigate to:

http://127.0.0.1:5000

# Usage

Enter a public GitHub repository URL

Enter a valid issue number

Click Analyze Issue

View the AI-generated structured JSON analysis

# Sample Output
{
  "summary": "User reports a crash related to hook execution order.",
  "type": "bug",
  "priority_score": "4 – High impact on developer experience",
  "suggested_labels": ["bug", "hooks", "react"],
  "potential_impact": "May cause unexpected crashes during development."
}

# Security Notes

No API keys are stored in the repository

.env file is added to .gitignore

All secrets are handled using environment variables

Safe for public GitHub submission

# Design Decision

Groq’s direct API is used instead of OpenAI to provide:

Free-tier friendly usage

Ultra-fast inference

Simple Python integration

No billing dependency

This keeps the system minimal, cost-effective, and production-ready for academic and student projects.
