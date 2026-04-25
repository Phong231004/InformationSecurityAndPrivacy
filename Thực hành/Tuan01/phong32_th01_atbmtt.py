def is_prime(x):
  if x <= 1:
    return False
  for n in range(2, int(x**0.5)+1):
    if x % n == 0:
      return False
  return True

try:
  x = int(input("Nhap vao so nguyen can kiem tra:"))
  if is_prime(x):
    print(f"{x} la so nguyen to")
  else:
    print(f"{x} khong la so nguyen to")
except ValueError:
  print("Vui long nhap lai so nguyen hop le!!")

"""Bài 2: Tạo N số nguyên tố đầu tiên"""

def generate_n_primes(N):
  primes = []
  num = 2
  while len(primes) < N:
    if is_prime(num):
      primes.append(num)
    num +=1
  return primes

# Ví dụ
N = 100
primes = generate_n_primes(N)
print(f"{N} so nguyen to dau tien la: ")
for i in range(0,len(primes), 10):
  print(*primes[i:i+1])

"""Bài 3: Biểu diễn theo cơ số B"""

def to_base_b(a,b):
  if a == 0:
    return [0]
  digite = []
  while a>0:
    digite.append(a%b)
    a //= b
  return digite[::-1]

#Ví dụ
print(f"12 co so 2: {to_base_b(12,2)}")
print(f"8 co so 4: {to_base_b(8,4)}")
print(f"15245 co so 32: {to_base_b(15245,32)}")
print(f"748 co so 16: {to_base_b(748,16)}")

"""Bài tập 5: Nhân hai số theo cơ số B"""

def multiply_base_b(num1_dec, num2_dec, b):
  product_dec = num1_dec*num2_dec
  product_base_b = to_base_b(product_dec, b)
  return product_base_b

#Ví dụ
x = 659260
y = 2748
b = 32
print(f"Tich cua {x} va {y} trong co so {b} la: {multiply_base_b(x,y,b)}")

"""Bài 6: Thuật toán Bezout tính gcd của a và b"""

