import ast


def truy_cap_phan_tu(tuple_data):
    first_element = tuple_data[0]
    last_element = tuple_data[-1]
    return first_element, last_element


# Nhập tuple từ người dùng
raw_input = input("Nhập tuple, ví dụ (1, 2, 3): ").strip()
input_tuple = ast.literal_eval(raw_input)
if not isinstance(input_tuple, tuple):
    input_tuple = (input_tuple,)
first, last = truy_cap_phan_tu(input_tuple)

# In kết quả
print("Phần tử đầu tiên:", first)
print("Phần tử cuối cùng:", last)
