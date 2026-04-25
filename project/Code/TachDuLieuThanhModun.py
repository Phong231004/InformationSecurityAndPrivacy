import numpy as np
class MaTranHex:
    @staticmethod
    def van_ban_dai_sang_ma_tran(van_ban):
        ma_tran_list = []
        for i in range(0, len(van_ban), 9):
            khong_bo = van_ban[i:i+9]
            if len(khong_bo) < 9:
                khong_bo += '\0' * (9 - len(khong_bo))
            ma_tran = MaTranHex.van_ban_sang_ma_tran_3x3(khong_bo)
            ma_tran_list.append(ma_tran)
        return ma_tran_list

    @staticmethod
    def van_ban_sang_ma_tran_3x3(van_ban):
        if len(van_ban) != 9:
            raise ValueError("Khối văn bản phải đúng 9 ký tự")
        ds_hex = [f"{ord(c):02X}" if c != '\0' else '00' for c in van_ban]
        
        ma_tran = []
        idx = 0
        for i in range(3):
            hang = []
            for j in range(3):
                hang.append(ds_hex[idx])
                idx += 1
            ma_tran.append(hang)
        return ma_tran

    @staticmethod
    def hien_thi_ma_tran(ma_tran):
        for hang in ma_tran:
            print(' '.join(hang))
        print()
    
    @staticmethod
    def ma_tran_sang_van_ban(ma_tran):
        """Chuyển ma trận hex 3x3 (list hoặc numpy array) về văn bản gốc"""
        van_ban = ""
        # Nếu là numpy array, convert sang list
        if isinstance(ma_tran, np.ndarray):
            ma_tran = ma_tran.tolist()
        
        for hang in ma_tran:
            for hex_val in hang:
                # Nếu là numpy scalar, convert sang Python int/string
                if isinstance(hex_val, np.generic):
                    hex_val = str(hex_val)
                if hex_val == '00':
                    continue  # bỏ ký tự padding
                van_ban += chr(int(hex_val, 16))
        return van_ban

van_ban = "HelloWorld!"
ma_tran_list = MaTranHex.van_ban_dai_sang_ma_tran(van_ban)

for ma_tran in ma_tran_list:
    MaTranHex.hien_thi_ma_tran(ma_tran)
for ma_tran in ma_tran_list:
    text = MaTranHex.ma_tran_sang_van_ban(ma_tran)
    print(text)