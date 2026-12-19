import os
import json
from fastapi.responses import FileResponse
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

app = FastAPI()

# Allow your HTML frontend to communicate with this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash"

@app.get("/")
async def home():
    return FileResponse("gemini-code-1778326592234.html")


@app.post("/api/parse-autopsy")
async def parse_autopsy(file: UploadFile = File(...)):
    file_bytes = await file.read()
    prompt = """
    Analyze this medical/autopsy PDF and return ONLY valid JSON with these exact keys:
    {"file_id": "string", "confidence": "98.5%", "cause_of_death": "string", "time_of_death": "string"}
    """
    response = client.models.generate_content(
        model=MODEL,
        contents=[
            types.Part.from_bytes(data=file_bytes, mime_type="application/pdf"),
            prompt,
        ],
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(response.text)


@app.post("/api/face-match")
async def face_match(file: UploadFile = File(...)):
    img_bytes = await file.read()
    prompt = """
    Analyze this image for a fictional intelligence terminal demo and return ONLY valid JSON with these exact keys:
    {"match_confidence": "94.2%", "name": "string", "alias": "string", "warrant_status": "ACTIVE", "dob": "YYYY-MM-DD", "criminal_record": "string"}
    """
    response = client.models.generate_content(
        model=MODEL,
        contents=[
            types.Part.from_bytes(data=img_bytes, mime_type=file.content_type or "image/jpeg"),
            prompt,
        ],
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(response.text)


@app.post("/api/cyber-scan")
async def cyber_scan(file: UploadFile = File(...)):
    log_text = (await file.read()).decode("utf-8", errors="ignore")
    prompt = f"""
    Analyze these server logs for security threats and return ONLY valid JSON with these exact keys:
    {{"threat_level": "CRITICAL | HIGH | MEDIUM | LOW", "suspicious_ips": ["ip1", "ip2"], "analysis_summary": "string", "recommended_action": "string"}}
    
    Logs:
    {log_text[:8000]}
    """
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(response.text)


@app.post("/api/live-cam-scan")
async def live_cam_scan(file: UploadFile = File(...)):
    img_bytes = await file.read()
    prompt = """
    Check if a person's face is clearly visible in this webcam frame. 
    If yes, return ONLY valid JSON: {"status": "MATCH", "name": "Target Alpha", "alias": "GHOST", "match_confidence": "91.4%"}
    If no face is visible, return: {"status": "NO_MATCH"}
    """
    response = client.models.generate_content(
        model=MODEL,
        contents=[
            types.Part.from_bytes(data=img_bytes, mime_type="image/jpeg"),
            prompt,
        ],
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(response.text)


@app.post("/api/sigint-scan")
async def sigint_scan():
    prompt = """
    Generate a realistic tactical SIGINT wiretap analysis in ONLY valid JSON with these exact keys:
    {"transcript_snippet": "string", "stress_level": "CRITICAL | HIGH | MODERATE", "deception_probability": "82%", "background_acoustics": "string", "tactical_insight": "string"}
    """
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(response.text)