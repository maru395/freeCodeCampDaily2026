def parse_blockquote(markdown):
    cleaned = markdown.replace(">", "").strip()
    return f"<blockquote>{cleaned}</blockquote>"
