import re


def to_screaming_snake_case(variable_name):
  s = variable_name.replace("-", "_")
  s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s)

  return s.upper()
