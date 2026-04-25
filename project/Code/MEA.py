import numpy as np
# from SinhKhoa import SinhKhoa # Giả định file này tồn tại và hoạt động đúng
# from TraBang import Trabang   # Giả định file này tồn tại và hoạt động đúng
from typing import List, Tuple
from MBox import MBox, create_mbox_csv
import hashlib


# Giả định Class SinhKhoa tồn tại với phương thức Sinh_khoa()
class SinhKhoa:
    @staticmethod
    def Sinh_khoa():
        # Trả về một list chứa các ma trận khóa (tổng cộng 36 ma trận 3x3)
        # Đây chỉ là dữ liệu giả để code chạy được, bạn cần đảm bảo SinhKhoa.py cung cấp đúng
        num_keys = 36
        key_list = [np.random.randint(0, 256, (3, 3), dtype=int) for _ in range(num_keys)]
        # Vì hàm main gọi key_list = SinhKhoa.Sinh_khoa()[3], nên ta giả định nó trả về một tuple 
        # và list khóa là phần tử thứ 4 (index 3).
        return (None, None, None, key_list) 

# Copy class Trabang từ TraBang.py để code này có thể chạy
# (Cần import Trabang ở môi trường thực tế)

def from_bytes(block_bytes):
    data = list(block_bytes)
    while len(data) < 9:
        data.append(0)
    return np.array(data, dtype=int).reshape(3, 3)

def to_bytes(A):
    flat = A.flatten()
    return bytes([x & 0xFF for x in flat])

def xor_matrix(A, K):
    return np.bitwise_xor(A, K)

def row_interchange(A):
    return np.roll(A, shift=-1, axis=0)

def inverse_row_interchange(A):
    return np.roll(A, shift=1, axis=0)

# Khởi tạo bảng M-Box
csv_file = create_mbox_csv()  # lưu cùng thư mục với file Python
mbox_dict = MBox.load_mbox_table(csv_file)

def encrypt_block(block, key_list):
    A = from_bytes(block)

    A2 = np.array([[A[2,1], A[2,2], A[0,1]],
                   [A[0,2], A[0,0], A[1,0]],
                   [A[1,1], A[2,0], A[1,2]]], dtype=int)

    # Key scheduling slices
    key_list_p1 = key_list[4:36]   # Indices 4..35 inclusive (32 keys: K4..K35)
    key_list_p2 = key_list[0:3]    # Indices 0..2 (3 keys: K0..K2)

    if len(key_list_p1) < 32:
        raise ValueError("key_list_p1 must contain 32 matrices (indices 4..35). Found: {}".format(len(key_list_p1)))

    # # Phase-I: 16 rounds
    # for i in range(16):
    #     Ki1 = key_list_p1[2*i]       # K4, K6, K8, ... K34
    #     Ki2 = key_list_p1[2*i + 1]   # K5, K7, K9, ... K35

    #     A3 = xor_matrix(A2, Ki1)
    #     A4 = MBox.m_box_transform(A3, mbox_dict)
    #     A5 = Trabang.log_transform(A4)
    #     A6 = xor_matrix(A5, Ki2)
    #     A7 = MBox.m_box_transform(A6, mbox_dict)
    #     A8 = Trabang.exp_transform(A7)

    #     # ensure bytes range
    #     A2 = (A8 & 0xFF).astype(int)

    # Phase-II: 3 rounds (1..3)
    for i in range(3):
        Ki = key_list_p2[i] # i = 0, 1, 2. Keys: K0, K1, K2
        A9 = xor_matrix(A2, Ki)
        # A10 = row_interchange(A9)
        # A11 = Trabang.s_box_transform(A10)
        # A2 = (A11 & 0xFF).astype(int)

    return to_bytes(A2)

def decrypt_block(block, key_list):
    A = from_bytes(block)
    A2 = np.array([[A[1,1], A[1,2], A[2,1]],
                   [A[2,2], A[2,0], A[0,0]],
                   [A[0,1], A[1,0], A[0,2]]])

    key_list_p1 = key_list[4:36]
    key_list_p2 = key_list[0:3]

    # --- Step 1: Reverse 3 last rounds (Phase-II ngược lại) ---
    for i in reversed(range(3)):
        Ki = key_list_p2[i] # i = 2, 1, 0. Keys: K2, K1, K0
        # A3 = Trabang.inverse_s_box_transform(A2)
        # A4 = inverse_row_interchange(A3)
        A5 = xor_matrix(A2, Ki)
        A2 = A5

    # # --- Step 2: Reverse 16 rounds (Phase-I ngược lại) ---
    # for j in reversed(range(16)): # j = 15, 14, ..., 0
        
    #     # SỬA LỖI Ở ĐÂY: Dùng chỉ mục chính xác (bỏ modulo)
    #     Ki1 = key_list_p1[2*j]       # j=15 -> K30 (Ki1); j=0 -> K4 (Ki1)
    #     Ki2 = key_list_p1[2*j + 1]   # j=15 -> K31 (Ki2); j=0 -> K5 (Ki2)
        
    #     # LƯU Ý: Phép nghịch đảo dùng khóa ngược lại
    #     # Mã hóa: ... XOR Ki1 -> MBox -> Log -> XOR Ki2 -> MBox -> Exp -> ...
    #     # Giải mã: ... InvExp -> InvMBox -> XOR Ki2 -> InvLog -> InvMBox -> XOR Ki1 -> ...
        
    #     A6 = Trabang.inverse_exp_transform(A2)
    #     A7 = MBox.m_box_inverse(A6, mbox_dict)
    #     A8 = xor_matrix(A7, Ki2)
    #     A9 = Trabang.inverse_log_transform(A8)
    #     A10 = MBox.m_box_inverse(A9, mbox_dict)
    #     A11 = xor_matrix(A10, Ki1)
    #     A2 = A11

    return to_bytes(A2)


if __name__ == "__main__":
    # Lưu ý: Code này giả định SinhKhoa.py cung cấp list khóa
    # và Trabang.py cung cấp các hàm biến đổi.
    
    # Thiết lập khóa giả định cho mục đích thử nghiệm nếu không có SinhKhoa.py
    # key_list = [np.random.randint(0, 256, (3, 3), dtype=int) for _ in range(36)]
    key_list = SinhKhoa.Sinh_khoa()[3] # Lấy danh sách khóa từ hàm sinh khóa

    plaintext = "123s"
    plaintext_bytes = plaintext.encode('utf-8')
    # Chia khối (Padding 9 byte)
    blocks = [plaintext_bytes[i:i+9] for i in range(0, len(plaintext_bytes), 9)]
    
    cipher_bytes = b""
    for block in blocks:
        cipher_bytes += encrypt_block(block, key_list)
        
    plain_bytes = b""
    cipher_blocks = [cipher_bytes[i:i+9] for i in range(0, len(cipher_bytes), 9)]
    for block in cipher_blocks:
        plain_bytes += decrypt_block(block, key_list)
        
    print("Cipher bytes:", cipher_bytes)
    print("Decrypted bytes:", plain_bytes)


A = np.array([[0x01,0x02,0x03],
              [0x04,0x05,0x06],
              [0x07,0x08,0x09]])
B = MBox.m_box_transform(A, mbox_dict)
A_inv = MBox.m_box_inverse(B, mbox_dict)
print("A:", A)
print("A_inv:", A_inv)
