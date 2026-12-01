import tkinter as tk


window = tk.Tk()
window.title("My Menu")
window.geometry("300x250")

def option1():
    information.config(text="Read current records")
#this is a function that tells the code to do something when called in the window
def option2():
    print("Write into record")

def exit_program():
    window.destroy()

title = tk.Label(window, text="Main Menu", font=("Arial",16))
title.pack(pady=10)

button1 = tk.Button(window, text="button 1", command=option1)
#this line is for the button it creates the button, tells it where I'ts going to be (the window) adds text to the button in the window (button 1) calls the command for option one to run in the window
button1.pack(pady=5)
button2 = tk.Button(window, text="Write into record", command=option2)
button2.pack(pady=5)
exit_button = tk.Button(window, text="Exit", command=exit_program)
exit_button.pack(pady=5)

information = tk.Label(window, text="Select an option above")
information.pack(pady=10)

window.mainloop()