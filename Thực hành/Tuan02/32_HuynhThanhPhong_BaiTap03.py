# Họ và tên: Huỳnh Thanh Phong
# STT: 36
# MSSV: B2207555
# Học phần: AT&BMTT HKI25-26

import base64
from Cryptodome.Cipher import DES
import pandas as pd

# Ý tưởng của em: Dùng cột value (tên quốc gia) trong file .csv để làm key, 
# duyệt quá tất cả, mỗi key dùng để giải mã văn bản đã cho, 
# nếu sau khi giải mã, plantext khớp với đề bài cho thì quốc 
# gia tìm được chính là key chính thức dùng để giải mã các đoạn 
# văn bản còn lại của đề cho

# Kết quả:
# Key: Haiti
# Giải mã được: The treasure is under the coconut tree
# ciphertext: LsmDvf9t1pLPn+NZ99+cVx+V1ROl2/9KNqk9PLTe5uRii/aNc/X3tw== - key: Haiti: 
# plantext: The coconut tree is in the yellow house
# ciphertext: 5cdbWs00vXghkBLECplG8ClNQ2Da5R/9KZ0bAKRs+bPvhwOwIt7Sh2ZZFtxHBAK9 - key: Haiti:
# plantext: The owner of this house is the president
def pad(s):
    pad_len = 8 - len(s) % 8
    return s + chr(pad_len) * pad_len

def unpad(s): return s[:-ord(s[len(s)-1:])]

df = pd.read_csv("./country.csv")
countries = df["value"].dropna().tolist()
target_plain = "The treasure is under the coconut tree"
cipher_b64 = "lIZg7tB/NvuG4MXsCDFUsRjvQrjw/UuUGzZw+QMMDF4nGjQCGzY0Uw=="

def decrypt_DES(cipher_b64, key_str):
    try:
        key = pad(key_str)[:8].encode("utf8")
        cipher = DES.new(key, DES.MODE_ECB)
        data = base64.b64decode(cipher_b64)
        txt = cipher.decrypt(data).decode("utf8")
        return unpad(txt)
    except Exception:return None

found = False
valid_results = []
key = ""
for c in countries:
    text = decrypt_DES(cipher_b64, c)
    if text:
        valid_results.append((c, text))
        if text == target_plain:
            print(f"Key: {c}")
            print(f"Giải mã được: {text}")
            found = True
            key = c
            break
if not found: print("Không tìm thấy khóa cho ra đúng chuỗi mục tiêu.")

ciphertext1 = "LsmDvf9t1pLPn+NZ99+cVx+V1ROl2/9KNqk9PLTe5uRii/aNc/X3tw=="
ciphertext2 = "5cdbWs00vXghkBLECplG8ClNQ2Da5R/9KZ0bAKRs+bPvhwOwIt7Sh2ZZFtxHBAK9"

print(f"ciphertext: {ciphertext1} - key: {key}: plantext: {decrypt_DES(ciphertext1, key)}")
print(f"ciphertext: {ciphertext2} - key: {key}: plantext: {decrypt_DES(ciphertext2, key)}")
