from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from PIL import Image, ImageOps
from io import BytesIO
import threading

app = FastAPI()
model = None
lock = threading.Lock()
MODEL = "neghani/plantvillage-mobilenetv2"

def predict(image):
    global model
    with lock:
        if model is None:
            from transformers import pipeline
            model = pipeline("image-classification", model=MODEL, revision="v1.0", device=-1)
        return model(image, top_k=3)

def guidance(label):
    s = label.lower()
    if "healthy" in s:
        return "No disease recognized in this class. Monitor new growth and maintain good watering and airflow."
    if any(x in s for x in ["virus", "mosaic", "curl"]):
        return "Isolate affected plants where practical. Inspect for insect vectors and seek local advice on removal and vector management. Viruses cannot be cured with fungicides."
    if any(x in s for x in ["bacterial", "bacteria"]):
        return "Avoid overhead watering and handling wet foliage. Clean tools and consult an extension specialist before treatment."
    if "mite" in s:
        return "Inspect leaf undersides for mites. Reduce plant stress and ask local extension services about integrated pest management."
    return "Remove heavily affected debris where appropriate, improve airflow and avoid wetting leaves. Confirm the pathogen locally before selecting any treatment."

@app.post("/api/analyze")
def analyze(file: UploadFile = File(...)):
    raw = file.file.read(8 * 1024 * 1024 + 1)
    if len(raw) > 8 * 1024 * 1024:
        raise HTTPException(413, "Image exceeds 8 MB")
    try:
        image = Image.open(BytesIO(raw))
        if image.width * image.height > 25000000:
            raise ValueError("Image too large")
        image = ImageOps.exif_transpose(image).convert("RGB")
        image.thumbnail((1600, 1600))
    except Exception:
        raise HTTPException(400, "Invalid or oversized image")
    try:
        results = predict(image)
    except Exception:
        raise HTTPException(503, "Model unavailable. Check internet access and server logs.")
    top = results[0]
    uncertain = top["score"] < 0.75
    return {"label": top["label"], "confidence": top["score"], "uncertain": uncertain,
            "alternatives": results,
            "remedy": "Retake a clear photo and consult a local specialist before treatment." if uncertain else guidance(top["label"]),
            "nutrition": "A photo cannot confirm nutrient deficiencies. Check soil pH and nutrient levels and request tissue testing. Use test results and local crop guidance to select fertilizer and rates."}

app.mount("/", StaticFiles(directory="static", html=True), name="static")
