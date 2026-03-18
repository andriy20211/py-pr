import collections

def analyze_numeric_log(events):
    if not events:
        return {}

    positives = [x for x in events if x > 0]
    negatives = [x for x in events if x < 0]
    zeros = [x for x in events if x == 0]

    return {
        "count": len(events),
        "total_score": sum(events),
        "average": round(sum(events) / len(events), 2) if events else 0,
        "positive_count": len(positives),
        "negative_count": len(negatives),
        "zero_count": len(zeros),
        "min_value": min(events) if events else 0,
        "max_value": max(events) if events else 0
    }

def analyze_text_log(log_text):
    lower_log = log_text.lower()
    lines = [line.strip() for line in lower_log.split('\n') if line.strip()]
    
    char_count = len(lower_log.replace(" ", "").replace("\n", "").replace("\r", ""))
    words = lower_log.split()
    word_count = len(words)
    
    player_lines = sum(1 for line in lines if "player" in line)
    enemy_lines = sum(1 for line in lines if "enemy" in line)
    
    most_common_event = "None"
    if lines:
        most_common_event = collections.Counter(lines).most_common(1)[0][0]

    return {
        "char_count": char_count,
        "word_count": word_count,
        "player_lines": player_lines,
        "enemy_lines": enemy_lines,
        "most_common_event": most_common_event
    }

def analyze_characters(characters):
    results = []
    for char in characters:
        name = char["name"]
        actions = char["actions"]
        total = sum(actions)
        avg = round(total / len(actions), 2) if actions else 0
        results.append({
            "name": name,
            "actions": actions,
            "total_score": total,
            "avg_score": avg
        })
    
    best_char = max(results, key=lambda x: x["total_score"]) if results else None
    return results, best_char