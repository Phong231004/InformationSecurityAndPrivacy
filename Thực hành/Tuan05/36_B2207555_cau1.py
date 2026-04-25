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
   
        self.mahoa_DES = Button(text="Mã hóa DES",  
   font=("Times New Roman", 11)) 
        self.mahoa_DES.pack() 
 
        self.thoat = Button(text="Kết Thúc",  
   font=("Times New Roman", 11),  
   command=quit) 
        self.thoat.pack() 
 
    # def des(self): 
        # MAHOA_DES(self) 
 
def main(): 
    window = tk.Tk() 
    window.title("Chương trình chính") 
    window.geometry('300x200') 
    MainWindow(window) 
    window.mainloop() 
main() 