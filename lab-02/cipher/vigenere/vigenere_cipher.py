class VigenereCipher:
    def __init__(self):
        pass

    def vigenere_encrypt(self, plain_text: str, key: str) -> str:
        if not key:
            return plain_text
        encrypted_text = ""
        key_index = 0
        for char in plain_text:
            if char.isalpha():
                key_shift = ord(key[key_index % len(key)].upper()) - ord("A")
                if char.isupper():
                    encrypted_text += chr(
                        (ord(char) - ord("A") + key_shift) % 26 + ord("A")
                    )
                else:
                    encrypted_text += chr(
                        (ord(char) - ord("a") + key_shift) % 26 + ord("a")
                    )
                key_index += 1
            else:
                encrypted_text += char
        return encrypted_text

    def vigenere_decrypt(self, encrypted_text: str, key: str) -> str:
        if not key:
            return encrypted_text
        decrypted_text = ""
        key_index = 0
        for char in encrypted_text:
            if char.isalpha():
                key_shift = ord(key[key_index % len(key)].upper()) - ord("A")
                if char.isupper():
                    decrypted_text += chr(
                        (ord(char) - ord("A") - key_shift) % 26 + ord("A")
                    )
                else:
                    decrypted_text += chr(
                        (ord(char) - ord("a") - key_shift) % 26 + ord("a")
                    )
                key_index += 1
            else:
                decrypted_text += char
        return decrypted_text

    # Alias thuận tiện cho API / Web app
    encrypt_text = vigenere_encrypt
    decrypt_text = vigenere_decrypt
