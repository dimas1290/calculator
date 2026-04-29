from tkinter import *
import tkinter.font as font
import math

root = Tk()
root.title("CALCULATOR")
root.geometry("320x570")
root["bg"] = "black"

myfont = font.Font(size=15)

e = Entry(
    root,
    width=25,
    borderwidth=0,
    font=myfont,
    bg="black",
    fg="white",
    insertbackground="white",
    justify="right"
)
e["font"] = myfont
e["bg"] = "black"
e.grid(row=0,column=0,columnspan=4,padx=20,pady=20)

hasil_label = Label(
    root,
    text="",
    font=myfont,
    bg="black",
    fg="#777777",
    width=25,
    anchor="e",
    justify="right"
)

hasil_label.grid(row=1, column=0, columnspan=4, pady=10)

def angka(nilai):
    sebelum = e.get()
    e.delete(0,END)
    e.insert(0,str(sebelum)+str(nilai))
    hitung_realtime()

def hitung_realtime():
    operasi = e.get()

    try:
        if (
            "+" not in operasi and
            "-" not in operasi and
            "*" not in operasi and
            "/" not in operasi
        ):
            hasil_label.config(text="")
            return

        if operasi[-1] in ["+", "-", "*", "/"]:
            hasil_label.config(text="")
            return

        hasil = eval(operasi)

        if hasil == int(hasil):
            hasil = int(hasil)

        hasil_label.config(
            text=str(hasil),
            fg="#888888"
        )

    except:
        hasil_label.config(text="")

def clear():
    e.delete(0,END)
    hasil_label.config(text="")
def hapus():
    sekarang = e.get()

    e.delete(0, END)
    e.insert(0, sekarang[:-1])

def percent():
    try:
        operasi = e.get()

        if "+" in operasi:
            angka = operasi.split("+")
            angka1 = float(angka[0])
            angka2 = float(angka[1])

            hasil = angka1 + (angka1 * angka2 / 100)

        elif "-" in operasi:
            angka = operasi.split("-")
            angka1 = float(angka[0])
            angka2 = float(angka[1])

            hasil = angka1 - (angka1 * angka2 / 100)

        elif "*" in operasi:
            angka = operasi.split("*")
            angka1 = float(angka[0])
            angka2 = float(angka[1])

            hasil = angka1 * (angka2 / 100)

        elif "/" in operasi:
            angka = operasi.split("/")
            angka1 = float(angka[0])
            angka2 = float(angka[1])

            hasil = angka1 / (angka2 / 100)

        else:
            hasil = float(operasi) / 100

        if hasil == int(hasil):
            hasil = int(hasil)

        hasil_label.config(
            text=str(hasil)
        )

    except:
        hasil_label.config(text="Error")

def bagi():
    e.insert(END, "/")
    
def kali():
    e.insert(END, "*")
    
def kurang():
    e.insert(END, "-")

def tambah():
    e.insert(END, "+")


def samadengan():
    operasi = e.get()

    try:
        hasil = eval(operasi)

        if hasil == int(hasil):
            hasil = int(hasil)

        hasil_label.config(
            text=str(hasil),
            fg="white"
        )

    except:
        hasil_label.config(
            text="Error",
            fg="red"
        )
        
def koma():
    e.insert(END, ".")
    hitung_realtime()

btn1 = Button(root,text="1",font=("Helvetica", 20),width=4,height=2,bg="#333333",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=lambda: angka(1))
btn2 = Button(root,text="2",font=("Helvetica", 20),width=4,height=2,bg="#333333",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=lambda: angka(2))
btn3 = Button(root,text="3",font=("Helvetica", 20),width=4,height=2,bg="#333333",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=lambda: angka(3))
btn4 = Button(root,text="4",font=("Helvetica", 20),width=4,height=2,bg="#333333",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=lambda: angka(4))
btn5 = Button(root,text="5",font=("Helvetica", 20),width=4,height=2,bg="#333333",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=lambda: angka(5))
btn6 = Button(root,text="6",font=("Helvetica", 20),width=4,height=2,bg="#333333",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=lambda: angka(6))
btn7 = Button(root,text="7",font=("Helvetica", 20),width=4,height=2,bg="#333333",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=lambda: angka(7))
btn8 = Button(root,text="8",font=("Helvetica", 20),width=4,height=2,bg="#333333",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=lambda: angka(8))
btn9 = Button(root,text="9",font=("Helvetica", 20),width=4,height=2,bg="#333333",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=lambda: angka(9))
btn0 = Button(root,text="0",font=("Helvetica", 20),width=4,height=2,bg="#333333",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=lambda: angka(0))

btnclear = Button(root,text="C",font=("Helvetica", 20),width=4,height=2,bg="orange",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=clear)
btnhps = Button(root,text="Del",font=("Helvetica", 20),width=4,height=2,bg="orange",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=hapus)
btnpercen = Button(root,text="%",font=("Helvetica", 20),width=4,height=2,bg="orange",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=percent)
btnbagi = Button(root,text="/",font=("Helvetica", 20),width=4,height=2,bg="orange",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=bagi)
btnkali = Button(root,text="x",font=("Helvetica", 20),width=4,height=2,bg="orange",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=kali)
btnkurang = Button(root,text="-",font=("Helvetica", 20),width=4,height=2,bg="orange",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=kurang)
btntambah = Button(root,text="+",font=("Helvetica", 20),width=4,height=2,bg="orange",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=tambah )
btnsamdg = Button(root,text="=",font=("Helvetica", 20),width=4,height=2,bg="orange",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=samadengan)
btnkoma = Button(root,text=",",font=("Helvetica", 20),width=4,height=2,bg="orange",fg="white",activebackground="#555555",activeforeground="white",borderwidth=0,relief="flat",command=koma)

btn1.grid(row=5,column=0,pady=2)
btn2.grid(row=5,column=1,pady=2)
btn3.grid(row=5,column=2,pady=2)
btn4.grid(row=4,column=0,pady=2)
btn5.grid(row=4,column=1,pady=2)
btn6.grid(row=4,column=2,pady=2)
btn7.grid(row=3,column=0,pady=2)
btn8.grid(row=3,column=1,pady=2)
btn9.grid(row=3,column=2,pady=2)
btn0.grid(row=6,column=1,pady=2)
btnclear.grid(row=2,column=0,pady=2)
btnhps.grid(row=2,column=1,pady=2)
btnpercen.grid(row=2,column=2,pady=2)
btnbagi.grid(row=2,column=3,pady=2)
btnkali.grid(row=3,column=3,pady=2)
btnkurang.grid(row=4,column=3,pady=2)
btntambah.grid(row=5,column=3,pady=2)
btnsamdg.grid(row=6,column=3,pady=2)
btnkoma.grid(row=6,column=2,pady=2)









root.mainloop()