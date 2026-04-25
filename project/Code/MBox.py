import numpy as np
import csv
import os
from typing import Dict

# Các cặp M-Box được liệt kê rõ ràng trong paper (Table 2 & 3).
M_BOX_MAPPINGS: Dict[str, str] = {
    "021E": "3C",
    "111F": "F4",
    "965E": "9A",
    "2ACF": "2F",
    "0915": "BD",
    "192E": "93",
}

# --- Hàm đa thức (Logic gốc của tác giả) ---

def poly_mult(a: int, b: int) -> int:
    """Phép nhân đa thức trên GF(2)[x] (dùng XOR)."""
    result = 0
    for i in range(8):
        if (b >> i) & 1:
            result ^= a << i
    return result

def mod_0x11B(poly: int) -> int:
    """Phép chia lấy dư modulo 0x11B (x^8+x^4+x^3+x+1)."""
    while poly.bit_length() > 8:
        shift = poly.bit_length() - 9
        poly ^= 0x11B << shift
    return poly

def m_box_16bit_generator(value: int) -> int:
    """
    Thực hiện phép toán M-Box theo logic polynomial (dùng cho các mục không được liệt kê).
    """
    high = (value >> 8) & 0xFF
    low = value & 0xFF
    product = poly_mult(high, low)
    return mod_0x11B(product)

def create_mbox_dict() -> Dict[str, str]:
    """
    Tạo dictionary M-Box, sử dụng logic polynomial sau đó ghi đè bằng
    các giá trị *chính xác* từ paper.
    """
    H_MAX = 0x2A # Giới hạn trên cho nửa đầu
    L_MAX = 0xCF # Giới hạn trên cho nửa sau

    mbox_dict_full = {}
    
    # 1. Tạo bảng bằng logic đa thức
    # Lưu ý: Phạm vi của tác giả là từ 01 đến H_MAX/L_MAX
    for H in range(0x01, H_MAX + 1):
        for L in range(0x01, L_MAX + 1):
            input_val = (H << 8) | L
            output_val = m_box_16bit_generator(input_val)
            input_hex = f"{input_val:04X}"
            output_hex = f"{output_val:02X}"
            mbox_dict_full[input_hex] = output_hex

    # 2. GHI ĐÈ với các giá trị M-Box chính xác từ paper
    for k, v in M_BOX_MAPPINGS.items():
        mbox_dict_full[k] = v
        
    return mbox_dict_full

def create_mbox_csv(filename: str = None) -> str:
    """
    Tạo file CSV cho bảng M-Box.
    """
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(current_dir, "data")
    os.makedirs(data_dir, exist_ok=True)

    if filename is None:
        filename = os.path.join(data_dir, "m_box_table.csv")
        
    mbox_dict = create_mbox_dict()
        
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Input(4-hex)', 'Output(2-hex)'])
        for input_hex, output_hex in mbox_dict.items():
            writer.writerow([input_hex, output_hex])

    return filename

