class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text: str, key: int) -> str:
        if key <= 0:
            raise ValueError("Key must be a positive integer")
        encrypted_text = ""
        for col in range(key):
            pointer = col
            while pointer < len(text):
                encrypted_text += text[pointer]
                pointer += key
        return encrypted_text

    def decrypt(self, text: str, key: int) -> str:
        if key <= 0:
            raise ValueError("Key must be a positive integer")
        decrypted_text = [""] * key
        row, col = 0, 0
        for symbol in text:
            decrypted_text[col] += symbol
            col += 1
            if col == key or (col == key - 1 and row >= len(text) % key):
                col = 0
                row += 1
        return "".join(decrypted_text)
