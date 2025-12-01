# biotech_agent/agent.py
#from langchain.schema import HumanMessage
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from openai import OpenAI
import os

def run_simple_test_agent():
    print("Initializing a simple test for our Agentic AI environment...")

    # A very basic check to ensure OpenAI library can be imported
    try:
        client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        # We won't make an actual API call here to avoid needing an API key for setup,
        # but just checking client creation shows the library is accessible.
        print("OpenAI client initialized successfully (API key check skipped).")
    except Exception as e:
        print(f"Error initializing OpenAI client: {e}")
        print("Please ensure you have set your OPENAI_API_KEY environment variable if you plan to make API calls.")

    # A very basic check to ensure LangChain library can be imported
    try:
        message = HumanMessage(content="Hello from the Agentic AI environment!")
        print(f"LangChain HumanMessage created: {message.content}")
        print("LangChain library successfully imported.")
    except Exception as e:
        print(f"Error importing LangChain: {e}")

    print("Environment test complete.")

if __name__ == "__main__":
    run_simple_test_agent()