# Họ và tên: Huỳnh Thanh Phong
# STT: 36
# MSSV: B2207555
# Học phần: AT&BMTT HKI25-26

from tkinter import *
from tkinter import messagebox
import os, csv
from Cryptodome.Hash import MD5, SHA1, SHA256, SHA512

def dang_nhap():
    username = txt_user.get().strip()
    password = txt_pass.get().strip()
    filename = "CSDL.csv"

    if username == "" or password == "":
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập tên đăng nhập và mật khẩu!")
        return

    if not os.path.exists(filename):
        messagebox.showerror("Lỗi", "Chưa có dữ liệu tài khoản! Hãy tạo tài khoản trước.")
        return

    with open(filename, mode='r', newline='') as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            if len(row) >= 2 and row[0] == username:
                stored_hash = row[1]
                for func in [MD5, SHA1, SHA256, SHA512]:
                    h = func.new(password.encode()).hexdigest().upper()
                    if h == stored_hash:
                        messagebox.showinfo("Đăng nhập", f"Đăng nhập thành công! Xin chào {username}.")
                        return
                messagebox.showerror("Sai mật khẩu", "Mật khẩu không đúng!")
                return
    messagebox.showerror("Thất bại", "Tài khoản không tồn tại trong hệ thống!")

window = Tk()
window.title("Welcome to Demo An Toàn Bảo Mật Thông Tin")
window.geometry("700x300")
window.resizable(False, False)

lbl_title = Label(window, text="ĐĂNG NHẬP", font=("Arial Bold", 18))
lbl_title.grid(column=1, row=0, pady=10)

lbl_user = Label(window, text="Tên đăng nhập", font=("Arial", 12))
lbl_user.grid(column=0, row=1, sticky=E, padx=10, pady=5)
txt_user = Entry(window, width=50)
txt_user.grid(column=1, row=1, padx=10, pady=5)

lbl_pass = Label(window, text="Mật khẩu", font=("Arial", 12))
lbl_pass.grid(column=0, row=2, sticky=E, padx=10, pady=5)
txt_pass = Entry(window, width=50, show="*")
txt_pass.grid(column=1, row=2, padx=10, pady=5)

btn_login = Button(window, text="Đăng nhập",font=("Arial", 12), width=12,bg="lightblue", command=dang_nhap)
btn_login.grid(column=1, row=3, pady=15)

window.mainloop()
