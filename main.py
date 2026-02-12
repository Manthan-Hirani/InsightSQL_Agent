import os
import sys
import subprocess

# Ensure src directory is in the path so we can import modules if needed
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def run_streamlit():
    print("Starting InsightSQL Agent UI...")
    try:
        subprocess.run(["streamlit", "run", "src/ui.py"], check=True)
    except FileNotFoundError:
        print("Error: streamlit not found. Please install requirements.txt first.")
    except Exception as e:
        print(f"Error running Streamlit: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--cli":
        # simple CLI test mode
        from src.agent import run_agent
        print("InsightSQL Agent CLI Mode")
        while True:
            q = input("Question (or 'exit'): ")
            if q.lower() == 'exit': break
            res = run_agent(q)
            print(f"Answer: {res['answer']}")
            print(f"SQL: {res.get('sql_query')}")
    else:
        run_streamlit()
