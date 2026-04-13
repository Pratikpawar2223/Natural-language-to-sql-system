from fastapi import FastAPI
from pydantic import BaseModel
from vanna_setup import agent

app = FastAPI()

class Query(BaseModel):
    question: str

def validate_sql(sql):
    banned = ["DROP", "DELETE", "UPDATE", "INSERT"]
    for word in banned:
        if word in sql.upper():
            return False
    return True

@app.post("/chat")
def chat(q: Query):
    sql = agent.generate_sql(q.question)

    if not validate_sql(sql):
        return {"error": "Invalid SQL"}

    try:
        result = agent.run_sql(sql)
        return {
            "sql_query": sql,
            "rows": result
        }
    except Exception as e:
        return {"error": str(e)}

@app.get("/health")
def health():
    return {"status": "ok"}
