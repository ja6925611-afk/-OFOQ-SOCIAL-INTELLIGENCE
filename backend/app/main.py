from fastapi import FastAPI

app = FastAPI(
    title="OFOQ Social Intelligence API",
    description="Arabic-first analytics for authorized public information sources.",
    version="0.1.0",
)

@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/", tags=["system"])
def root() -> dict[str, str]:
    return {"service": "OFOQ Social Intelligence", "version": "0.1.0"}
