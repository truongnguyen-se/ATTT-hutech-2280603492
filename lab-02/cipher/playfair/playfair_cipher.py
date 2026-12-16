class PlayFairCipher:
    def __init__(self) -> None:
        pass

    def create_playfair_matrix(self, key: str):
        key = key.upper().replace("J", "I")
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
        matrix = []
        seen = set()

        for char in key:
            if char in alphabet and char not in seen:
                matrix.append(char)
                seen.add(char)

        for letter in alphabet:
            if letter not in seen:
                matrix.append(letter)
                seen.add(letter)
            if len(matrix) == 25:
                break

        playfair_matrix = [matrix[i : i + 5] for i in range(0, len(matrix), 5)]
        return playfair_matrix

    def find_letter_coords(self, matrix, letter):
        for row in range(len(matrix)):
            for col in range(len(matrix[row])):
                if matrix[row][col] == letter:
                    return row, col
        raise ValueError(f"Unsupported character for Playfair matrix: {letter}")

    def playfair_encrypt(self, plain_text: str, matrix) -> str:
        # Chuyển "J" thành "I" và chỉ giữ các ký tự chữ cái A-Z
        plain_text = "".join(
            ch for ch in plain_text.upper().replace("J", "I") if ch.isalpha()
        )
        if not plain_text:
            return ""
        encrypted_text = ""
        i = 0

        while i < len(plain_text):
            first = plain_text[i]
            if i + 1 < len(plain_text):
                second = plain_text[i + 1]
                if first == second:
                    # Chèn ký tự đệm 'X' (hoặc 'Q' nếu cặp là 'XX') giữa 2 ký tự giống nhau
                    pad = "Q" if first == "X" else "X"
                    pair = first + pad
                    i += 1
                else:
                    pair = first + second
                    i += 2
            else:
                pad = "Q" if first == "X" else "X"
                pair = first + pad
                i += 1

            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])

            if row1 == row2:
                encrypted_text += (
                    matrix[row1][(col1 + 1) % 5] + matrix[row2][(col2 + 1) % 5]
                )
            elif col1 == col2:
                encrypted_text += (
                    matrix[(row1 + 1) % 5][col1] + matrix[(row2 + 1) % 5][col2]
                )
            else:
                encrypted_text += matrix[row1][col2] + matrix[row2][col1]

        return encrypted_text

    def playfair_decrypt(self, cipher_text: str, matrix) -> str:
        cipher_text = "".join(
            ch for ch in cipher_text.upper().replace("J", "I") if ch.isalpha()
        )
        if not cipher_text:
            return ""
        decrypted_text = ""

        for i in range(0, len(cipher_text), 2):
            pair = cipher_text[i : i + 2]
            if len(pair) == 1:
                pair += "X"

            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])

            if row1 == row2:
                decrypted_text += (
                    matrix[row1][(col1 - 1) % 5] + matrix[row2][(col2 - 1) % 5]
                )
            elif col1 == col2:
                decrypted_text += (
                    matrix[(row1 - 1) % 5][col1] + matrix[(row2 - 1) % 5][col2]
                )
            else:
                decrypted_text += matrix[row1][col2] + matrix[row2][col1]

        banro = ""
        for i in range(0, len(decrypted_text) - 2, 2):
            if decrypted_text[i] == decrypted_text[i + 2]:
                banro += decrypted_text[i]
            else:
                banro += decrypted_text[i] + decrypted_text[i + 1]

        if len(decrypted_text) >= 2:
            if decrypted_text[-1] == "X":
                banro += decrypted_text[-2]
            else:
                banro += decrypted_text[-2] + decrypted_text[-1]
        else:
            banro += decrypted_text

        return banro
