import re


def convert_list_item(markdown):
  pattern = r"^\s*\d+\.\s+"

  if not re.match(pattern, markdown):
    return "Invalid format"

  cleaned = re.sub(pattern, "", markdown).strip()
  return f"<li>{cleaned}</li>"


