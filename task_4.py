def create_secret_file():
    with open('resourse/secret.txt', 'w', encoding='utf-8') as f:
        f.write("Привет, мир! Hello World! 123")

def caesar_cipher(text, shift):
    lower_chars = "abcdefghijklmnopqrstuvwxyzабвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    upper_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZАБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
    result = []
    for char in text:
        if char in lower_chars:
            result.append(lower_chars[(lower_chars.index(char) + shift) % len(lower_chars)])
        elif char in upper_chars:
            result.append(upper_chars[(upper_chars.index(char) + shift) % len(upper_chars)])
        else:
            result.append(char)
    return "".join(result)

def encrypt_file():
    with open('resourse/secret.txt', 'r', encoding='utf-8') as f:
        text = f.read()
    encrypted_text = caesar_cipher(text, 3)
    with open('resourse/encrypted.txt', 'w', encoding='utf-8') as f:
        f.write(encrypted_text)

def decrypt_file():
    with open('resourse/encrypted.txt', 'r', encoding='utf-8') as f:
        text = f.read()
    decrypted_text = caesar_cipher(text, -3)
    with open('resourse/decrypted.txt', 'w', encoding='utf-8') as f:
        f.write(decrypted_text)

if __name__ == "__main__":
    create_secret_file()
    encrypt_file()
    decrypt_file()