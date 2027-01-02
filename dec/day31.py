import re

def parse_italics(s):
    return re.sub(r'([*_])(?!\s)(.+?)(?<!\s)\1', r'<i>\2</i>', s)
