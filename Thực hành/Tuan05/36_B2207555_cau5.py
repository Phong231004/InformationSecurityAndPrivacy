# Họ và tên: Huỳnh Thanh Phong
# STT: 36
# MSSV: B2207555
# Học phần: AT&BMTT HKI25-26
from tkinter import *
from tkinter import messagebox
from Cryptodome.PublicKey import RSA
from Cryptodome.Cipher import PKCS1_OAEP
import base64

class RSA_Window:
    def __init__(self, parent):
        self.parent = parent
        parent.title("CHƯƠNG TRÌNH DEMO - MẬT MÃ BẤT ĐỐI XỨNG RSA")
        parent.geometry("750x400")
        parent.resizable(False, False)
        lbl_title = Label(parent, text="CHƯƠNG TRÌNH DEMO\nMẬT MÃ BẤT ĐỐI XỨNG RSA",
                          font=("Times New Roman", 16, "bold"), fg="blue")
        lbl_title.pack(pady=10)
        frame = Frame(parent)
        frame.pack(pady=5)

        Label(frame, text="Văn bản gốc:", font=("Times New Roman", 11)).grid(row=0, column=0, sticky=W)
        self.txt_plain = Text(frame, width=60, height=2)
        self.txt_plain.grid(row=0, column=1, pady=3)

        Label(frame, text="Văn bản được mã hóa:", font=("Times New Roman", 11)).grid(row=1, column=0, sticky=W)
        self.txt_cipher = Text(frame, width=60, height=2)
        self.txt_cipher.grid(row=1, column=1, pady=3)

        Label(frame, text="Văn bản được giải mã:", font=("Times New Roman", 11)).grid(row=2, column=0, sticky=W)
        self.txt_decrypted = Text(frame, width=60, height=2)
        self.txt_decrypted.grid(row=2, column=1, pady=3)
        Label(frame, text="Khóa cá nhân:", font=("Times New Roman", 11)).grid(row=3, column=0, sticky=W)
        self.txt_private = Text(frame, width=60, height=3)
        self.txt_private.grid(row=3, column=1, pady=3)

        Label(frame, text="Khóa công khai:", font=("Times New Roman", 11)).grid(row=4, column=0, sticky=W)
        self.txt_public = Text(frame, width=60, height=3)
        self.txt_public.grid(row=4, column=1, pady=3)
        frame_btn = Frame(parent)
        frame_btn.pack(pady=10)

        Button(frame_btn, text="Tạo khóa", width=12, command=self.generate_keys).grid(row=0, column=0, padx=5)
        Button(frame_btn, text="Mã Hóa", width=12, command=self.encrypt_text).grid(row=0, column=1, padx=5)
        Button(frame_btn, text="Giải Mã", width=12, command=self.decrypt_text).grid(row=0, column=2, padx=5)
        Button(frame_btn, text="Mở file plaintext", width=15, command=self.clear_fields).grid(row=0, column=3, padx=5)
        Button(frame_btn, text="Quay về màn hình chính", width=20, command=parent.destroy).grid(row=0, column=4, padx=5)
    def generate_keys(self):
        key = RSA.generate(2048)
        private_key = key.export_key()
        public_key = key.publickey().export_key()

        self.txt_private.delete(1.0, END)
        self.txt_private.insert(END, private_key.decode())

        self.txt_public.delete(1.0, END)
        self.txt_public.insert(END, public_key.decode())

        messagebox.showinfo("Thông báo", "Tạo khóa RSA thành công!")

    def encrypt_text(self):
        plaintext = self.txt_plain.get(1.0, END).strip()
        public_key_text = self.txt_public.get(1.0, END).strip()
        if not plaintext or not public_key_text:
            messagebox.showwarning("Lỗi", "Vui lòng nhập văn bản và khóa công khai!")
            return

        public_key = RSA.import_key(public_key_text)
        cipher = PKCS1_OAEP.new(public_key)
        ciphertext = cipher.encrypt(plaintext.encode())
        encoded_cipher = base64.b64encode(ciphertext).decode()

        self.txt_cipher.delete(1.0, END)
        self.txt_cipher.insert(END, encoded_cipher)
        messagebox.showinfo("Thành công", "Đã mã hóa văn bản!")

    def decrypt_text(self):
        ciphertext = self.txt_cipher.get(1.0, END).strip()
        private_key_text = self.txt_private.get(1.0, END).strip()
        if not ciphertext or not private_key_text:
            messagebox.showwarning("Lỗi", "Vui lòng nhập văn bản mã hóa và khóa cá nhân!")
            return

        private_key = RSA.import_key(private_key_text)
        cipher = PKCS1_OAEP.new(private_key)
        try:
            decoded_data = base64.b64decode(ciphertext)
            decrypted_text = cipher.decrypt(decoded_data).decode()
        except Exception as e:
            messagebox.showerror("Lỗi", f"Giải mã thất bại: {e}")
            return

        self.txt_decrypted.delete(1.0, END)
        self.txt_decrypted.insert(END, decrypted_text)
        messagebox.showinfo("Thành công", "Đã giải mã văn bản!")

    def clear_fields(self):
        self.txt_plain.delete(1.0, END)
        self.txt_cipher.delete(1.0, END)
        self.txt_decrypted.delete(1.0, END)
if __name__ == "__main__":
    root = Tk()
    app = RSA_Window(root)
    root.mainloop()
