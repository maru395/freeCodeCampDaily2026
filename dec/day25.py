def generate_snowflake(s):
    return "\n".join(line + line[::-1] for line in s.split("\n"))
