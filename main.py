import tkinter as tk

root = tk.Tk()   # Create window
root.title("Calculator")      # Set window title
root.geometry("500x600")      # Set window size

# Make rows expand
for i in range(6):   # total rows used (0 to 5)
    root.rowconfigure(i, weight=1)

# Make columns expand
for j in range(4):   # total columns (0 to 3)
    root.columnconfigure(j, weight=1)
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
# With sticky="nsew" → button expands and fills full space
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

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
btn1.grid(row=3, column=0, padx=5, pady=5, sticky="nsew")

btn2 = tk.Button(root, text="2", width=10, height=2, command=lambda: press(2))
btn2.grid(row=3, column=1, padx=5, pady=5, sticky="nsew")

btn3 = tk.Button(root, text="3", width=10, height=2, command=lambda: press(3))
btn3.grid(row=3, column=2, padx=5, pady=5, sticky="nsew")

# Row 2
btn4 = tk.Button(root, text="4", width=10, height=2, command=lambda: press(4))
btn4.grid(row=2, column=0, padx=5, pady=5, sticky="nsew")

btn5 = tk.Button(root, text="5", width=10, height=2, command=lambda: press(5))
btn5.grid(row=2, column=1, padx=5, pady=5, sticky="nsew")

btn6 = tk.Button(root, text="6", width=10, height=2, command=lambda: press(6))
btn6.grid(row=2, column=2, padx=5, pady=5, sticky="nsew")

# Row 3
btn7 = tk.Button(root, text="7", width=10, height=2, command=lambda: press(7))
btn7.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")

btn8 = tk.Button(root, text="8", width=10, height=2, command=lambda: press(8))
btn8.grid(row=1, column=1, padx=5, pady=5, sticky="nsew")

btn9 = tk.Button(root, text="9", width=10, height=2, command=lambda: press(9))
btn9.grid(row=1, column=2, padx=5, pady=5, sticky="nsew")

#Row 4
btn0 = tk.Button(root, text="0", width=10, height=2, command=lambda: press(0))
btn0.grid(row=4, column=0, padx=5, pady=5, sticky="nsew")

#------------------------------------------------------------------------------------------------
# Operator Buttons
btn_add = tk.Button(root, text="+", width=10, height=2, command=lambda: press("+"))
btn_add.grid(row=4, column=2, padx=5, pady=5, sticky="nsew")

btn_sub = tk.Button(root, text="-", width=10, height=2, command=lambda: press("-"))
btn_sub.grid(row=3, column=3, padx=5, pady=5, sticky="nsew")

btn_mul = tk.Button(root, text="*", width=10, height=2, command=lambda: press("*"))
btn_mul.grid(row=2, column=3, padx=5, pady=5, sticky="nsew")

btn_div = tk.Button(root, text="/", width=10, height=2, command=lambda: press("/"))
btn_div.grid(row=1, column=3, padx=5, pady=5, sticky="nsew")

# ---------------------------------------------------------------------------------------------------------
# Equal Button
def equal():       
    global expression                 # Access the expression variable
    try:                              # Used to handle errors safely
        result = str(eval(expression))       # Takes string, calculates result using python, converts result to string
        entry.delete(0, tk.END)              # Removes old expression from display  
        entry.insert(tk.END, result)         # Displays final answer
        expression = result                  # allows continuous result
    except:                 # error handling, handles invalid inputs
        entry.delete(0, tk.END)         
        entry.insert(tk.END, "Error")   # dislays error instead of crashing program
        expression = ""                 # Reset the calculator’s stored input (expression) to empty.

btn_equal = tk.Button(root, text="=", width=10, height=2, command=equal)
btn_equal.grid(row=4, column=1, padx=5, pady=5, sticky="nsew")


#-----------------------------------------------------------------------------------------------------------------------------------
# Clear Button

# Clear Button Function
def clear():
    global expression
    expression = ""           # reset stored expression
    entry.delete(0, tk.END)   # clear display

btn_clear = tk.Button(root, text="C", width=10, height=2, command=clear)
btn_clear.grid(row=4, column=3, padx=5, pady=5, sticky="nsew")

#*******************************************************************************************************************************************************
# Backspace Button - Removes last digit only
def backspace():
    global expression
    expression = expression[:-1]   # removes last character
    entry.delete(0, tk.END)
    entry.insert(tk.END, expression)

btn_back = tk.Button(root, text="⌫", width=10, height=2, command=backspace)
btn_back.grid(row=5, column=0, padx=5, pady=5, sticky="nsew")

# ******************************************************************************************************************************************************
# Run the window
root.mainloop()