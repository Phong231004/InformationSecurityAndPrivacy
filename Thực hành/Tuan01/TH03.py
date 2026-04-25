#Họ và tên: Huỳnh Thanh Phong
#MSSV: B2207555
#STT: 32
#Học phần: An toàn và bảo mật thông tin 25-26


#Em có thêm phần sinh khóa tự động và giải mã
from tkinter import *
from tkinter import messagebox
from math import gcd
import random
def bezout(a,b):
  if b == 0:
    return a,1,0
  else:
    d,x,y = bezout(b,a%b)
    return d, y, x - (a//b)*y
def mod_inverse(a,m):
  d,x,y = bezout(a,m)
  if d !=1:
    raise ValueError(f"Nghich dao modulo khong ton tai!!")
  return x % m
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
def valid_a_values():
    return [a for a in range(1, 26) if gcd(a, 26) == 1]


def brute_force_find(ciphertext, needle):
    matches = []
    needle_lower = needle.lower()
    for a in valid_a_values():
        for b in range(26):
            try:
                dec = affine_decrypt(ciphertext, a, b)
            except ValueError:
                continue
            if needle_lower in dec.lower():
                matches.append((a, b, dec))
    return matches
window = Tk()
window.title("Demo Affine (AT & BMTT)")
window.geometry("820x540")

KEYA1lb = Label(window, text="KEY A", font=("Arial", 12))
KEYA1lb.grid(column=0, row=0, padx=6, pady=6, sticky=W)
KEYA1 = Entry(window, width=8)
KEYA1.grid(column=1, row=0, padx=6, pady=6, sticky=W)

KEYB1lb = Label(window, text="KEY B", font=("Arial", 12))
KEYB1lb.grid(column=0, row=1, padx=6, pady=6, sticky=W)
KEYB1 = Entry(window, width=8)
KEYB1.grid(column=1, row=1, padx=6, pady=6, sticky=W)


def generate_random_key():
    a = random.choice(valid_a_values())
    b = random.randrange(0, 26)
    KEYA1.delete(0, END); KEYA1.insert(0, str(a))
    KEYB1.delete(0, END); KEYB1.insert(0, str(b))
    messagebox.showinfo("Random key", f"Random key generated:\na = {a}\nb = {b}")

rand_btn = Button(window, text="Sinh khóa ngẫu nhiên", command=generate_random_key)
rand_btn.grid(column=2, row=0, rowspan=2, padx=6, pady=6)

plaintxtlb = Label(window, text="PLAIN TEXT", font=("Arial", 12))
plaintxtlb.grid(column=0, row=2, padx=6, pady=6, sticky=W)
plaintxt = Entry(window, width=50)
plaintxt.grid(column=1, row=2, columnspan=4, padx=6, pady=6, sticky=W)

cipherlb = Label(window, text="CIPHER TEXT", font=("Arial", 12))
cipherlb.grid(column=0, row=3, padx=6, pady=6, sticky=W)
ciphertxt = Entry(window, width=50)
ciphertxt.grid(column=1, row=3, columnspan=4, padx=6, pady=6, sticky=W)

decryptlb = Label(window, text="DECRYPTED TEXT", font=("Arial", 12))
decryptlb.grid(column=0, row=4, padx=6, pady=6, sticky=W)
decrypttxt = Entry(window, width=50)
decrypttxt.grid(column=1, row=4, columnspan=4, padx=6, pady=6, sticky=W)


def encrypt_action():
    text = plaintxt.get()
    try:
        a = int(KEYA1.get()); b = int(KEYB1.get())
    except Exception:
        messagebox.showerror("Lỗi", "KEY A và KEY B phải là số nguyên.")
        return
    if gcd(a, 26) != 1:
        messagebox.showerror("Lỗi", f"KEY A = {a} không hợp lệ (gcd(a,26) != 1).")
        return
    cipher = affine_encrypt(text, a, b)
    ciphertxt.delete(0, END); ciphertxt.insert(0, cipher)


def decrypt_action():
    text = ciphertxt.get()
    try:
        a = int(KEYA1.get()); b = int(KEYB1.get())
    except Exception:
        messagebox.showerror("Lỗi", "KEY A và KEY B phải là số nguyên.")
        return
    try:
        plain = affine_decrypt(text, a, b)
    except ValueError as e:
        messagebox.showerror("Lỗi", str(e))
        return
    decrypttxt.delete(0, END); decrypttxt.insert(0, plain)

AFbtn = Button(window, text="Mã Hóa", width=12, command=encrypt_action)
AFbtn.grid(column=5, row=2, padx=6, pady=6)

DEAFbtn = Button(window, text="Giải Mã (đã biết key)", width=18, command=decrypt_action)
DEAFbtn.grid(column=5, row=3, padx=6, pady=6)
bf_frame = LabelFrame(window, text="Brute-force: tìm PLAIN & KEY (nếu không biết key)", padx=6, pady=6)
bf_frame.grid(column=0, row=6, columnspan=6, padx=10, pady=12, sticky=W+E)

bf_cipher_lb = Label(bf_frame, text="Ciphertext", font=("Arial", 11))
bf_cipher_lb.grid(column=0, row=0, sticky=W, padx=4, pady=4)
bf_cipher_entry = Entry(bf_frame, width=40)
bf_cipher_entry.grid(column=1, row=0, padx=4, pady=4, columnspan=3)
bf_needle_lb = Label(bf_frame, text="Key", font=("Arial", 11))
bf_needle_lb.grid(column=0, row=1, sticky=W, padx=4, pady=4)
bf_needle_entry = Entry(bf_frame, width=25)
bf_needle_entry.grid(column=1, row=1, padx=4, pady=4, sticky=W)

bf_result_txt = Text(bf_frame, height=12, width=92)
bf_result_txt.grid(column=0, row=3, columnspan=4, padx=4, pady=6)

def brute_force_decrypt_full():
    ciphertext = bf_cipher_entry.get().strip()
    if not ciphertext:
        messagebox.showerror("Lỗi", "Vui lòng nhập ciphertext để brute-force.")
        return
    needle = bf_needle_entry.get().strip().lower()
    bf_result_txt.delete(1.0, END)
    bf_result_txt.insert(END, f"Brute-forcing ciphertext: {ciphertext}\n")
    if needle:
        bf_result_txt.insert(END, f"Filtering results containing: '{needle}'\n\n")
    else:
        bf_result_txt.insert(END, "\n")

    seen = set()
    found = []
    for a in valid_a_values():
        for b in range(26):
            try:
                dec = affine_decrypt(ciphertext, a, b)
            except ValueError:
                continue
            if dec in seen:
                continue
            seen.add(dec)
            if needle and needle not in dec.lower():
                continue
            found.append((a, b, dec))

    if not found:
        bf_result_txt.insert(END, "Không tìm thấy kết quả phù hợp.\n")
    else:
        bf_result_txt.insert(END, f"Tìm thấy {len(found)} kết quả (a,b -> plaintext):\n\n")
        for a, b, dec in found:
            bf_result_txt.insert(END, f"  a={a:2d}, b={b:2d} -> {dec}\n")

bf_run_btn = Button(bf_frame, text="Chạy chi tiết", width=16, command=brute_force_decrypt_full)
bf_run_btn.grid(column=0, row=2, padx=4, pady=6, sticky=W)
help_label = Label(window, text="Ghi chú: nếu bạn đã biết KEY A/B thì dùng ô KEY và nút 'Giải Mã (đã biết key)'.\nNếu không biết key, nhập ciphertext vào phần Brute-force và bấm 'Chạy brute-force'.", fg="blue")
help_label.grid(column=0, row=7, columnspan=6, padx=10, pady=6, sticky=W)

window.mainloop()
