# AI Code Reviewer 🕵️‍♂️💻

A lightweight, AI-powered code analysis tool that leverages OpenAI's structured outputs and Pydantic to diagnose code issues, evaluate severity, and suggest fixes in a predictable JSON format.

## Features
* **Structured Diagnostics:** Uses Pydantic models to guarantee consistent, type-safe JSON responses from the LLM.
* **Automated Fixes:** Provides corrected code snippets alongside the precise diagnosis.
* **Severity Scoring:** Ranks the severity of the detected issues on a scale of 1-10.

## Tech Stack
* Python
* OpenAI API
* Pydantic
* `python-dotenv` (for secure API key management)

## Setup & Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/ylzn567/your-repo-name.git](https://github.com/ylzn567/your-repo-name.git)
   cd your-repo-name
