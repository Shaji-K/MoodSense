from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pickle
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

class TextInput(BaseModel):
    text: str

label_map = {0: "Sadness", 1: "Joy", 2: "Love", 3: "Anger", 4: "Fear", 5: "Surprise"}

@app.get("/")
def root():
    return {"message": "MoodSense API is running"}

@app.post("/predict")
def predict_mood(input: TextInput):
    if not input.text.strip():
        raise HTTPException(status_code=400, detail="Empty text")
    proba = model.predict_proba([input.text])[0]
    pred_class = model.predict([input.text])[0]
    confidence = max(proba)
    return {
        "mood": label_map[pred_class],
        "confidence": round(confidence, 2)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)