def bezout(a,b):
  if b == 0:
    return a,1,0
  else:
    d,x,y = bezout(b,a%b)
    return d, y, x - (a//b)*y

#Ví dụ
A, B = 21, 36
d, x, y = bezout(A,B)
print(f"gcd({A}, {B}) = {d}")
print(f"He so x = {x}, y = {y}")
print(f"Kiem tra: {A}*{x} + {B}*{y} = {A*x + B*y}")

"""Bài tập 7 và 8: Tính lũy thừa Modulo (Lũy thừa nhanh)"""

def power_mod(base, exp, mod):
  res = 1
  base %= mod
  while exp > 0:
    if exp%2 == 1:
      res = (res*base)%mod
    base = (base*base)%mod
    exp //=2
  return res

# Bài 07
xx = 5
p = 596
m = 1234
print(f"Bai 7: ({xx}^{b}) mod {m}) = {power_mod(xx,p,m)}")

#Bài 08
a = 5
m_exp = 596
N = 1234
print(f"Bai 8: {a}^{m_exp} mod {N} = {power_mod(a,m_exp, N)}")

"""Bài 10: Tính nghịch đảo Modulo"""

def mod_inverse(a,m):
  d,x,y = bezout(a,m)
  if d !=1:
    raise ValueError(f"Nghich dao modulo khong ton tai!!")
  return x % m

#Ví dụ
A = 28
B = 25
try:
  inverse = mod_inverse(A,B)
  print(f"Nghich dao modulo cua {A} mod {B} la: {inverse}")
  print(f"Kiem tra: {A}*{inverse} mod {B} = {(A * inverse)%B}")
except ValueError as e:
  print(e)

"""PHẦN 2: CÁC HỆ SỐ MÃ HÓA ĐỐI XỨNG
1. Reverse Cipher
"""

def encrypt (message):
  i = len(message) - 1
  translated = ''
  while i >= 0:
    translated = translated + message[i]
    i -=1
  return translated

def decrypt (translated):
  i = len(translated) - 1
  decrypted = ''
  while i >= 0:
    decrypted = decrypted + translated[i]
    i -=1
  return decrypted

# Ví dụ
message = "Chuong trinh kiem tra Cipher"
translated = encrypt(message)
print("Cipher text la: ", translated)
decrypted = decrypt(translated)
print("Plain text la: ", decrypted)

"""2. Caesar"""

def caesar_encrypt (text, shift):
  result = ""
  for char in text:
    if 'a'<= char <= 'z':
      result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
    elif 'A'<= char <= 'Z':
      result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
    else:
      result += char
  return result

def caesar_encrypt(text, shift):
  result = ""
  for char in text:
    if 'a'<= char <= 'z':
      result += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
    elif 'A'<= char <= 'Z':
      result += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
    else:
      result += char
  return result

#Ví dụ
text = "ATTACKATDAWN"
s = 3
print(f"Text: {text}")
print(f"Key: {s}")
encrypted = caesar_encrypt(text, s)
decrypted = caesar_encrypt(encrypted, s)
print(f"Cipher text la: ", encrypted)
print(f"Plain text la: ", decrypted)

"""3. Mã đổi chỗ"""

def split_len(seq, length):
  return [seq[i:i+ length] for i in range(0, len(seq), length)]

def encrypt(plaintext, key):
    plaintext = plaintext.replace(" ", "")
    order = {int(val): idx for idx, val in enumerate(key)}

    ciphertext = ''
    parts = split_len(plaintext, len(key))
    for num in sorted(order.keys()):
        col_idx = order[num]
        for part in parts:
            if col_idx < len(part):
                ciphertext += part[col_idx]

    return ciphertext

def decrypt(ciphertext, key):
  ciphertext = ciphertext.replace(" ", " ")
  order = {int(val): idx for idx, val in enumerate(key)}

  plaintext = ''
  n = int(len(ciphertext)/len(key))
  for index in sorted(order.keys()):
    for part in split_len(ciphertext, n):
      try: plaintext += part[order[index]]
      except IndexError: continue
  return plaintext

#Ví dụ
k = '12345'
c = encrypt('HELLOWORLDLOVES', k)
print(c)
print(decrypt(c,k))

"""5. Mã Vigenere"""

def vigenere_encrypt(text, key):
  encrypted_text = ""
  key_index = 0
  for char in text:
    if 'a' <= char <= 'z':
      key_char = key[key_index % len(key)].lower()
      shift = ord(key_char) - ord('a')
      encrypted_char = chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
      encrypted_text += encrypted_char
      key_index += 1
    elif 'A' <= char <= 'Z':
      key_char = key[key_index % len(key)].upper()
      shift = ord(key_char) - ord('A')
      encrypted_char = chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
      encrypted_text += encrypted_char
      key_index += 1
    else:
      encrypted_text += char
  return encrypted_text

def vigenere_decrypt(encrypted_text, key):
  decrypted_text = ""
  key_index = 0
  for char in encrypted_text:
    if 'a' <= char <= 'z':
      key_char = key[key_index % len(key)].lower()
      shift = ord(key_char) - ord('a')
      decrypted_char = chr((ord(char) - ord('a') - shift +26) % 26 + ord('a'))
      decrypted_text += decrypted_char
      key_index += 1

    elif 'A' <= char <= 'Z':
      key_char = key[key_index % len(key)].upper()
      shift = ord(key_char) - ord('A')
      decrypted_char = chr((ord(char) - ord('A') - shift+26) % 26 + ord('A'))
      decrypted_text += decrypted_char
      key_index += 1
    else:
      decrypted_text += char
  return decrypted_text

text = "THISISMYTEST"
key = "CIPHER"
encrypted_text = vigenere_encrypt(text, key)
decrypted_text = vigenere_decrypt(encrypted_text, key)

print(f"Text: {text}")
print(f"Key: {key}")
print(f"Cipher text la: {encrypted_text}")
print(f"Plain text la: {decrypted_text}")

"""Bài 1 - áp dụng mã Vigenere"""

M = 6
K = "CIPHER"

#Câu a
P = "THIS IS MY TEST"
encrypted_text = vigenere_encrypt(P,K)
print(f"Text: {P}")
print(f"Key: {K}")
print(f"Khóa mã: {encrypted_text}")

#Câu b
M = "EICJIC RTPUI IGBGLEK CB DUGV"
decrypted_text = vigenere_decrypt(M,K)
print(f"C_Text: {M}")
print(f"Key: {K}")
print(f"Chuoi gia ma: {decrypted_text}")

"""Bài tập 2 - Áp dụng Mã Vigenere"""

def char_to_num(c):
    return ord(c) - ord('A')
def num_to_char(n):
    return chr(n + ord('A'))
M = 6
P = "THIS IS MY TEST"
C = "LLKJML ECVVWM"
P_nospace = "".join([ch for ch in P if ch.isalpha()]).upper()
C_nospace = "".join([ch for ch in C if ch.isalpha()]).upper()

print("Bản rõ (P):", P_nospace)
print("Bản mã (C):", C_nospace)
print("-"*50)
key_nums = [None] * M

for i in range(len(P_nospace)):
    p_num = char_to_num(P_nospace[i])
    c_num = char_to_num(C_nospace[i])
    k = (c_num - p_num) % 26
    pos = i % M

    print(f"Vị trí {i}: P='{P_nospace[i]}'({p_num}), "
          f"C='{C_nospace[i]}'({c_num}) -> K={k}('{num_to_char(k)}') "
          f"-> gán vào key[{pos}]")

    if key_nums[pos] is None:
        key_nums[pos] = k
    else:
        if key_nums[pos] != k:
            print(f"Mâu thuẫn tại vị trí {pos}")
key = "".join(num_to_char(k) for k in key_nums)
print("\nKhóa tìm được là:", key)
encrypted = vigenere_encrypt(P, key)
print("Bản mã hóa lại P bằng khóa:", encrypted)
print("So sánh với C:", C)

#Câu b
C_new = "KLGZWT OMBRVW"
print(f"Key: {key}")
print(f"Khoa ma: {C_new}")
decrypted_text = vigenere_decrypt(C_new,key)
print(f"Chuoi gia ma: {decrypted_text}")

"""6. Hệ mã Affine"""

def affine_encrypt ( text , a , b ) :
  if bezout (a , 26) [0] != 1:
    raise ValueError ("a va 26 phai la so nguyen to cung nhau .")
  result = ""
  for char in text :
    if 'a' <= char <= 'z':
      result += chr ((( a * (ord ( char ) - ord('a') ) + b ) % 26) + ord('a') )
    elif 'A' <= char <= 'Z':
      result += chr ((( a * (ord ( char ) - ord('A') ) + b ) % 26) + ord('A') )
    else :
      result += char
  return result

def affine_decrypt ( ciphertext , a , b ) :
  if bezout(a , 26) [0] != 1:
    raise ValueError ("a va 26 phai la so nguyen to cung nhau .")
  a_inv = mod_inverse(a , 26)
  result = ""
  for char in ciphertext :
    if 'a' <= char <= 'z':
      result += chr (( a_inv * (ord ( char ) - ord('a') - b ) % 26) + ord('a') )
    elif 'A' <= char <= 'Z':
      result += chr (( a_inv * (ord ( char ) - ord('A') - b ) % 26) + ord('A') )
    else :
      result += char
  return result

#Ví dụ
text = "AFFINECIPHER"
a = 5
b = 8
try :
  encrypted = affine_encrypt ( text , a , b )
  decrypted = affine_decrypt ( encrypted , a , b )
  print ( f"Ban ro: { text }")
  print ( f"Khoa a = {a} , b = {b}")
  print ( f"Ban ma: { encrypted }")
  print ( f"Giai ma: { decrypted }")
except ValueError as e :
  print ( e )