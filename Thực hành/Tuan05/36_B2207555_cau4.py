# Họ và tên: Huỳnh Thanh Phong
# STT: 36
# MSSV: B2207555
# Học phần: AT&BMTT HKI25-26
from tkinter import *
from tkinter import messagebox

class MAHOA_AFFINE:
    def __init__(self, parent):
        self.new_window = Toplevel(parent)
        self.new_window.title("CHƯƠNG TRÌNH DEMO - MẬT MÃ AFFINE")
        self.new_window.geometry("700x250")
        self.new_window.resizable(False, False)
        Label(self.new_window, text="CHƯƠNG TRÌNH DEMO", font=("Times New Roman", 16, "bold"), fg="blue").pack(pady=10)

        frame = Frame(self.new_window)
        frame.pack(pady=10)

        Label(frame, text="MẬT MÃ AFFINE", font=("Times New Roman", 12, "bold")).grid(row=0, column=0, columnspan=2, pady=5)

        Label(frame, text="PLAIN TEXT:", font=("Times New Roman", 11)).grid(row=1, column=0, sticky=E, pady=3)
        self.txt_plain = Entry(frame, width=50)
        self.txt_plain.grid(row=1, column=1, padx=5)

        Label(frame, text="CIPHER TEXT:", font=("Times New Roman", 11)).grid(row=2, column=0, sticky=E, pady=3)
        self.txt_cipher = Entry(frame, width=50)
        self.txt_cipher.grid(row=2, column=1, padx=5)

        Label(frame, text="KEY PAIR (a, b):", font=("Times New Roman", 11)).grid(row=3, column=0, sticky=E, pady=3)
        self.entry_a = Entry(frame, width=5)
        self.entry_a.grid(row=3, column=1, sticky=W)
        self.entry_b = Entry(frame, width=5)
        self.entry_b.grid(row=3, column=1, sticky=W, padx=50)
        Button(frame, text="Mã Hóa", width=10, command=self.encrypt_affine).grid(row=3, column=1, sticky=E, padx=10)
        Button(frame, text="Giải Mã", width=10, command=self.decrypt_affine).grid(row=4, column=1, sticky=E, padx=10, pady=5)

        Button(self.new_window, text="Quay về màn hình chính", command=self.new_window.destroy).pack(pady=10)
    def encrypt_affine(self):
        plaintext = self.txt_plain.get().upper().replace(" ", "")
        try:
            a = int(self.entry_a.get())
            b = int(self.entry_b.get())
        except:
            messagebox.showerror("Lỗi", "Khóa (a, b) phải là số nguyên!")
            return
        if self.gcd(a, 26) != 1:
            messagebox.showwarning("Lỗi", "Khóa 'a' không hợp lệ (phải nguyên tố cùng nhau với 26)")
            return

        cipher_text = ""
        for char in plaintext:
            if char.isalpha():
                x = ord(char) - 65
                cipher_text += chr(((a * x + b) % 26) + 65)
        self.txt_cipher.delete(0, END)
        self.txt_cipher.insert(END, cipher_text)
        messagebox.showinfo("Thành công", "Đã mã hóa thành công!")

    def decrypt_affine(self):
        ciphertext = self.txt_cipher.get().upper().replace(" ", "")
        try:
            a = int(self.entry_a.get())
            b = int(self.entry_b.get())
        except:
            messagebox.showerror("Lỗi", "Khóa (a, b) phải là số nguyên!")
            return

        if self.gcd(a, 26) != 1:
            messagebox.showwarning("Lỗi", "Khóa 'a' không hợp lệ (phải nguyên tố cùng nhau với 26)")
            return

        a_inv = self.mod_inverse(a, 26)
        plain_text = ""
        for char in ciphertext:
            if char.isalpha():
                y = ord(char) - 65
                plain_text += chr(((a_inv * (y - b)) % 26) + 65)
        self.txt_plain.delete(0, END)
        self.txt_plain.insert(END, plain_text)
        messagebox.showinfo("Thành công", "Đã giải mã thành công!")
    def gcd(self, a, b):
        while b:
            a, b = b, a % b
        return a

    def mod_inverse(self, a, m):
        for x in range(1, m):
            if (a * x) % m == 1:
                return x
        raise ValueError("Không tồn tại nghịch đảo modular!")

