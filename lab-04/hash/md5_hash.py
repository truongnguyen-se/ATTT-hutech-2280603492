import math

# Bảng hằng số K và số lượng dịch trái s theo chuẩn RFC 1321
K = [int((2**32) * abs(math.sin(i + 1))) & 0xFFFFFFFF for i in range(64)]
S = [
    7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22,
    5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20,
    4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23,
    6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21,
]


def left_rotate(value, shift):
    return ((value << shift) | (value >> (32 - shift))) & 0xFFFFFFFF


def md5(message: bytes) -> str:
    a0 = 0x67452301
    b0 = 0xEFCDAB89
    c0 = 0x98BADCFE
    d0 = 0x10325476

    # Tiền xử lý chuỗi văn bản (padding) theo đơn vị bit
    original_length_bits = (len(message) * 8) & 0xFFFFFFFFFFFFFFFF
    padded = bytearray(message)
    padded.append(0x80)
    while len(padded) % 64 != 56:
        padded.append(0x00)
    padded.extend(original_length_bits.to_bytes(8, byteorder="little"))

    for offset in range(0, len(padded), 64):
        block = padded[offset : offset + 64]
        words = [
            int.from_bytes(block[j : j + 4], byteorder="little")
            for j in range(0, 64, 4)
        ]
        a, b, c, d = a0, b0, c0, d0

        for i in range(64):
            if i < 16:
                f = (b & c) | ((~b) & d)
                g = i
            elif i < 32:
                f = (d & b) | ((~d) & c)
                g = (5 * i + 1) % 16
            elif i < 48:
                f = b ^ c ^ d
                g = (3 * i + 5) % 16
            else:
                f = c ^ (b | (~d))
                g = (7 * i) % 16

            temp = (a + f + K[i] + words[g]) & 0xFFFFFFFF
            a, d, c, b = d, c, b, (b + left_rotate(temp, S[i])) & 0xFFFFFFFF

        a0 = (a0 + a) & 0xFFFFFFFF
        b0 = (b0 + b) & 0xFFFFFFFF
        c0 = (c0 + c) & 0xFFFFFFFF
        d0 = (d0 + d) & 0xFFFFFFFF

    return "".join(
        word.to_bytes(4, byteorder="little").hex() for word in (a0, b0, c0, d0)
    )


if __name__ == "__main__":
    input_string = input("Nhập chuỗi cần băm: ")
    md5_hash = md5(input_string.encode("utf-8"))
    print("Mã băm MD5 của chuỗi '{}' là: {}".format(input_string, md5_hash))
