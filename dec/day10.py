import re

def parse_bold(markdown):
    return re.sub(r'(\*\*|__)(?=\S)(.+?)(?<=\S)\1', r'<b>\2</b>', markdown)
