from pathlib import Path

def count_file_statistics():
    script_dir = Path(__file__).parent
    resourse_dir = script_dir / "resourse"

    input_file = resourse_dir / "input.txt"
    output_file = resourse_dir / "statistics.txt"

    if not input_file.exists():
        print(f"Файл не найден! Убедитесь, что input.txt лежит в папке:\n   {resourse_dir.absolute()}")
        return

    line_count = 0
    word_count = 0

    try:
        with open(input_file, 'r', encoding = 'utf-8') as infile:
            for line in infile:
                line_count += 1
                word_count += len(line.split())

        with open(output_file, 'w', encoding = 'utf-8') as outfile:
            outfile.write(f"Количество строк: {line_count}\n")
            print(f"Количество строк: {line_count}")

            outfile.write(f"Количество слов: {word_count}\n")
            print(f"Количество слов: {word_count}\n")


            print(f"Успешно сохранено в '{output_file}'")

    except FileNotFoundError:
        print(f"Ошибка: файл '{input_file}' не найден.")
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")

if __name__ == "__main__":
    count_file_statistics()






