from Cryptodome.Cipher import DES
from Cryptodome.Util.Padding import pad, unpad
from SinhKhoa import SinhKhoa
def bin_to_bytes(bin_str):
    return int(bin_str, 2).to_bytes(len(bin_str) // 8, byteorder='big')

def bytes_to_bin(byte_data):
    return ''.join(f'{b:08b}' for b in byte_data)

binary_input = '0100100001100101011011000110110001101111001000010000000000000000'  # ví dụ 64-bit (8 byte)
print("Đầu vào:", binary_input)
plaintext_bytes = bin_to_bytes(binary_input)

key = SinhKhoa.Sinh_khoa()[6]
des = DES.new(key, DES.MODE_ECB)

cipher_bytes = des.encrypt(plaintext_bytes)
cipher_bin = bytes_to_bin(cipher_bytes)
print("Sau khi mã hóa:", cipher_bin)

dec_bytes = des.decrypt(cipher_bytes)
dec_bin = bytes_to_bin(dec_bytes)
print("Sau khi giải mã:", dec_bin)
