# Họ và tên: Huỳnh Thanh Phong
# STT: 36
# MSSV: B2207555
# Học phần: AT&BMTT HKI25-26

from tkinter import *
from tkinter import messagebox, filedialog
from Cryptodome.Cipher import DES
import base64

def pad(s):return s + (8 - len(s) % 8) * chr(8 - len(s) % 8)

def unpad(s):return s[:-ord(s[len(s)-1:])]

def mahoa_DES():
    txt = pad(txt_plain.get()).encode("utf8")
    key = pad(txt_key.get()).encode("utf8")[:8]
    cipher = DES.new(key, DES.MODE_ECB)
    entxt = cipher.encrypt(txt)
    entxt = base64.b64encode(entxt).decode("utf8")
    txt_cipher.delete(0, END)
    txt_cipher.insert(INSERT, entxt)

def giaima_DES():
    try:
        entxt = base64.b64decode(txt_cipher.get())
        key = pad(txt_key.get()).encode("utf8")[:8]
        cipher = DES.new(key, DES.MODE_ECB)
        detxt = cipher.decrypt(entxt)
        detxt = unpad(detxt.decode("utf8"))
        txt_decipher.delete(0, END)
        txt_decipher.insert(INSERT, detxt)
    except Exception as e: messagebox.showerror("Lỗi", f"Không thể giải mã: {e}")

def tai_file():
    filepath = filedialog.askopenfilename(title="Chọn file văn bản", filetypes=[("Text Files", "*.txt")])
    if not filepath:return
    try:
        with open(filepath, "r", encoding="utf8") as f:data = f.read() 
        txt_plain.delete(0, END)
        txt_plain.insert(INSERT, data)
        messagebox.showinfo("Thành công", f"Đã tải nội dung từ file:\n{filepath}")
    except Exception as e:messagebox.showerror("Lỗi", f"Không đọc được file: {e}")

window = Tk()
window.title("Demo Mật Mã Đối Xứng DES - Huỳnh Thanh Phong")
window.geometry("820x420")

lbl_title = Label(window, text="CHƯƠNG TRÌNH DEMO", font=("Arial Bold", 22))
lbl_title.grid(column=2, row=0, pady=10)

lbl_sub = Label(window, text="MẬT MÃ ĐỐI XỨNG DES", font=("Arial Bold", 16))
lbl_sub.grid(column=2, row=1, pady=5)

lbl_plain = Label(window, text="Văn bản gốc", font=("Arial", 14))
lbl_plain.grid(column=0, row=2, padx=10, pady=10, sticky=E)
txt_plain = Entry(window, width=60)
txt_plain.grid(column=1, row=2, columnspan=4, padx=10, pady=10)

lbl_key = Label(window, text="Khóa", font=("Arial", 14))
lbl_key.grid(column=0, row=3, padx=10, pady=10, sticky=E)
txt_key = Entry(window, width=60)
txt_key.grid(column=1, row=3, columnspan=4, padx=10, pady=10)

lbl_cipher = Label(window, text="Văn bản mã hóa", font=("Arial", 14))
lbl_cipher.grid(column=0, row=4, padx=10, pady=10, sticky=E)
txt_cipher = Entry(window, width=60)
txt_cipher.grid(column=1, row=4, columnspan=4, padx=10, pady=10)

lbl_decipher = Label(window, text="Văn bản giải mã", font=("Arial", 14))
lbl_decipher.grid(column=0, row=5, padx=10, pady=10, sticky=E)
txt_decipher = Entry(window, width=60)
txt_decipher.grid(column=1, row=5, columnspan=4, padx=10, pady=10)

btn_tai = Button(window, text="Tải file lên", width=12, command=tai_file)
btn_tai.grid(column=0, row=6, pady=10, sticky=E)

btn_encrypt = Button(window, text="Mã Hóa", width=10, command=mahoa_DES)
btn_encrypt.grid(column=1, row=6, pady=20, sticky=E)

btn_decrypt = Button(window, text="Giải Mã", width=10, command=giaima_DES)
btn_decrypt.grid(column=3, row=6, pady=20, sticky=W)

window.mainloop()