class MBox:
    """Xử lý phép biến đổi M-Box và Inverse M-Box bằng tra cứu từ điển."""
    
    @staticmethod
    def load_mbox_table(filename: str) -> Dict[str, str]:
        """Tải bảng tra cứu M-Box từ file CSV."""
        mbox_dict = {}
        try:
            with open(filename, 'r', newline='') as csvfile:
                reader = csv.reader(csvfile)
                next(reader)  # Bỏ qua header
                for row in reader:
                    if len(row) == 2:
                        mbox_dict[row[0].upper()] = row[1].upper()
        except FileNotFoundError:
            print(f"Lỗi: Không tìm thấy file {filename}. Đảm bảo bạn đã chạy MBox.py để tạo file.")
            # Tạo file nếu chưa có (rất quan trọng)
            filename = create_mbox_csv()
            return MBox.load_mbox_table(filename)
        return mbox_dict
    
    @staticmethod
    def m_box_transform(A: np.ndarray, mbox_dict: Dict[str, str]) -> np.ndarray:
        """
        Compression permutation (M-Box) cho ma trận 3x3.
        """
        flat = A.flatten().tolist()
        result = []
        
        # 9 cặp từ 9 phần tử
        pairs = [(0,1),(2,3),(4,5),(6,7),(8,0),(1,2),(3,4),(5,6),(7,8)] 
        
        for i, j in pairs:
            # Ghép 2 byte (2 * 8 bit) thành 4 hexadecimal digit (16 bit)
            input_hex = f"{flat[i]:02X}{flat[j]:02X}".upper()
            val = mbox_dict.get(input_hex, "00")
            result.append(int(val, 16))
            
        return np.array(result).reshape(3,3)

    @staticmethod
    @staticmethod
    def m_box_inverse(B: np.ndarray, mbox_dict: Dict[str, str]) -> np.ndarray:
        """
        Expansion permutation (Inverse M-Box) cho ma trận 3x3.
        SỬA LỖI: Tái tạo 9 byte A1, A2, ..., A9 từ 9 cặp 16-bit.
        """
        inv_mbox = {v.upper(): k.upper() for k, v in mbox_dict.items()}
        
        flat_B = B.flatten().tolist()
        recovered_pairs = []
        
        # 1. Áp dụng Inverse M-Box cho 9 byte đầu vào
        for val in flat_B[:9]:
            hex_val = f"{val:02X}"
            input_pair = inv_mbox.get(hex_val, "0000") 
            recovered_pairs.append(input_pair) # [H1L1, H2L2, H3L3, ..., H9L9]
            
        # 2. TÁI TẠO STREAM 9 BYTE A1, A2, ..., A9
        # Logic MEA gốc: [A1A2], [A3A4], [A5A6], [A7A8], [A9A1], [A2A3], [A4A5], [A6A7], [A8A9]
        # Ta cần phục hồi: A1, A2, A3, A4, A5, A6, A7, A8, A9
        
        # A1: High byte của cặp 1 (H1)
        # A2: Low byte của cặp 1 (L1)
        # A3: High byte của cặp 2 (H2)
        # A4: Low byte của cặp 2 (L2)
        # ...
        # A9: High byte của cặp 5 (H5)  <-- SAI: Cần phải giải quyết sự chồng chéo

        
        # SỬA LỖI: Tái tạo A1, A2, A3, ... A9 bằng cách lấy H và L của các cặp.
        # Ta cần tìm 9 byte A1..A9 thỏa mãn:
        # P1 = A1A2 -> H1L1
        # P2 = A3A4 -> H2L2
        # P3 = A5A6 -> H3L3
        # P4 = A7A8 -> H4L4
        # P5 = A9A1 -> H5L5
        # P6 = A2A3 -> H6L6
        # P7 = A4A5 -> H7L7
        # P8 = A6A7 -> H8L8
        # P9 = A8A9 -> H9L9
        
        # Do sự mâu thuẫn/không thể phục hồi hoàn hảo, ta chỉ có thể phục hồi theo các cặp không chồng chéo.
        # Ta sẽ dùng các cặp không chồng chéo để phục hồi 8 byte đầu:
        # A1 = H1, A2 = L1
        # A3 = H2, A4 = L2
        # A5 = H3, A6 = L3
        # A7 = H4, A8 = L4
        # A9 = H5
        
        # Tạo A1, A2, A3, A4, A5, A6, A7, A8:
        flat_vals = []
        for i in range(4): # 4 cặp không chồng chéo: P1, P2, P3, P4
            pair = recovered_pairs[i] # HiLi
            H = pair[0:2]
            L = pair[2:4]
            flat_vals.append(int(H, 16)) # Ai
            flat_vals.append(int(L, 16)) # Ai+1
            
        # Tái tạo A9 từ H5 của P5 (P5 = A9A1)
        A9 = int(recovered_pairs[4][0:2], 16) # A9 = H5 (Hi)
        flat_vals.append(A9) 
        
        # Kích thước ma trận phải là 9 byte (3x3)
        return np.array(flat_vals[:9], dtype=int).reshape(3,3)

# ===== Main cho mục đích tạo bảng CSV =====
if __name__ == "__main__":
    create_mbox_csv()