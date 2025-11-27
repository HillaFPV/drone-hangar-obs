import requests as r
import time


def chat_message(author, message, amount):
    return {
    "type": "textMessage",
    "id": "ChwKGkNMcnAwUHJWLUlvREZXek1sQWtkdEVVcWNB",
    "datetime": "2025-01-15 16:29:28",
    "author": {
        "name": author,
        "imageUrl": "https://yt4.ggpht.com/Bhz7fvUv67q0Az6Bnqc58hWbfly18TIMYhi3rFp8P08u7jsTgMqrmgkN_6ZHXkk9vFvdU7s-bQ=s64-c-k-c0x00ffffff-no-rj",
        "isVerified": False,
        "isChatOwner": False,
        "isChatSponsor": False,
        "isChatModerator": True
    },
    "amountValue": amount,
    "amountString": str(amount),
    "currency": "",
    "message": message,
    "messageEx": [
        message
    ]
}


request = r.post("http://localhost:8000/chat", json=chat_message("@HillaFPV", "Toasty!", 0.0))
