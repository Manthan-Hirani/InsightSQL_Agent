import os
from typing import TypedDict, Annotated, List, Union
from langgraph.graph import StateGraph, END
from google import genai
from google.genai import types
from dotenv import load_dotenv
import pandas as pd

from src.database import execute_query
from src.prompts import (
    SQL_GENERATION_PROMPT,
    SQL_VALIDATION_PROMPT,
    ANSWER_GENERATION_PROMPT,
    SCHEMA_CONTEXT
)

load_dotenv()

# define agent state
class AgentState(TypedDict):
    question: str
    sql_query: str
    sql_result: Union[str, pd.DataFrame, None] # Can be error string or DataFrame
    answer: str
    error: str

# helper to call Gemini
def call_gemini(prompt: str, model_id: str = "gemini-2.5-flash"):
    try:
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            return "Error: GOOGLE_API_KEY not found in environment variables."
        
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=model_id,
            contents=prompt
        )
        return response.text.strip()
    except Exception as e:
        return f"Error calling Gemini: {e}"

# distinct nodes
def generate_sql_node(state: AgentState):
    question = state["question"]
    prompt = SQL_GENERATION_PROMPT.format(schema=SCHEMA_CONTEXT, question=question)
    
    response = call_gemini(prompt)
    
    # clean up code blocks if present (despite instructions)
    sql = response.replace("```sql", "").replace("```", "").strip()
    
    return {"sql_query": sql}

def validate_sql_node(state: AgentState):
    query = state["sql_query"]
    prompt = SQL_VALIDATION_PROMPT.format(query=query)
    
    # use a simpler model or parsing logic if desired, but reusing Flash is fine
    validation = call_gemini(prompt)
    
    if "INVALID" in validation:
        return {"error": validation}
    else:
        return {"error": None} # continue

def execute_sql_node(state: AgentState):
    if state.get("error"):
        return {"sql_result": "Skipped execution due to validation error."}
    
    query = state["sql_query"]
    print(f"Executing SQL: {query}")
    result = execute_query(query)
    
    # execute_query returns DataFrame or string error
    if isinstance(result, pd.DataFrame):
         if result.empty:
             return {"sql_result": "No results found."}
         else:
             return {"sql_result": result.to_markdown(index=False)}
    else:
        return {"sql_result": f"Error: {result}"}

def generate_answer_node(state: AgentState):
    question = state["question"]
    query = state["sql_query"]
    result = state["sql_result"]
    error = state.get("error")
    
    if error:
        return {"answer": f"I could not verify the query. Validator says: {error}"}
    
    prompt = ANSWER_GENERATION_PROMPT.format(question=question, query=query, result=result)
    answer = call_gemini(prompt)
    
    return {"answer": answer}

# build the graph
workflow = StateGraph(AgentState)

workflow.add_node("generate_sql", generate_sql_node)
workflow.add_node("validate_sql", validate_sql_node)
workflow.add_node("execute_sql", execute_sql_node)
workflow.add_node("generate_answer", generate_answer_node)

workflow.set_entry_point("generate_sql")

workflow.add_edge("generate_sql", "validate_sql")

def check_validation(state: AgentState):
    if state.get("error"):
        return "generate_answer" # skip execution, go to answer (which reports error)
    return "execute_sql"

workflow.add_conditional_edges(
    "validate_sql",
    check_validation,
    {
        "execute_sql": "execute_sql",
        "generate_answer": "generate_answer"
    }
)

workflow.add_edge("execute_sql", "generate_answer")
workflow.add_edge("generate_answer", END)

app = workflow.compile()

def run_agent(query: str):
    """
    Main entry point for UI or CLI.
    """
    initial_state = {"question": query, "sql_query": "", "sql_result": None, "answer": "", "error": ""}
    result = app.invoke(initial_state)
    return result
