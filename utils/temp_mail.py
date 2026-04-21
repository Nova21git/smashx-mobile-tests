import time
import random
import string
import requests
import re


API = "https://api.internal.temp-mail.io/api/v3"


def generate_random_email():
    name = "user" + "".join(random.choices(string.ascii_lowercase + string.digits, k=10))
    domain = random.choice([
        "fexbox.org",
        "fexpost.com",
        "fexmail.net",
        "tempmail.plus"
    ])
    return f"{name}@{domain}"



def get_messages(email):
    url = f"{API}/email/{email}/messages"
    return requests.get(url).json()


def get_message_body(email, msg_id):
    url = f"{API}/email/{email}/messages/{msg_id}"
    return requests.get(url).json()


def extract_code(text):
    match = re.search(r"\b\d{4,6}\b", text)
    return match.group(0) if match else None


def get_email_code(email, timeout=90):
    for _ in range(timeout // 2):
        msgs = get_messages(email)
        if isinstance(msgs, list) and msgs:
            msg_id = msgs[0]["id"]
            body = get_message_body(email, msg_id)
            text = body.get("body_text") or body.get("body_html") or ""
            code = extract_code(text)
            if code:
                return code
        time.sleep(2)

    raise TimeoutError("Код не пришёл")
