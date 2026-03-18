from utils import analyze_numeric_log, analyze_text_log, analyze_characters
from achievements import assign_achievements
from reports import save_session_report
import os # Додали для перевірки шляху

def main():
    print("--- Початок роботи програми ---") # ПЕРЕВІРКА 1
    
    events_input = [15, -8, 0, 30, -12, 5, 0, -3, 20]
    log_input = """...""" # Ваш текст
    characters_input = [
        {"name": "Warrior", "actions": [25, -10, 0, 40, -5]},
        {"name": "Mage", "actions": [60, 0, -25, 30]},
        {"name": "Archer", "actions": [20, 0, 15, 0, 10]}
    ]

    # Етап 1: ПР1
    char_results, _ = analyze_characters(characters_input)
    print("Аналіз ПР1 завершено") # ПЕРЕВІРКА 2
    
    # Етап 2: ПР2
    processed_chars = assign_achievements(char_results)
    
    # Етап 3: Фільтрація
    rewarded_chars = [c for c in processed_chars if c["achievements"]]
    rewarded_chars.sort(key=lambda x: x["total_score"], reverse=True)
    
    # Етап 4: Збереження
    file_name = "result.txt"
    save_session_report(rewarded_chars, file_name)
    
    # ПЕРЕВІРКА 3
    print(f"--- Успіх! Файл '{file_name}' створено ---")
    print(f"Шлях до файлу: {os.path.abspath(file_name)}")

if __name__ == "__main__":
    main()