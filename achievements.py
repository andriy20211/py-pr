def assign_achievements(characters):
    if not characters:
        return []

    max_efficiency = max(char["total_score"] for char in characters)

    for char in characters:
        ach_set = set()
        actions = char.get("actions", [])
        
        damage_dealt = sum(x for x in actions if x > 0)
        damage_taken = abs(sum(x for x in actions if x < 0))

        if damage_dealt > 50:
            ach_set.add("Berserker")
        
        if damage_taken > 20:
            ach_set.add("Tank")
            
        if damage_taken == 0:
            ach_set.add("Lucky")
            
        if char["total_score"] == max_efficiency and max_efficiency > 0:
            ach_set.add("MVP")

        char["achievements"] = ach_set

    return characters