# Họ và tên: Huỳnh Thanh Phong
# STT: 36
# MSSV: B2207555
# Học phần: AT&BMTT HKI25-26

from tkinter import *
from tkinter import messagebox
import os, random, csv
from Cryptodome.Hash import MD5, SHA1, SHA256, SHA512
def ma_hoa_mat_khau(password):
    funcs = [MD5, SHA1, SHA256, SHA512]
    func = random.choice(funcs)
    h = func.new(password.encode())
    return h.hexdigest().upper()

def tao_tai_khoan():
    username = txt_user.get().strip()
    password = txt_pass.get().strip()
    filename = "CSDL.csv"

    if username == "" or password == "":
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ tên đăng nhập và mật khẩu!")
        return

    if not os.path.exists(filename):
        with open(filename, mode='w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["username", "password"])

    with open(filename, mode='r', newline='') as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            if len(row) >= 1 and row[0] == username:
                messagebox.showerror("Lỗi", "Tài khoản đã tồn tại trong hệ thống!")
                return

    hashed_pw = ma_hoa_mat_khau(password)
    with open(filename, mode='a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([username, hashed_pw])

    messagebox.showinfo("Thành công", f"Tài khoản '{username}' đã được tạo và lưu thành công!")

    txt_user.delete(0, END)
    txt_pass.delete(0, END)
window = Tk()
window.title("Demo An Toàn Bảo Mật Thông Tin - Tạo Tài Khoản")
window.geometry("700x300")
window.configure(bg="#f0f0f0")

lbl_title = Label(window, text="TẠO TÀI KHOẢN NGƯỜI DÙNG", font=("Arial Bold", 18), bg="#f0f0f0")
lbl_title.grid(column=1, row=0, pady=10)

lbl_user = Label(window, text="Tên đăng nhập:", font=("Arial", 12), bg="#f0f0f0")
lbl_user.grid(column=0, row=1, sticky=E, padx=10, pady=5)
txt_user = Entry(window, width=50)
txt_user.grid(column=1, row=1, padx=10, pady=5)

lbl_pass = Label(window, text="Mật khẩu:", font=("Arial", 12), bg="#f0f0f0")
lbl_pass.grid(column=0, row=2, sticky=E, padx=10, pady=5)
txt_pass = Entry(window, width=50, show="*")
txt_pass.grid(column=1, row=2, padx=10, pady=5)

btn_create = Button(window, text="Tạo tài khoản", font=("Arial", 12), bg="lightblue", command=tao_tai_khoan)
btn_create.grid(column=1, row=3, pady=15)

window.mainloop()
