import sys

def hex_to_poly_powers(hex_str: str) -> list[int]:
    try:
        num = int(hex_str, 16)
    except ValueError:
        print(f"Lỗi: Chuỗi hex không hợp lệ '{hex_str}'", file=sys.stderr)
        return []
        
    powers = []
    for i in range(8):
        if (num >> i) & 1:
            powers.append(i)
    return powers[::-1]

def multiply_polys_with_coeffs(p1_powers: list[int], p2_powers: list[int]) -> dict[int, int]:
    product_coeffs = {}
    for i in p1_powers:
        for j in p2_powers:
            power = i + j
            product_coeffs[power] = product_coeffs.get(power, 0) + 1
    return product_coeffs

def reduce_poly_odd_coeffs(product_coeffs: dict[int, int]) -> list[int]:
    odd_coeff_powers = []
    for power, coeff in product_coeffs.items():
        if coeff % 2 != 0:
            odd_coeff_powers.append(power)
    odd_coeff_powers.sort(reverse=True)
    return odd_coeff_powers

def poly_to_int(powers: list[int]) -> int:
    num = 0
    for p in powers:
        num |= (1 << p)
    return num

def int_to_poly_powers(num: int) -> list[int]:
    powers = []
    i = 0
    while num > 0:
        if (num & 1):
            powers.append(i)
        num >>= 1
        i += 1
    return powers[::-1]

def poly_long_division_mod2(dividend_powers: list[int], divisor_powers: list[int]) -> list[int]:
    divisor_val = poly_to_int(divisor_powers)
    dividend_val = poly_to_int(dividend_powers)
    
    if not divisor_powers:
        raise ValueError("Đa thức chia không thể rỗng")
        
    divisor_degree = divisor_powers[0]
    
    while True:
        try:
            dividend_degree = int.bit_length(dividend_val) - 1
        except ValueError: 
            dividend_degree = 0

        if dividend_degree < divisor_degree:
            break 
        shift = dividend_degree - divisor_degree
        shifted_divisor = divisor_val << shift
        dividend_val = dividend_val ^ shifted_divisor
    remainder_powers = int_to_poly_powers(dividend_val)
    return remainder_powers

def poly_powers_to_hex(powers: list[int]) -> str:
    num = 0
    for p in powers:
        if p < 8: 
            num |= (1 << p)
    return f"{num:02X}"

def M_box(hex_input):

    if len(hex_input) != 4:
        raise ValueError("M_box: Input phải là 4 ký tự hex")
    
    hex_input = hex_input.upper()
    left, right = hex_input[:2], hex_input[2:]
    
    # Bước 1: Hex → Polynomial (mũ)
    def hex_to_poly(h):
        bits = bin(int(h, 16))[2:].zfill(8)
        return [i for i, b in enumerate(reversed(bits)) if b == '1']
    
    p1 = hex_to_poly(left)
    p2 = hex_to_poly(right)
    
    # Bước 2: Nhân đa thức (hệ số nguyên)
    from collections import defaultdict
    coeff = defaultdict(int)
    for d1 in p1:
        for d2 in p2:
            coeff[d1 + d2] += 1
    
    # Bước 3: Loại hệ số chẵn → GF(2)
    gf2_poly = [deg for deg, c in coeff.items() if c % 2 == 1]
    
    # Bước 4: Chia dư cho m(x) = x^8 + x^4 + x^3 + x + 1
    mod_poly = [8, 4, 3, 1, 0]
    dividend = sorted(gf2_poly, reverse=True)
    divisor = sorted(mod_poly, reverse=True)
    
    while dividend and dividend[0] >= divisor[0]:
        lead_diff = dividend[0] - divisor[0]
        for d in divisor:
            deg = d + lead_diff
            if deg in dividend:
                dividend.remove(deg)
            else:
                dividend.append(deg)
        dividend = sorted(dividend, reverse=True)
    
    # Bước 5: Chuyển về hex (8 bit)
    bits = ['0'] * 8
    for d in dividend:
        if d < 8:
            bits[7 - d] = '1'
    return hex(int(''.join(bits), 2))[2:].upper().zfill(2)
def M_box_inv(hex_output):
    from collections import defaultdict

    def M_box(h):
        if len(h) != 4: raise ValueError("Input phải 4 hex")
        h = h.upper(); l, r = h[:2], h[2:]
        def poly(x):
            return [i for i, b in enumerate(bin(int(x,16))[2:].zfill(8)[::-1]) if b=='1']
        p1, p2 = poly(l), poly(r)
        c = defaultdict(int)
        for a in p1:
            for b in p2:
                c[a + b] += 1
        poly_gf2 = [k for k,v in c.items() if v%2]
        mod = [8,4,3,1,0]
        d = sorted(poly_gf2, reverse=True)
        while d and d[0] >= mod[0]:
            ld = d[0] - mod[0]
            for m in mod:
                deg = m + ld
                if deg in d: d.remove(deg)
                else: d.append(deg)
            d = sorted(d, reverse=True)
        b = ['0']*8
        for x in d:
            if x < 8: b[x] = '1'
        return hex(int(''.join(b),2))[2:].upper().zfill(2)

    hex_output = hex_output.upper()
    if len(hex_output) != 2: raise ValueError("Output phải 2 hex")
    for i in range(0x10000):
        h = f"{i:04X}"
        if M_box(h) == hex_output:
            return h
    raise ValueError("Không tìm thấy")
# --- MAIN: Kiểm tra với các ví dụ từ bài báo ---
if __name__ == "__main__":
    print("Thực thi Giải thuật 2: MEA M-box...")
    
    examples = {
        "2ACF": "2F",
        "021E": "3C",
        "111F": "F4",
        "0915": "BD",
        "192E": "93",
        "965E": "9C",
        "010A": "0A",
        "025A": "B4",
        "01F4": "F4",
        "2ACF": "2F"
    }
    
    all_match = True
    for test_input, expected_output in examples.items():
        try:
            result = M_box(test_input)
            match = (result == expected_output)
            print(f"M-Box({test_input}) = {result} (Bài báo: {expected_output}) -> {'ĐÚNG' if match else 'SAI'}")
            if not match:
                all_match = False
        except Exception as e:
            print(f"Lỗi khi xử lý M-Box({test_input}): {e}")
            all_match = False

    print("\n--- Phân tích kết quả ---")
    if all_match:
        print("Tất cả ví dụ đều khớp! Implement M-box có vẻ chính xác.")
    else:
        print("Lưu ý: Một số kết quả không khớp với bảng của bài báo.")

    examples = {
        "2F": "2ACF",
        "3C": "021E"
    }   
    for test_input, expected_output in examples.items():
        try:
            result = M_box_inv(test_input)
            match = (result == expected_output)
            print(f"M-Box({test_input}) = {result} (Bài báo: {expected_output}) -> {'ĐÚNG' if match else 'SAI'}")
            if not match:
                all_match = False
        except Exception as e:
            print(f"Lỗi khi xử lý M-Box({test_input}): {e}")
            all_match = False

    print("\n--- Phân tích kết quả ---")
    if all_match:
        print("Tất cả ví dụ đều khớp! Implement M-box có vẻ chính xác.")
    else:
        print("Lưu ý: Một số kết quả không khớp với bảng của bài báo.")
