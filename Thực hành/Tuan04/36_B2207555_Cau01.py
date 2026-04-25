# Họ và tên: Huỳnh Thanh Phong
# STT: 36
# MSSV: B2207555
# Học phần: AT&BMTT HKI25-26

from tkinter import *
from Cryptodome.Hash import MD5, SHA1, SHA256, SHA512
def hashing():
    content = txt_plain.get().encode()  
    func = hashmode.get()             

    if func == 0:
        result = MD5.new(content)
    elif func == 1:
        result = SHA1.new(content)
    elif func == 2:
        result = SHA256.new(content)
    elif func == 3:
        result = SHA512.new(content)
    else:
        result = None

    if result:
        rs = result.hexdigest().upper()    
        txt_cipher.delete(0, END)
        txt_cipher.insert(INSERT, rs)

window = Tk()
window.title("Demo An Toàn Bảo Mật Thông Tin - Hashing")
window.geometry("900x400")

lbl_title = Label(window, text="CHƯƠNG TRÌNH BĂM (HASH)", font=("Arial Bold", 20))
lbl_title.grid(column=1, row=0, pady=10)

lbl_plain = Label(window, text="Văn bản:", font=("Arial", 12))
lbl_plain.grid(column=0, row=1, sticky=E, padx=10, pady=5)
txt_plain = Entry(window, width=80)
txt_plain.grid(column=1, row=1, padx=10, pady=5)

radioGroup = LabelFrame(window, text="Chọn hàm băm", font=("Arial", 11))
radioGroup.grid(row=2, column=1, pady=10)

hashmode = IntVar()
hashmode.set(-1)

Radiobutton(radioGroup, text="MD5", font=("Times New Roman", 11), variable=hashmode, value=0, command=hashing).grid(row=0, column=0, sticky=W, padx=10, pady=2)
Radiobutton(radioGroup, text="SHA1", font=("Times New Roman", 11), variable=hashmode, value=1, command=hashing).grid(row=1, column=0, sticky=W, padx=10, pady=2)
Radiobutton(radioGroup, text="SHA256", font=("Times New Roman", 11), variable=hashmode, value=2, command=hashing).grid(row=2, column=0, sticky=W, padx=10, pady=2)
Radiobutton(radioGroup, text="SHA512", font=("Times New Roman", 11), variable=hashmode, value=3, command=hashing).grid(row=3, column=0, sticky=W, padx=10, pady=2)

lbl_cipher = Label(window, text="Giá trị băm:", font=("Arial", 12))
lbl_cipher.grid(column=0, row=3, sticky=E, padx=10, pady=5)
txt_cipher = Entry(window, width=80)
txt_cipher.grid(column=1, row=3, padx=10, pady=5)

window.mainloop()
