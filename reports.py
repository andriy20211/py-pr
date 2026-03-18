def save_session_report(characters, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("--- Game Session Report ---\n")
        
        for char in characters:
            ach_list = list(char["achievements"])
            ach_str = ", ".join(ach_list) if ach_list else "None"
            
            file.write(f"Character: {char['name']}\n")
            file.write(f"Status: Alive\n")
            file.write(f"Achievements: {ach_str}\n")
            file.write(f"Efficiency: {char['total_score']}\n")
            file.write("\n" + "\n")