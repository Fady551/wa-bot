import os
import requests
from fastapi import FastAPI, Request, Response

VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "change-me")
WHATSAPP_TOKEN = os.environ.get("WHATSAPP_TOKEN", "")
PHONE_NUMBER_ID = os.environ.get("PHONE_NUMBER_ID", "")
GRAPH_URL = f"https://graph.facebook.com/v21.0/{PHONE_NUMBER_ID}/messages"

app = FastAPI()


def send_text(to: str, body: str) -> None:
    """Send a plain text message back to the user."""
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json",
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": body},
    }
    r = requests.post(GRAPH_URL, json=payload, headers=headers, timeout=15)
    r.raise_for_status()


@app.get("/webhook")
def verify(request: Request):
    """Meta calls this once to verify the webhook."""
    params = request.query_params
    if params.get("hub.mode") == "subscribe" and params.get("hub.verify_token") == VERIFY_TOKEN:
        return Response(content=params.get("hub.challenge", ""), media_type="text/plain")
    return Response(status_code=403)


@app.post("/webhook")
async def receive(request: Request):
    """Every incoming WhatsApp message lands here."""
    data = await request.json()

    for entry in data.get("entry", []):
        for change in entry.get("changes", []):
            value = change.get("value", {})
            for message in value.get("messages", []):
                if message.get("type") != "text":
                    continue
                sender = message["from"]
                text = message["text"]["body"]
                send_text(sender, f"وصلتني رسالتك: {text}")

    # Meta needs a 200 quickly or it retries.
    return {"status": "ok"}
