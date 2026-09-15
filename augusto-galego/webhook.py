from fastapi import FastAPI, Request, HTTPException
import uvicorn

app = FastAPI()

def verify_signature(body:bytes, signature:str) -> bool:        #validacao
    return True

@app.post("/webhook/payment")       #endpoint
async def payment_webhook(request: Request):
    body = await request.body()
    signature = request.headers.get("Stripe-Signature")     #Stripe como exemplo

    if not verify_signature(body, signature):
        raise HTTPException(status_code=400,detail="Invalid Signature")

    payload = await request.json()

    if payload["type"] == "payment_intent.succeeded":
        print("Payment succeeded:", payload["data"]["id"])

    return {"status": "ok"}

    uvicorn.run(app, host="0.0.0.0", port=8000)