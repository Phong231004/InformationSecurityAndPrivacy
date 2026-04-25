# from TachDuLieuThanhModun import MaTranHex
from HoanViDau import HoanViDau
from SinhKhoa import SinhKhoa


# [p,g,S,ds35_matran_K,p1,B,K]
Key = SinhKhoa.Sinh_khoa()
S_inv = SinhKhoa.mod_matrix_inverse(Key[2], Key[0])
p = Key[0]
g = Key[1]
S = Key[2]

van_ban = "ABC1234"
print(van_ban)
blocks_X,_ = HoanViDau.text_to_byte_matrices(van_ban)
Ys = HoanViDau.encrypt_blocks_byte_mode(blocks_X, S, g, p)
for i, Y in enumerate(Ys):
    print(f"\nY[{i}] =\n", Y)

# # danh_sach_ma_tran = MaTranHex.van_ban_dai_sang_ma_tran(vb)


# # for idx, ma_tran in enumerate(danh_sach_ma_tran):
# #     print(f"Ma trận {idx+1}:")
# #     MaTranHex.hien_thi_ma_tran(ma_tran)



