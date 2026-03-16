import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def run_llm(prompt):

    chat = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return chat.choices[0].message.content


# Agent 1 — Query Analyzer
def agent_analyzer(query):

    prompt = f"""
    Analyze the user's question.
    Identify:
    1. Topic
    2. Intent
    3. Difficulty level

    Question: {query}
    """

    return run_llm(prompt)


# Agent 2 — Knowledge Agent
def agent_knowledge(query):

    prompt = f"""
    Provide factual information related to the following query.

    Query: {query}
    """

    return run_llm(prompt)


# Agent 3 — Reasoning Agent
def agent_reasoner(text):

    prompt = f"""
    Organize the following information logically and explain step-by-step.

    Information:
    {text}
    """

    return run_llm(prompt)


# Agent 4 — Response Writer
def agent_writer(text):

    prompt = f"""
    Convert the following explanation into a clear and friendly answer for a student.

    {text}
    """

    return run_llm(prompt)


# Agent 5 — Critic Agent
def agent_critic(answer):

    prompt = f"""
    Improve the following answer for clarity, correctness, and completeness.

    Answer:
    {answer}
    """

    return run_llm(prompt)
