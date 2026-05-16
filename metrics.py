import json
from collections import Counter, defaultdict
from config import LOG_FILE

def dashboard_metrics():
    total = 0
    per_day = defaultdict(int)
    attacks = Counter()

    try:
        with open(LOG_FILE) as f:
            for line in f:
                log = json.loads(line)
                total += 1
                attacks[log["attack_type"]] += 1
                day = log["timestamp"][:10]
                per_day[day] += 1
    except:
        pass

    avg = round(total / max(len(per_day), 1), 2)

    return {
        "total": total,
        "average": avg,
        "attacks": dict(attacks),
        "timeline": dict(per_day)
    }

def ip_analytics():
    ip_data = defaultdict(lambda: {
        "total": 0,
        "blocked": 0,
        "attacks": Counter()
    })

    try:
        with open(LOG_FILE) as f:
            for line in f:
                log = json.loads(line)
                ip = log["source_ip"]
                ip_data[ip]["total"] += 1
                if log["decision"] == "BLOCKED":
                    ip_data[ip]["blocked"] += 1
                ip_data[ip]["attacks"][log["attack_type"]] += 1
    except:
        pass

    result = []
    for ip, d in ip_data.items():
        result.append({
            "ip": ip,
            "total": d["total"],
            "blocked": d["blocked"],
            "top_attack": d["attacks"].most_common(1)[0][0]
        })

    return sorted(result, key=lambda x: x["total"], reverse=True)
