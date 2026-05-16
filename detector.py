import re
from config import ATTACK_RULES

def detect_attack(payload):
    for attack, pattern in ATTACK_RULES.items():
        if re.search(pattern, payload, re.IGNORECASE):
            return attack
    return None
