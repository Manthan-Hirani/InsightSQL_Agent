import streamlit as st
import pandas as pd
import sys
import os

# Add the project root directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.agent import run_agent

st.set_page_config(page_title="InsightSQL Agent", layout="wide")

st.title("InsightSQL Agent 🤖")
st.markdown("Ask questions about your data in natural language.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input(""):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.spinner("Analyzing..."):
        try:
            # Run the agent
            response = run_agent(prompt)
            answer = response["answer"]
            sql_query = response.get("sql_query", "")
            sql_result = response.get("sql_result")
            error = response.get("error")

            # Display assistant response in chat message container
            with st.chat_message("assistant"):
                st.markdown(answer)
                
                with st.expander("See details"):
                    st.code(sql_query, language="sql")
                    if error:
                        st.error(f"Validation Error: {error}")
                    elif sql_result is not None:
                         # Attempt to parse markdown table back to DF for nicer display?
                         # Or just display markdown.
                         st.markdown("### Results")
                         st.markdown(sql_result)

            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": answer})
        
        except Exception as e:
            st.error(f"An error occurred: {e}")
