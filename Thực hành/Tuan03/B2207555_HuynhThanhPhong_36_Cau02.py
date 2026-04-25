# Họ và tên: Huỳnh Thanh Phong
# STT: 36
# MSSV: B2207555
# Học phần: AT&BMTT HKI25-26

import random
from math import gcd

def la_so_nguyen_to(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def sinh_so_nguyen_to(nho=10000, lon=300000):
    while True:
        p = random.randint(nho, lon)
        if la_so_nguyen_to(p):
            return p

def euclid_mo_rong_co_buoc(a, b):
    a0, b0 = a, b
    buoc = []
    while b != 0:
        q = a // b
        r = a % b
        buoc.append((a, b, q, r))
        a, b = b, r
    gcd_val = a
    x_prev, y_prev = 1, 0   
    x_curr, y_curr = 0, 1   
    buoc_back = [("init", a0, b0, x_prev, y_prev, x_curr, y_curr)]
    for (A, B, Q, R) in buoc:
        x_next = x_prev - Q * x_curr
        y_next = y_prev - Q * y_curr
        buoc_back.append((Q, A, B, R, x_next, y_next))
        x_prev, y_prev, x_curr, y_curr = x_curr, y_curr, x_next, y_next
    x_final, y_final = x_curr, y_curr
    return gcd_val, x_final, y_final, buoc, buoc_back

def tim_nghich_dao_mod_co_buoc(e, phi):
    gcd_val, x, y, buoc, buoc_back = euclid_mo_rong_co_buoc(e, phi)
    if gcd_val != 1:
        return None, buoc, buoc_back
    d = x % phi
    return d, buoc, buoc_back

def sinh_khoa_chi_tiet(p_cho_san=None, q_cho_san=None, e_cho_san=None):
    print("QUÁ TRÌNH SINH KHÓA RSA")
    if p_cho_san is not None and q_cho_san is not None:
        p = p_cho_san
        q = q_cho_san
    else:
        p = sinh_so_nguyen_to()
        q = sinh_so_nguyen_to()
        while p == q:
            q = sinh_so_nguyen_to()

    print("BƯỚC 1: CHỌN 2 SỐ NGUYÊN TỐ p, q")
    print("p =", p)
    print("q =", q)
    print()
    n = p * q
    print("BƯỚC 2: TÍNH n = p * q")
    print(f"n = {p} * {q} = {n}")
    print()
    phi = (p - 1) * (q - 1)
    print("BƯỚC 3: TÍNH phi(n) = (p-1)*(q-1)")
    print(f"phi(n) = ({p}-1) * ({q}-1) = {phi}")
    print()
    print("BƯỚC 4: CHỌN e sao cho 1 < e < phi(n) và gcd(e, phi(n)) = 1")
    if e_cho_san is not None:
        e = e_cho_san
        print("Sử dụng e đã cho sẵn:", e)
        if not (1 < e < phi):
            print("LỖI: e không nằm trong khoảng (1, phi). Sẽ chọn e ngẫu nhiên thay thế.")
            e = None
        elif gcd(e, phi) != 1:
            print("LỖI: gcd(e, phi) ≠ 1. e không hợp lệ. Sẽ chọn e ngẫu nhiên thay thế.")
            e = None
    else:
        e = None

    if e is None:
        e = random.randrange(2, phi)
        while gcd(e, phi) != 1:
            e = random.randrange(2, phi)
        print("Chọn ngẫu nhiên e hợp lệ:", e)
    else:
        print("Kiểm tra gcd(e, phi): gcd(", e, ",", phi, ") =", gcd(e, phi))

    print()
    print("BƯỚC 5: TÍNH d (nghịch đảo của e theo modulo phi) bằng thuật toán Euclid mở rộng")
    d, buoc, buoc_back = tim_nghich_dao_mod_co_buoc(e, phi)
    if d is None:
        print("Không tồn tại nghịch đảo modular (gcd != 1). Kết thúc.")
        return None
    print("Các bước chia (a = q*b + r):")
    for (A, B, Q, R) in buoc:
        print(f"{A} = {Q} * {B} + {R}")
    print("Các bước tính nghịch đảo (back-substitution):")
    for idx, entry in enumerate(buoc_back):
        if entry[0] == "init":
            _, A0, B0, x_p, y_p, x_c, y_c = entry
            print(f"init: cho a0={A0}, b0={B0}")
            print(f"   x_prev={x_p}, y_prev={y_p}  (ứng với a0)")
            print(f"   x_curr={x_c}, y_curr={y_c}  (ứng với b0)")
        else:
            Q, A, B, R, x_n, y_n = entry
            print(f"Q={Q} : khi chia {A} = {Q}*{B} + {R} => x_next={x_n}, y_next={y_n}")
    print()
    print("KẾT LUẬN: gcd(e, phi) = 1, d (nghịch đảo của e mod phi) = x mod phi")
    print(f"d = {d}")
    print()
    print("Khóa công khai (e, n) =", (e, n))
    print("Khóa cá nhân  (d, n) =", (d, n))
    print()

    return p, q, n, phi, e, d

def ma_hoa_va_in_chi_tiet(thong_diep, e, n):
    print("MÃ HÓA VĂN BẢN - TỪ KÝ TỰ SANG SỐ:")
    danh_sach = []
    for i, ch in enumerate(thong_diep):
        m = ord(ch)
        c = pow(m, e, n)
        print(f"ký tự[{i}] '{ch}' => m = {m} => c = m^e mod n = {c}")
        danh_sach.append(c)
    print("Danh sách bản mã (dạng số):")
    print(danh_sach)
    print()
    return danh_sach

def giai_ma_va_in_chi_tiet(danh_sach, d, n):
    print("GIẢI MÃ - TỪ SỐ VỀ KÝ TỰ:")
    thong_diep = ''
    for i, c in enumerate(danh_sach):
        m = pow(c, d, n)
        try:
            ch = chr(m)
        except:
            ch = '?'
        print(f"bản mã[{i}] = {c} => m = c^d mod n = {m} => ký tự '{ch}'")
        thong_diep += ch
    print("Văn bản giải mã:", thong_diep)
    return thong_diep

import random
from math import gcd

def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def sinh_so_nguyen_to():
    while True:
        so = random.randint(1000, 9999)
        if la_so_nguyen_to(so):
            return so
        
def nghich_dao_mod(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def sinh_khoa_chi_tiet(p_cho_san=None, q_cho_san=None, e_cho_san=None):
    print("QUÁ TRÌNH SINH KHÓA RSA\n")
    p = p_cho_san if p_cho_san else sinh_so_nguyen_to()
    q = q_cho_san if q_cho_san else sinh_so_nguyen_to()
    while p == q:
        q = sinh_so_nguyen_to()
    print(f"Bước 1: Chọn hai số nguyên tố lớn\n => p = {p}\n => q = {q}\n")
    n = p * q
    print(f"Bước 2: Tính n = p × q = {n}\n")
    phi = (p - 1) * (q - 1)
    print(f"Bước 3: Tính phi(n) = (p-1)(q-1) = {phi}\n")
    e = e_cho_san if e_cho_san else random.randrange(2, phi)
    while gcd(e, phi) != 1:
        e = random.randrange(2, phi)
    print(f"Bước 4: Chọn e sao cho gcd(e, phi(n)) = 1\n => e = {e}\n")
    d = nghich_dao_mod(e, phi)
    print(f"Bước 5: Tính d = e^(-1) mod phi(n)\n => d = {d}\n")
    print("Khóa công khai (Public key): (e, n) =", (e, n))
    print("Khóa bí mật (Private key): (d, n) =", (d, n))
    return p, q, n, phi, e, d

def ma_hoa_va_in_chi_tiet(thong_diep, e, n):
    print("QUÁ TRÌNH MÃ HÓA")
    ban_ma = []
    for ky_tu in thong_diep:
        so = ord(ky_tu)
        ma_hoa = pow(so, e, n)
        ban_ma.append(ma_hoa)
        print(f"Ký tự '{ky_tu}' => ASCII {so} => mã hóa: {so}^{e} mod {n} = {ma_hoa}")
    print("Bản mã:", ban_ma)
    return ban_ma

def giai_ma_va_in_chi_tiet(ban_ma, d, n):
    print("QUÁ TRÌNH GIẢI MÃ")
    ban_goc = ""
    for ma in ban_ma:
        giai_ma = pow(ma, d, n)
        ky_tu = chr(giai_ma)
        ban_goc += ky_tu
        print(f"Mã {ma} => giải mã: {ma}^{d} mod {n} = {giai_ma} => ký tự: '{ky_tu}'")
    print("Văn bản sau giải mã:", ban_goc)
    return ban_goc

if __name__ == "__main__":
    p, q, n, phi, e, d = sinh_khoa_chi_tiet()
    thong_diep_mau = input("Nhập thông điệp cần mã hóa: ")
    ban_ma = ma_hoa_va_in_chi_tiet(thong_diep_mau, e, n)
    ban_goc = giai_ma_va_in_chi_tiet(ban_ma, d, n)
    print("KIỂM TRA KẾT QUẢ")
    print("Văn bản gốc:     ", thong_diep_mau)
    print("Văn bản giải mã: ", ban_goc)
    print("Kết luận:", "Đúng" if ban_goc == thong_diep_mau else "Sai")
