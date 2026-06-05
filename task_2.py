import re
import string
from pathlib import Path

def search_word_in_file():
    word = input("Введите нужное слово: ").strip()
    if not word:
        print("Ошибка: введите слово")
        return

    file_path = Path("resourse/text.txt")
    if not file_path.exists():
        print("Файла не существует")
        return

    total_count = 0
    found_lines = []
    punct_chars = string.punctuation + "«»—…\n\t"

    with open(file_path, 'r', encoding='utf-8') as file:
        for line_num, line in enumerate(file, start=1):
            words = line.lower().split()
            cleaned_words = [w.strip(punct_chars) for w in words]
            matches_in_line = cleaned_words.count(word)
            if matches_in_line:
                total_count += matches_in_line
                found_lines.append(line_num)

                status = "Найдено" if total_count > 0 else "Не найдено"
                print(f"a. Слово '{word}': {status}")
                print(f"b. Количество вхождений: {total_count}")
                lines_output = ", ".join(map(str, found_lines)) if found_lines else "—"
                print(f"c. Номера строк: {lines_output}")

                output_path = Path("resourse/search_results.txt")
                with open(output_path, "w", encoding="utf-8") as out_f:
                    out_f.write(f"Слово для поиска: {word}\n")
                    out_f.write(f"a. Статус: {status}\n")
                    out_f.write(f"b. Встречается раз: {total_count}\n")
                    out_f.write(f"c. Номера строк: {lines_output}\n")
                print(f" Результаты сохранены в '{output_path}'")

if __name__ == "__main__":
    search_word_in_file()





