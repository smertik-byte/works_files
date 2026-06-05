import os


def create_test_files():
    with open('resourse/file1.txt', 'w', encoding='utf-8') as f:
        f.write("Это текст из первого файла.\nЗдесь может быть любая информация.")
    with open('resourse/file2.txt', 'w', encoding='utf-8') as f:
        f.write("А это содержимое второго файла.\nОно тоже успешно объединится.")
    with open('resourse/file3.txt', 'w', encoding='utf-8') as f:
        f.write("И наконец, третий файл.\nКонец объединения.")


def combine_files():
    input_files = ['file1.txt', 'file2.txt', 'file3.txt']
    output_file = 'resourse/combined.txt'

    with open(output_file, 'w', encoding='utf-8') as outfile:
        for filename in input_files:
            outfile.write(f"=== Содержимое {filename} ===\n")
            try:
                with open(filename, 'r', encoding='utf-8') as infile:
                    content = infile.read()
                    outfile.write(content)
            except FileNotFoundError:
                outfile.write("[Файл не найден]\n")
            outfile.write("\n")

    print(f"Успешно! Файлы объединены в '{output_file}'")


if __name__ == "__main__":
    create_test_files()
    combine_files()