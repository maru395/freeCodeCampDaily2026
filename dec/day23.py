import re

def email_chain_count(subject):

    return len(re.findall(r"fw:|fwd:|re:", subject, re.IGNORECASE))
