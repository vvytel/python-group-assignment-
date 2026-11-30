import tkinter as tk


window = tk.Tk()
window.title("My Menu")
window.geometry("300x250")

def option1():
    information.config(text="Read current records")

def option2():
    print("Write into record")

def exit_program():
    window.destroy()

title = tk.Label(window, text="Main Menu", font=("Arial",16))
title.pack(pady=10)

button1 = tk.Button(window, text="Read current records", command=option1)
button1.pack(pady=5)
button2 = tk.Button(window, text="Write into record", command=option2)
button2.pack(pady=5)
exit_button = tk.Button(window, text="Exit", command=exit_program)
exit_button.pack(pady=5)

information = tk.Label(window, text="Select an option above")
information.pack(pady=10)

window.mainloop()