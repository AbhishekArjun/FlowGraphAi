from fastapi import APIRouter
from db.models import QueryRequest
from services.llm_service import generate_sql, generate_answer, classify_query
from services.query_service import safe_execute
from services.graph_service import get_graph

router = APIRouter()

@router.post("/query")
def query_endpoint(req: QueryRequest):
    try:
        intent = classify_query(req.question)
    except Exception as e:
        return {
            "sql": None,
            "result": [],
            "answer": f"API Error (Is your Groq API key valid in config.py?): {str(e)}",
            "execution_time": 0
        }

    if "greeting" in intent:
        return {
            "sql": None,
            "result": [],
            "answer": "Hello! I am your Business Data Assistant. Ask me about orders, deliveries, invoices, or payments.",
            "execution_time": 0
        }
    elif "irrelevant" in intent:
        return {
            "sql": None,
            "result": [],
            "answer": "I can help with:\n• Orders\n• Deliveries\n• Invoices\n• Payments\n\nTry asking: \"Show orders not billed\"",
            "execution_time": 0
        }

    try:
        sql = generate_sql(req.question)
        result, exec_time = safe_execute(sql)
        
        if isinstance(result, dict) and "error" in result:
            answer = result["error"]
        else:
            answer = generate_answer(req.question, result)
    except Exception as e:
        return {
            "sql": None,
            "result": [],
            "answer": f"API Error (Is your Groq API key valid in config.py?): {str(e)}",
            "execution_time": 0
        }

    return {
        "sql": sql,
        "result": result,
        "answer": answer,
        "execution_time": exec_time
    }

@router.get("/graph")
def graph_endpoint():
    return get_graph()
