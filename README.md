# InsightSQL Agent

**Role:** GenAI & MLOps Engineer | **Focus:** End-to-End GenAI, CI/CD, Cloud

## 1. Executive Summary
InsightSQL is a production-ready Generative AI agent designed to bridge the gap between non-technical business users and complex SQL databases (like Postgres). Unlike simple tutorials, this project implements a full **LLMOps lifecycle**, including automated evaluation, containerization, and continuous deployment (CI/CD).

### Key Features:
*   **Natural Language Querying:** "Show me top-selling products in Gujarat last month."
*   **Safety First:** Read-only database permissions and SQL injection guardrails.
*   **Evaluation Pipeline:** Automated testing of generated SQL accuracy using DeepEval.
*   **Industry Standard Deployment:** Dockerized application deployed via CI/CD pipelines.

## 2. System Architecture
*   **User:** Streamlit UI
*   **Agent:** LangGraph Agent
*   **LLM:** Google Gemini 1.5 Flash
*   **Validator:** Syntax Checker
*   **Database:** PostgreSQL / Odoo
*   **Deployment:** Google Cloud Run

## 3. Technology Stack
*   **LLM:** Google Gemini 1.5 Flash
*   **Framework:** LangChain / LangGraph
*   **Database:** PostgreSQL
*   **Evaluation:** DeepEval
*   **Container:** Docker
*   **CI/CD:** GitHub Actions
*   **Host:** Google Cloud Run

## 4. Setup
1.  Clone the repository.
2.  Install dependencies: `pip install -r requirements.txt`
3.  Set up environment variables in `.env`.
4.  Run the application: `python main.py`
