import psycopg
from psycopg.rows import dict_row
from fastapi import FastAPI

app = FastAPI(title="ColdTrace")

def query(sql):
    url = "postgresql://coldtrace:devpassword@db:5432/coldtrace"
    with psycopg.connect(url, row_factory=dict_row) as conn:
        return conn.execute(sql).fetchall()

@app.get("/monthly-cost")
def monthly_cost():
    return query("""SELECT month, sum(cost_usd) AS total_cost
        FROM cost_records GROUP BY month ORDER BY month""")

@app.get("/safe-to-delete")
def safe_to_delete():
    return query("""SELECT a.name, a.kind, a.size_gb, r.score, r.monthly_saving
        FROM recommendations r JOIN assets a ON a.id = r.asset_id
        WHERE r.score >= 60 ORDER BY r.score DESC""")

@app.get("/duplicates")
def duplicates():
    return query("""SELECT checksum, count(*) AS copies,
        string_agg(name, ', ') AS files
        FROM assets GROUP BY checksum HAVING count(*) > 1""")

from fastapi.responses import FileResponse

@app.get("/")
def dashboard():
    return FileResponse("dashboard.html")
