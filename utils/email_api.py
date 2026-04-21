import time
import random
import string
import requests
import re


def generate_random_email():
    name = "user" + "".join(random.choices(string.ascii_lowercase + string.digits, k=10))
    domain = "1secmail.com"
    return f"{name}@{domain}"


def get_messages(login, domain):
    url = f"https://www.1secmail.com/api/v1/?action=getMessages&login={login}&domain={domain}"
    return requests.get(url).json()


def get_message_body(login, domain, msg_id):
    url = f"https://www.1secmail.com/api/v1/?action=readMessage&login={login}&domain={domain}&id={msg_id}"
    return requests.get(url).json()


def extract_code(text):
    match = re.search(r"\b\d{4,6}\b", text)
    return match.group(0) if match else None


def get_email_code(email, timeout=60):
    login, domain = email.split("@")

    for _ in range(timeout // 2):
        msgs = get_messages(login, domain)
        if msgs:
            msg_id = msgs[0]["id"]
            body = get_message_body(login, domain, msg_id)
            text = body.get("textBody") or body.get("body") or ""
            code = extract_code(text)
            if code:
                return code
        time.sleep(2)

    raise TimeoutError("Код не пришёл")
