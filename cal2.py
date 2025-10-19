import tkinter as tk
baspin = tk.Tk()

baspin.geometry("500x500")
baspin.title("Mr. Calculator")

ope = ""
firstval = 0

def shownbtn(value):
    currValue = txt.get()
    txt.delete(0, tk.END)
    txt.insert(0, currValue + str(value))

def add():
    global ope, firstval
    ope = "+"
    firstval = float(txt.get())
    txt.delete(0, tk.END)

def subtract():
    global ope, firstval
    ope = "-"
    firstval = float(txt.get())
    txt.delete(0, tk.END)

def multiply():
    global ope, firstval
    ope = "x"
    firstval = float(txt.get())
    txt.delete(0, tk.END)

def divide():
    global ope, firstval
    ope = "÷"
    firstval = float(txt.get())
    txt.delete(0, tk.END)

def percentage():
    global ope, firstval
    ope = "%"
    firstval = float(txt.get())
    txt.delete(0, tk.END)

def point():
    currValue = txt.get()
    if "." not in currValue:
        txt.insert(tk.END, ".")

def clear():
    global ope, firstval
    ope = ""
    firstval = 0
    txt.delete(0, tk.END)

def delete():
    currValue = txt.get()
    txt.delete(0, tk.END)
    txt.insert(0, currValue[:-1])

def equal():
    global firstval, ope
    if ope != "":
        try:
            secondval = float(txt.get())
            if ope == "+":
                ans = firstval + secondval
            elif ope == "-":
                ans = firstval - secondval
            elif ope == "x":
                ans = firstval * secondval
            elif ope == "÷":
                ans = firstval / secondval
            elif ope == "%":
                ans = (firstval / 100) * secondval
            else:
                ans = secondval

            txt.delete(0, tk.END)
            txt.insert(0, ans)
            ope = ""  #reset operator
        except:
            txt.delete(0, tk.END)
            txt.insert(0, "Error")

lbl = tk.Label(baspin, text="Calculator", font=("Bungee Inline", 17))
lbl.pack(padx=20, pady=20)

txt = tk.Entry(baspin, width=53)
txt.pack(padx=10)

#number buttons
btns = [
    ("7", 90, 170), ("8", 200, 170), ("9", 310, 170),
    ("4", 90, 205), ("5", 200, 205), ("6", 310, 205),
    ("1", 90, 240), ("2", 200, 240), ("3", 310, 240),
    ("0", 200, 275)
]
for (text, x, y) in btns:
    tk.Button(baspin, text=text, width=13, command=lambda v=text: shownbtn(v)).place(x=x, y=y)

#other buttons
tk.Button(baspin, text="%", width=13, command=percentage).place(x=90, y=275)
tk.Button(baspin, text=".", width=13, command=point).place(x=310, y=275)

tk.Button(baspin, text="C", width=13, command=clear).place(x=90, y=135)
tk.Button(baspin, text="÷", width=13, command=divide).place(x=200, y=135)
tk.Button(baspin, text="x", width=13, command=multiply).place(x=310, y=135)
tk.Button(baspin, text="⌫", width=5, command=delete).place(x=420, y=135)
tk.Button(baspin, text="-", width=5, command=subtract).place(x=420, y=170)
tk.Button(baspin, text="+", width=5, command=add).place(x=420, y=205)
tk.Button(baspin, text="=", width=5, height=3, command=equal).place(x=420, y=243)

baspin.mainloop()
