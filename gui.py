# gui.py: a separate, standalone window (built with Tkinter) that has placeholder
# buttons. It is not yet connected to main.py or playlist_manager.py.

# tkinter is Python's built-in library for making windows and buttons.
import tkinter as tk


# Create the main window object.
window = tk.Tk()
# Set the title shown in the window's title bar.
window.title("My Menu")
# Set the window size: 300 pixels wide by 250 pixels tall.
window.geometry("300x250")

# Runs when "button 1" is clicked: changes the label text at the bottom of the window.
def option1():
    information.config(text="Read current records")
#this is a function that tells the code to do something when called in the window
# Runs when "Write into record" is clicked. Right now it only prints to the terminal.
def option2():
    print("Write into record")

# Runs when "Exit" is clicked: closes the window and ends the program.
def exit_program():
    window.destroy()

# The "Main Menu" heading at the top of the window.
title = tk.Label(window, text="Main Menu", font=("Arial",16))
# Place the heading in the window, with 10 pixels of space above and below.
title.pack(pady=10)

# button1 creates the button, places it in the window, labels it "button 1",
# and calls option1 when clicked.
#this line is for the button it creates the button, tells it where I'ts going to be (the window) adds text to the button in the window (button 1) calls the command for option one to run in the window
button1 = tk.Button(window, text="button 1", command=option1)
# Place the button in the window with 5 pixels of space around it.
button1.pack(pady=5)
# The "Write into record" button, which calls option2.
button2 = tk.Button(window, text="Write into record", command=option2)
button2.pack(pady=5)
# The "Exit" button, which calls exit_program.
exit_button = tk.Button(window, text="Exit", command=exit_program)
exit_button.pack(pady=5)

# The text label at the bottom. Its text changes when button 1 is clicked.
information = tk.Label(window, text="Select an option above")
information.pack(pady=10)

# Start the window's event loop: it keeps the window open and responds to clicks until it is closed.
window.mainloop()
