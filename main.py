from fastapi import FastAPI

app = FastAPI(title="SRE Reliability Platform")

@app.get("/health")
def health():
    return {"status": "ok"}
