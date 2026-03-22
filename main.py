from fastapi import FastAPI, File, UploadFile, Form
import shutil
import os

from vision import detect_vehicle_type, detect_damage
from nlp import detect_intent
from fusion import generate_service_record

app = FastAPI(title="Vehicle Intelligence API")

@app.get("/")
def home():
    return {"message": "Vehicle AI System Running"}

@app.post("/analyze/")
async def analyze_vehicle(
    file: UploadFile = File(...),
    text: str = Form(...)
):
    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    vehicle_type = detect_vehicle_type(file_path)
    damage = detect_damage(file_path)
    intent = detect_intent(text)

    result = generate_service_record(vehicle_type, damage, intent)

    os.remove(file_path)

    return result
