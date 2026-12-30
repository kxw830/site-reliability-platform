from fastapi import FastAPI, HTTPException

app = FastAPI(title="SRE Reliability Platform")


services = {
        1: {"name": "checkout", "status": "healthy"},
        2: {"name": "payments", "status": "degraded"},
}


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/services/{service_id}")
def get_service(service_id: int):
    if service_id not in services:
        raise HTTPException(status_code=404, detail="Service not found")
    return services[service_id]

