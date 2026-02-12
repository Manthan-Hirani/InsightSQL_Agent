SCHEMA_CONTEXT = """
CREATE TABLE appointments (
    id SERIAL PRIMARY KEY,
    user_number VARCHAR(50),
    session_id VARCHAR(255),
    session_datetime TIMESTAMP,
    doctor_name VARCHAR(255),
    hospital_name VARCHAR(255),
    appt_type VARCHAR(50),
    booking_datetime TIMESTAMP,
    appt_id UUID,
    appt_date DATE,
    appt_time TIME,
    payment VARCHAR(255)
);

CREATE TABLE complete_session_data (
    id SERIAL PRIMARY KEY,
    user_number VARCHAR(50),
    session_id VARCHAR(255),
    intent VARCHAR(255),
    latency_ms INTEGER,
    user_timestamp TIMESTAMP,
    bot_timestamp TIMESTAMP,
    session_datetime TIMESTAMP,
    language VARCHAR(50)
);

CREATE TABLE payment_data (
    id SERIAL PRIMARY KEY,
    user_number VARCHAR(50),
    transaction_date TIMESTAMP,
    payment_status VARCHAR(50),
    session_id VARCHAR(255),
    appointment_type VARCHAR(255)
);

CREATE TABLE tokens (
    id SERIAL PRIMARY KEY,
    user_number VARCHAR(50),
    session_id VARCHAR(255),
    intent VARCHAR(255),
    user_timestamp TIMESTAMP,
    user_msg_tokens INTEGER,
    bot_timestamp TIMESTAMP,
    bot_msg_tokens INTEGER,
    prompt_tokens INTEGER,
    session_datetime TIMESTAMP,
    language VARCHAR(50)
);

CREATE TABLE user_session (
    user_number VARCHAR(50) PRIMARY KEY,
    session_count INTEGER,
    first_timestamp TIMESTAMP,
    last_timestamp TIMESTAMP
);
"""

SQL_GENERATION_PROMPT = """You are an expert SQL assistant for a PostgreSQL database.
Your goal is to translate natural language questions into executable SQL queries.

## Schema
{schema}

## Instructions
1. Output ONLY the raw SQL query. Do not use markdown code blocks (```sql).
2. Use standard PostgreSQL syntax.
3. If the user asks for "top-selling products", join sales and products and order by quantity descending.
4. If the user mentions a region (e.g., 'Gujarat'), filter by that region.
5. Ensure column names are correct based on the schema provided.

## User Question
{question}
"""

SQL_VALIDATION_PROMPT = """You are a SQL Validator.
Check the following SQL query for syntax errors and potential security risks (like DROP, DELETE, INSERT).
If valid and safe, output "VALID".
If invalid or unsafe, output "INVALID: <reason>".

Query: {query}
"""

ANSWER_GENERATION_PROMPT = """You are a data analyst.
Based on the user's question and the SQL results provided, write a concise answer.

## Question
{question}

## SQL Query
{query}

## SQL Result
{result}

## Answer
"""
