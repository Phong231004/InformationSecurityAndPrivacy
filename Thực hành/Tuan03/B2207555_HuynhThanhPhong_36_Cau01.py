# Họ và tên: Huỳnh Thanh Phong
# STT: 36
# MSSV: B2207555
# Học phần: AT&BMTT HKI25-26

from tkinter import *
from tkinter import filedialog, messagebox
from Cryptodome.PublicKey import RSA
from Cryptodome.Cipher import PKCS1_v1_5
import base64

def save_file(content, _mode, _title, _filetypes, _defaultexttension):
    f = filedialog.asksaveasfile(mode=_mode,
                                 initialdir="./",
                                 title=_title,
                                 filetypes=_filetypes,
                                 defaultextension=_defaultexttension)
    if f is None:
        return
    f.write(content)
    f.close()

def generate_key():
    key = RSA.generate(1024)
    private_key = key.exportKey("PEM")
    public_key = key.publickey().exportKey("PEM")

    txt_private.delete("1.0", END)
    txt_private.insert(END, private_key.decode())

    txt_public.delete("1.0", END)
    txt_public.insert(END, public_key.decode())

    save_file(private_key, "wb", "Lưu khóa cá nhân", (("PEM files", "*.pem"), ("All files", "*.*")), ".pem")
    save_file(public_key, "wb", "Lưu khóa công khai", (("PEM files", "*.pem"), ("All files", "*.*")), ".pem")

def get_key(key_style):
    filename = filedialog.askopenfilename(initialdir="./",
                                          title="Mở " + key_style,
                                          filetypes=(("PEM files", "*.pem"), ("All files", "*.*")))
    if not filename:
        return None
    with open(filename, "rb") as file:
        key_data = file.read()
    return RSA.import_key(key_data)

def ma_hoa():
    text = txt_plain.get().strip().encode()
    if not text:
        messagebox.showerror("Lỗi", "Vui lòng nhập văn bản gốc!")
        return

    pub_key = get_key("Public Key")
    if pub_key is None:
        return

    cipher = PKCS1_v1_5.new(pub_key)
    ciphertext = cipher.encrypt(text)
    entxt = base64.b64encode(ciphertext).decode()

    txt_cipher.delete(0, END)
    txt_cipher.insert(END, entxt)

def giai_ma():
    ciphertext = txt_cipher.get().strip()
    if not ciphertext:
        messagebox.showerror("Lỗi", "Vui lòng nhập văn bản đã mã hóa!")
        return

    pri_key = get_key("Private Key")
    if pri_key is None:
        return

    cipher = PKCS1_v1_5.new(pri_key)
    try:
        decoded_data = base64.b64decode(ciphertext)
        decrypted = cipher.decrypt(decoded_data, None)
        txt_decipher.delete(0, END)
        txt_decipher.insert(END, decrypted.decode())
    except Exception as e:
        messagebox.showerror("Lỗi", "Giải mã thất bại! Khóa sai hoặc dữ liệu lỗi.\n" + str(e))

window = Tk()
window.title("Demo An Toàn Bảo Mật Thông Tin - RSA")
window.geometry("850x600")

lbl_title = Label(window, text="CHƯƠNG TRÌNH DEMO", font=("Arial Bold", 20))
lbl_title.grid(column=1, row=0, pady=5)
lbl_sub = Label(window, text="MẬT MÃ BẤT ĐỐI XỨNG RSA", font=("Arial Bold", 14))
lbl_sub.grid(column=1, row=1, pady=5)

lbl_plain = Label(window, text="Văn bản gốc:", font=("Arial", 12))
lbl_plain.grid(column=0, row=2, sticky=E, padx=10, pady=5)
txt_plain = Entry(window, width=80)
txt_plain.grid(column=1, row=2, padx=10, pady=5)

lbl_cipher = Label(window, text="Văn bản mã hóa:", font=("Arial", 12))
lbl_cipher.grid(column=0, row=3, sticky=E, padx=10, pady=5)
txt_cipher = Entry(window, width=80)
txt_cipher.grid(column=1, row=3, padx=10, pady=5)

lbl_decipher = Label(window, text="Văn bản giải mã:", font=("Arial", 12))
lbl_decipher.grid(column=0, row=4, sticky=E, padx=10, pady=5)
txt_decipher = Entry(window, width=80)
txt_decipher.grid(column=1, row=4, padx=10, pady=5)

lbl_private = Label(window, text="Khóa cá nhân:", font=("Arial", 12))
lbl_private.grid(column=0, row=5, sticky=NE, padx=10, pady=5)
txt_private = Text(window, width=80, height=6)
txt_private.grid(column=1, row=5, padx=10, pady=5)

lbl_public = Label(window, text="Khóa công khai:", font=("Arial", 12))
lbl_public.grid(column=0, row=6, sticky=NE, padx=10, pady=5)
txt_public = Text(window, width=80, height=6)
txt_public.grid(column=1, row=6, padx=10, pady=5)

btn_gen = Button(window, text="Tạo khóa", width=12, command=generate_key)
btn_gen.grid(column=1, row=7, sticky=W, padx=100, pady=15)

btn_encrypt = Button(window, text="Mã hóa", width=12, command=ma_hoa)
btn_encrypt.grid(column=1, row=7, pady=15)

btn_decrypt = Button(window, text="Giải mã", width=12, command=giai_ma)
btn_decrypt.grid(column=1, row=7, sticky=E, padx=100, pady=15)

window.mainloop()
