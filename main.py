import tkinter as tk

root = tk.Tk()   # Create window
root.title("Calculator")      # Set window title
root.geometry("500x600")      # Set window size

#----------------------------------------------------------------------------------------
# Create display

# Create an Entry widget (text box) inside the main window (root)
# This will act as the display screen of the caculator
entry = tk.Entry(
    root,                 # parent window where the widget will be placed 
    width=20,             # width of the entry box
    font=("Arial", 20),   # font style and size for displayed text
    borderwidth=5,        # thickness of the border around the entry box
    relief="ridge"        # style of the border (gives a 3D raised look)
    )

# Place the Entry widget on the window using packet layout manager
# pady=20 adds vertical spacing above and below the widget
entry.pack(pady=20)

#*****************************************************************************************************************************************************
# Expression variable(stores what user types)
expression = ""   # stores the complete input entered by user

# Function to handle button click
def press(num):       # This function runs whenever a button is clicked
    global expression     
    expression += str(num)    # Adds clicked number to expression
    entry.delete(0, tk.END)   # clear display
    entry.insert(tk.END, expression)    # show updated expression

#----------------------------------------------------------------
# Create Number Buttons

#Row1 
# command=lambda: press(1)   # Runs only when button is clicked
btn1 = tk.Button(root, text="1", width=10, height=2, command=lambda: press(1))
btn1.pack()

btn2 = tk.Button(root, text="2", width=10, height=2, command=lambda: press(2))
btn2.pack()

btn3 = tk.Button(root, text="3", width=10, height=2, command=lambda: press(3))
btn3.pack()

# Row 2
btn4 = tk.Button(root, text="4", width=10, height=2, command=lambda: press(4))
btn4.pack()

btn5 = tk.Button(root, text="5", width=10, height=2, command=lambda: press(5))
btn5.pack()

btn6 = tk.Button(root, text="6", width=10, height=2, command=lambda: press(6))
btn6.pack()

# Row 3
btn7 = tk.Button(root, text="7", width=10, height=2, command=lambda: press(7))
btn7.pack()

btn8 = tk.Button(root, text="8", width=10, height=2, command=lambda: press(8))
btn8.pack()

btn9 = tk.Button(root, text="9", width=10, height=2, command=lambda: press(9))
btn9.pack()

#Row 4
btn0 = tk.Button(root, text="0", width=10, height=2, command=lambda: press(0))
btn0.pack()

#------------------------------------------------------------------------------------------------
# Operator Buttons
btn_add = tk.Button(root, text="+", width=10, height=2, command=lambda: press("+"))
btn_add.pack()

btn_sub = tk.Button(root, text="-", width=10, height=2, command=lambda: press("-"))
btn_sub.pack()

btn_mul = tk.Button(root, text="*", width=10, height=2, command=lambda: press("*"))
btn_mul.pack()

btn_div = tk.Button(root, text="/", width=10, height=2, command=lambda: press("/"))
btn_div.pack()

# ---------------------------------------------------------------------------------------------------------
# Equal Button




# ******************************************************************************************************************************************************
# Run the window
root.mainloop()