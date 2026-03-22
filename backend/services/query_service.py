import time
from db.database import run_query

def safe_execute(sql: str):
    upper_sql = sql.upper()
    if any(forbidden in upper_sql for forbidden in ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER"]):
        return {"error": "Unsafe query blocked."}, 0

    try:
        start_time = time.time()
        result = run_query(sql)
        execution_time = round(time.time() - start_time, 4)
        return result, execution_time
    except Exception as e:
        return {"error": f"Query failed: {str(e)}"}, 0
