
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Tool 1: Calculator
def calculator(expression):
    allowed = set("0123456789+-*/(). ")
    if not expression or any(c not in allowed for c in expression):
        return "Invalid mathematical expression"

    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception:
        return "Calculation error"


# Tool 2: Knowledge Search
def knowledge_search(query):
    knowledge = {
        "ai": "Artificial Intelligence enables machines to perform tasks requiring human intelligence.",
        "machine learning": "Machine Learning allows computers to learn patterns from data.",
        "deep learning": "Deep Learning uses multi-layered neural networks.",
        "rag": "RAG retrieves relevant documents and uses them to generate answers."
    }

    query = query.lower()

    for key, value in knowledge.items():
        if key in query:
            return value

    return "No matching information found."


# Agent loop
def run_agent(question):

    print("\nUSER:", question)

    print("\nAgent selecting a tool...")

    prompt = f"""
Choose the best tool for the user's question.

Available tools:
1. calculator - for mathematical calculations
2. knowledge_search - for AI-related knowledge questions

Return only JSON in this format:
{{"tool": "calculator", "input": "10 + 20"}}

or

{{"tool": "knowledge_search", "input": "machine learning"}}

User question: {question}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )

    import json
    action = json.loads(response.text)

    tool = action.get("tool")
    tool_input = action.get("input", "")

    print("\nACTION:", tool)
    print("INPUT:", tool_input)

    if tool == "calculator":
        result = calculator(tool_input)

    elif tool == "knowledge_search":
        result = knowledge_search(tool_input)

    else:
        result = "Unknown tool selected"

    print("\nOBSERVATION:", result)

    # Generate final answer
    final_prompt = f"""
User question: {question}
Tool result: {result}

Give a clear and simple final answer.
"""

    final_response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=final_prompt
    )

    print("\nFINAL ANSWER:")
    print(final_response.text)


print("=" * 45)
print("REACT AI AGENT")
print("=" * 45)

while True:
    question = input("\nAsk something (type exit to stop): ")

    if question.lower() == "exit":
        print("Agent stopped.")
        break

    run_agent(question)
