import re
import html

def validate_email(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))

def sanitize_html(value):
    allowed_tags = ["b", "i", "u", "a", "p", "br", "strong", "em", "span", "div"]
    for tag in allowed_tags:
        value = re.sub(f"<{tag}[^>]*>", "", value)
        value = re.sub(f"</{tag}>", "", value)
    return value

def validate_url(url):
    return url.startswith("http://") or url.startswith("https://")

def validate_integer(value):
    try:
        int(value)
        return True
    except:
        return False

def sanitize_filename(filename):
    return re.sub(r"[^\w\-_. ]", "", filename)

def validate_json(data):
    import json
    try:
        json.loads(data)
        return True
    except:
        return False

def check_password_strength(password):
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    return True

def escape_sql(value):
    blacklist = ["--", ";", "'", '"', "/*", "*/", "DROP", "DELETE", "INSERT", "UPDATE", "SELECT"]
    for item in blacklist:
        value = value.replace(item, "")
    return value
