import cv2
import time
from deepface import DeepFace
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import threading

app = FastAPI()

# Allow Flutter app access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

latest_emotion = {
    "emotion": "neutral",
    "score": 0.5,
    "timestamp": int(time.time() * 1000)
}

def emotion_loop():
    global latest_emotion
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        try:
            result = DeepFace.analyze(
                frame,
                actions=["emotion"],
                enforce_detection=False
            )

            emotions = {
                k: float(v)
                for k, v in result[0]["emotion"].items()
            }
            dominant = max(emotions, key=emotions.get)
            confidence = float(emotions[dominant]) / 100.0

            latest_emotion = {
                "emotion": str(dominant),
                "score": float(round(confidence, 2)),
                "timestamp": int(time.time() * 1000)
            }


        except Exception as e:
            pass

        time.sleep(2)  # update every 2 seconds


@app.get("/emotion")
def get_latest_emotion():
    return latest_emotion


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    threading.Thread(target=emotion_loop, daemon=True).start()
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
