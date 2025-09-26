# -*- coding: utf-8 -*-
"""
Created on Sun Dec  1 14:16:42 2024

@author: Asus
"""
import tkinter as tk

#Basic app window

window = tk.Tk()  #call constructor

window.geometry("800x800")

window.title("My First GUI with python")

label = tk.Label(window, text="Hello World!", font=('Arial', 18))
label.pack(padx=20, pady=20)

textbox = tk.Text(window, height = 3, font=('Arial', 16))
textbox.pack(padx=10, pady=10)

myentry = tk.Entry(window)
myentry.pack(padx=10, pady=10)

button = tk.Button(window, text="Click Me!", font=('Arial', 18))
button.pack(padx=10, pady=10)

buttonframe = tk.Frame(window)
buttonframe.columnconfigure(0, weight=1)
buttonframe.columnconfigure(1, weight=1)
buttonframe.columnconfigure(2, weight=1)

btn1 = tk.Button(buttonframe, text="1", font=('Arial', 14))
btn1.grid(row=0, column=0, sticky = tk.W + tk.E)

btn2 = tk.Button(buttonframe, text="2", font=('Arial', 14))
btn2.grid(row=0, column=1, sticky = tk.W + tk.E)

btn3 = tk.Button(buttonframe, text="3", font=('Arial', 14))
btn3.grid(row=0, column=2, sticky = tk.W + tk.E)

btn4 = tk.Button(buttonframe, text="4", font=('Arial', 14))
btn4.grid(row=1, column=0, sticky = tk.W + tk.E)

btn5 = tk.Button(buttonframe, text="5", font=('Arial', 14))
btn5.grid(row=1, column=1, sticky = tk.W + tk.E)

btn6 = tk.Button(buttonframe, text="6", font=('Arial', 14))
btn6.grid(row=1, column=2, sticky = tk.W + tk.E)

btn7 = tk.Button(buttonframe, text="7", font=('Arial', 14))
btn7.grid(row=2, column=0, sticky = tk.W + tk.E)

btn8 = tk.Button(buttonframe, text="8", font=('Arial', 14))
btn8.grid(row=2, column=1, sticky = tk.W + tk.E)

btn9 = tk.Button(buttonframe, text="9", font=('Arial', 14))
btn9.grid(row=2, column=2, sticky = tk.W + tk.E)

buttonframe.pack(fill='x')

anotherbtn = tk.Button(window, text="TEST")
anotherbtn.place(x=350, y=450, height=100, width=100)

window.mainloop()

