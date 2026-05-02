from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from inference_sdk import InferenceHTTPClient
import uuid
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="API_KEY_LO"
)

@app.get("/")
def home():
    return {"status": "ok"}

@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    contents = await file.read()

    filename = f"temp_{uuid.uuid4().hex}.jpg"
    with open(filename, "wb") as f:
        f.write(contents)

    result = client.run_workflow(
        workspace_name="syahnas-workspace",
        workflow_id="detect-count-and-visualize",
        images={"image": filename}
    )

    os.remove(filename)
    return result