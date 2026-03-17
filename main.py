from fastapi import FastAPI
app = FastAPI(title="Bilal Kashif API")

@app.get("/factorial/{n}")
def factorial(n: int):
    if n < 0:
        return {"error": "Number must be non-negative"}

    r = 1
    for i in range(1, n + 1):
        r = r*i

    return {
        "number": n,
        "factorial": r
    }
