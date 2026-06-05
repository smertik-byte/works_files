def create_test_file():
    with open('resourse/words.txt', 'w', encoding='utf-8') as f:
        f.write("яблоко\nбанан\nкиви\nапельсин\nгруша\nинжир\n")

def process_words():
    with open('resourse/words.txt', 'r', encoding='utf-8') as f:
        words = [line.strip() for line in f if line.strip()]

    sorted_alpha = sorted(words)
    sorted_length = sorted(words, key=len)
    sorted_reverse = sorted(words, reverse=True)

    with open('resourse/sorted_alphabetically.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(sorted_alpha) + '\n')

    with open('resourse/sorted_by_length.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(sorted_length) + '\n')

    with open('resourse/sorted_reverse.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(sorted_reverse) + '\n')

if __name__ == "__main__":
    create_test_file()
    process_words()