
import re

def validate_email(email):
    pattern = r'^[\w.-]+@[\w.-]+\.\w+$'
    return re.match(pattern, email) is not None


def format_phone(phone):
    digits = re.sub(r'\D', '', phone)

    if len(digits) == 10:
        return f"+91-{digits[:5]}-{digits[5:]}"

    return phone
