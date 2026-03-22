import os
from groq import Groq
from config import GROQ_API_KEY
from utils.prompt_templates import SQL_PROMPT, ANSWER_PROMPT

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in configuration.")

client = Groq(api_key=GROQ_API_KEY)
model_name = "llama-3.3-70b-versatile"

def classify_query(question: str) -> str:
    prompt = f"""
    Classify this query into one of these exact categories:
    - greeting (e.g. hi, hello, hey)
    - business_query (e.g. anything about orders, invoices, deliveries, payments, or customers)
    - irrelevant (e.g. weather, movies, songs, general knowledge)

    Query: {question}

    Answer only with the category name (one word).
    """
    
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model=model_name,
        temperature=0.0
    )
    content = response.choices[0].message.content
    if not content:
        return "business_query"
    return content.strip().lower()

def generate_sql(question: str) -> str:
    prompt = SQL_PROMPT.format(question=question)
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model=model_name,
        temperature=0.0
    )
    content = response.choices[0].message.content
    if not content:
        return "SELECT 1"
        
    sql = content.strip()
    
    # Remove markdown code blocks if Llama3 included them
    if sql.startswith("```sql"):
        sql = sql[6:]
    if sql.startswith("```"):
        sql = sql[3:]
    if sql.endswith("```"):
        sql = sql[:-3]
        
    return sql.strip()

def generate_answer(question: str, result: list) -> str:
    prompt = ANSWER_PROMPT.format(question=question, result=str(result))
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model=model_name,
        temperature=0.7
    )
    content = response.choices[0].message.content
    if not content:
        return "Sorry, I could not generate an answer."
    return content.strip()
