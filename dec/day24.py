import re

def parse_image(markdown):
    alt, src = re.search(r"!\[(.*?)\]\((.*?)\)", markdown).groups()
    return f"<img src=\"{src}\" alt=\"{alt}\">"
