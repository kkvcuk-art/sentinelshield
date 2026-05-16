RISK_SCORE = {
    "SQL_INJECTION": 80,
    "XSS": 60,
    "DIRECTORY_TRAVERSAL": 60,
    "COMMAND_INJECTION": 80
}

def calculate_risk(attack):
    return RISK_SCORE.get(attack, 0)
