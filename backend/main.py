from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import pandas as pd
import sweetviz as sv
import os
from utils.file_handler import save_upload_file

app = FastAPI()

# Mount static folder for reports
app.mount("/reports", StaticFiles(directory="backend/reports"), name="reports")

@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    file_path = save_upload_file(file)

    # Read CSV
    df = pd.read_csv(file_path)

    # Generate Sweetviz report
    report = sv.analyze(df)
    report_file = f"{os.path.splitext(file.filename)[0]}_report.html"
    report_path = os.path.join("backend/reports", report_file)
    report.show_html(report_path)

    return {"message": "EDA report generated", "report_url": f"/reports/{report_file}"}

@app.get("/")
async def home():
    return HTMLResponse(content=open("frontend/index.html").read())
