# Họ và tên: Huỳnh Thanh Phong
# STT: 36
# MSSV: B2207555
# Học phần: AT&BMTT HKI25-26
from tkinter import *
import tkinter as tk
from Cryptodome.Cipher import DES
import base64

class MainWindow(tk.Frame):
    def __init__(self, parent):
        self.parent = parent
        tk.Frame.__init__(self)
        self.btn_affine = Button(text="Mã hóa Affine", 
                                 font=("Times New Roman", 11))
        self.btn_affine.pack(pady=5)

        self.btn_des = Button(text="Mã hóa DES", 
                              font=("Times New Roman", 11))
        self.btn_des.pack(pady=5)

        self.btn_rsa = Button(text="Mã hóa RSA", 
                              font=("Times New Roman", 11))
        self.btn_rsa.pack(pady=5)

        self.btn_exit = Button(text="Kết Thúc", 
                               font=("Times New Roman", 11),
                               command=quit)
        self.btn_exit.pack(pady=5)

def main():
    window = tk.Tk()
    window.title("Chương trình chính")
    window.geometry('300x250')
    MainWindow(window)
    window.mainloop()

main()
