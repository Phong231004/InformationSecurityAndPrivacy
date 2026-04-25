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
# Dùng trực tiếp
print(M_box("2ACF"))  
print(M_box("021E"))  
print(M_box("111F"))  
print(M_box("4C5C"))  
print(M_box("965E")) 
print(M_box("111F"))
# Dùng trong vòng lặp
# inputs = ["2ACF", "021E", "111F", "0915", "192E"]
# for x in inputs:
#     print(f"M_box({x}) = {M_box(x)}")