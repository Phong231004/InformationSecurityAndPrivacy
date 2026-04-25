import numpy as np
class ChuyenDoiDuLieu:
    # ---------- Văn bản ASCII ----------
    @staticmethod
    def van_ban_sang_ascii(van_ban):
        return [ord(c) for c in van_ban]

    @staticmethod
    def ascii_sang_van_ban(danh_sach_ascii):
        return ''.join(chr(a) for a in danh_sach_ascii)

    # ---------- ASCII  Hex ----------
    @staticmethod
    def ascii_sang_hex(danh_sach_ascii):
        return ' '.join(f"{a:02X}" for a in danh_sach_ascii)

    @staticmethod
    def hex_sang_ascii(hex_string):
        return [int(h, 16) for h in hex_string.split()]

    @staticmethod
    def hex_sang_van_ban(hex_string):
        text = ""
        # Chia thành các cặp hex
        for i in range(0, len(hex_string), 2):
            pair = hex_string[i:i+2]  # ví dụ '57'
            if len(pair) < 2:
                continue
            # Lấy ký tự thứ 2
            hex2 = pair[1]
            val = int(hex2, 16)
            if val == 0:
                continue
            # Convert sang ASCII
            text += chr(val)
        return text

    # ---------- ASCII  Nhị phân ----------
    @staticmethod
    def ascii_sang_nhi_phan(danh_sach_ascii):
        return [f"{a:08b}" for a in danh_sach_ascii]

    @staticmethod
    def nhi_phan_sang_ascii(danh_sach_nhi_phan):
        return [int(b, 2) for b in danh_sach_nhi_phan]

    @staticmethod
    def nhi_phan_sang_van_ban(danh_sach_nhi_phan):
        ds_ascii = ChuyenDoiDuLieu.nhi_phan_sang_ascii(danh_sach_nhi_phan)
        return ChuyenDoiDuLieu.ascii_sang_van_ban(ds_ascii)

    # ---------- Hex  Nhị phân ----------
    @staticmethod
    def hex_sang_nhi_phan(hex_string):
        return [f"{int(h,16):08b}" for h in hex_string.split()]

    @staticmethod
    def nhi_phan_sang_hex(danh_sach_nhi_phan):
        return ' '.join(f"{int(b,2):02X}" for b in danh_sach_nhi_phan)

    # ---------- Hex  Số ----------
    @staticmethod
    def hex_sang_so(hex_string):
        hex_string = hex_string.replace(" ", "").upper()
        return int(hex_string, 16)

    @staticmethod
    def flatten_Y_thanh_hex_string(Y):
        hex_list = []
        for ma_tran in Y:
            # Nếu là numpy array, convert về list
            if isinstance(ma_tran, np.ndarray):
                ma_tran = ma_tran.tolist()
            for hang in ma_tran:
                for item in hang:
                    # Nếu là tuple, lấy phần tử đầu
                    if isinstance(item, tuple):
                        item = item[0]
                    # Nếu là int, chuyển sang 2 ký tự hex
                    if isinstance(item, int):
                        hex_val = f"{item:02X}"
                    else:
                        hex_val = str(item)
                    hex_list.append(hex_val)
        # Nối tất cả thành 1 chuỗi
        return ''.join(hex_list)
    
    # ---------- Văn bản sang Hex ----------
    @staticmethod
    def van_ban_sang_hex(van_ban):
        return [f"{ord(c):02X}" for c in van_ban]

if __name__ == "__main__":
    vb = "Hello World!"
    print("Văn bản:", vb)
    
    # Văn bản -> ASCII -> Nhị phân
    ds_ascii = ChuyenDoiDuLieu.van_ban_sang_ascii(vb)
    ds_nhi_phan = ChuyenDoiDuLieu.ascii_sang_nhi_phan(ds_ascii)
    print("ASCII -> Nhị phân:", ds_nhi_phan)
    
    # Nhị phân -> ASCII -> Văn bản
    vb_lai = ChuyenDoiDuLieu.nhi_phan_sang_van_ban(ds_nhi_phan)
    print("Nhị phân -> Văn bản:", vb_lai)
    
    # ASCII -> Hex
    chuoi_hex = ChuyenDoiDuLieu.ascii_sang_hex(ds_ascii)
    print("ASCII -> Hex:", chuoi_hex)
    
    # Hex -> Nhị phân
    ds_nhi_phan2 = ChuyenDoiDuLieu.hex_sang_nhi_phan(chuoi_hex)
    print("Hex -> Nhị phân:", ds_nhi_phan2)
    
    # Nhị phân -> Hex
    chuoi_hex_lai = ChuyenDoiDuLieu.nhi_phan_sang_hex(ds_nhi_phan2)
    print("Nhị phân -> Hex:", chuoi_hex_lai)

    # Hex -> Số
    print("Hex 'A' -> Số:", ChuyenDoiDuLieu.hex_sang_so("A"))
    print("Hex '1F' -> Số:", ChuyenDoiDuLieu.hex_sang_so("1F"))
    print("Hex 'FF' -> Số:", ChuyenDoiDuLieu.hex_sang_so("FF"))
    print("Hex '123' -> Số:", ChuyenDoiDuLieu.hex_sang_so("123"))
