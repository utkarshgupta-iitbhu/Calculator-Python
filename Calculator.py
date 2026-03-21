from tkinter import *
from math import *

window = Tk()
window.title("Calculator")
window.geometry("350x550")
window.config(bg="black", padx=15, pady=15)

equation_text = ""
equation_label = StringVar()
history_list = []
sci_mode = False

label = Label(window, textvariable=equation_label, font=("consolas", 24), bg="#9ea786", fg="black", width=24, height=2, padx=20, anchor="e")
label.pack(pady=(0, 20))

frame = Frame(window, bg="black")
frame.pack()

def deg_sin(x):
    res = sin(radians(x))
    return 0.0 if abs(res) < 1e-10 else res

def deg_cos(x):
    res = cos(radians(x))
    return 0.0 if abs(res) < 1e-10 else res

def deg_tan(x):
    if x % 90 == 0 and x % 180 != 0:
        raise ZeroDivisionError 
    res = tan(radians(x))
    return 0.0 if abs(res) < 1e-10 else res

def button_press(num):
    global equation_text
    equation_text = equation_text + str(num)
    equation_label.set(equation_text)

def equals():
    global equation_text
    try:
        eval_text = equation_text.replace("π", str(pi))
        
        eval_text = eval_text.replace("sin(", "deg_sin(")
        eval_text = eval_text.replace("cos(", "deg_cos(")
        eval_text = eval_text.replace("tan(", "deg_tan(")

        raw_total = eval(eval_text)
        
        if isinstance(raw_total, float):
            if sci_mode:
                raw_total = round(raw_total, 10)
            else:
                raw_total = round(raw_total, 6)
                
        total = str(raw_total)
        
        full_equation = equation_text + " = " + total
        history_list.append(full_equation)

        equation_label.set(total)
        equation_text = total
    except ZeroDivisionError:
        equation_label.set("Math Error")
        equation_text = ""
    except SyntaxError:
        equation_label.set("Syntax Error")
        equation_text = ""
    except Exception:
        equation_label.set("Error")
        equation_text = ""

def clear():
    global equation_text
    equation_label.set("")
    equation_text = ""

def backspace():
    global equation_text
    equation_text = equation_text[:-1]
    equation_label.set(equation_text)

def togglesign():
    global equation_text
    try:
        if equation_text != "":
            eval_text = equation_text.replace("π", str(pi))
            current_total = eval(eval_text)
            equation_text = str(-current_total)
            equation_label.set(equation_text)
    except Exception:
        equation_label.set("Syntax Error")
        equation_text = ""

def add_bracket():
    global equation_text
    open_count = equation_text.count("(")
    close_count = equation_text.count(")")
    if open_count == close_count:
        equation_text = equation_text + "("
    elif open_count > close_count:
        equation_text = equation_text + ")"
    equation_label.set(equation_text)

def show_history():
    history_window = Toplevel(window)
    history_window.title("History")
    history_window.geometry("350x550")
    history_window.config(bg="black")

    def clear_history():
        global history_list
        history_list = []
        history_listbox.delete(0, END)
        
    clear_history_button = Button(history_window, text="Clear History", font=("consolas", 14), bg="#b33939", fg="white", activebackground="#cf4646", command=clear_history)
    clear_history_button.pack(fill=X, padx=10, pady=(10,0))

    history_listbox = Listbox(history_window, font=("consolas", 14), bg="#222222", fg="white", width=30, height=25, relief=FLAT)
    history_listbox.pack(fill=BOTH, expand=True, padx=10, pady=10)
    
    for item in history_list:
        history_listbox.insert(END, item)

def toggle_scientific():
    global sci_mode
    if not sci_mode:
        window.geometry("550x550")
        sci_mode = True
        left_frame.place(x=15, y=205)
        right_frame.place(x=425, y=205)
    else:
        window.geometry("350x550")
        sci_mode = False
        left_frame.place_forget()
        right_frame.place_forget()

def handle_keypress(event):
    key = event.char
    keysym = event.keysym
    if key.isdigit() or key in "+-*/().%":
        button_press(key)
    elif keysym == "Return" or keysym == "KP_Enter":
        equals()
    elif keysym == "BackSpace":
        backspace()
    elif keysym == "Escape":
        clear()
    elif keysym == "h":
        show_history()

window.bind("<Key>", handle_keypress)

history_button = Button(frame, text="Hist", height=2, width=6, command=show_history)
history_button.grid(row=0, column=0)
scientific_button = Button(frame, text="Sci", height=2, width=6, command=toggle_scientific)
scientific_button.grid(row=0, column=1)

pi_button = Button(frame, text="π", height=2, width=6, command=lambda: button_press("π"))
pi_button.grid(row=0, column=2)

backspace_button = Button(frame, text="⌫", height=2, width=6, command=backspace)
backspace_button.grid(row=0, column=3)

clear_button = Button(frame, text="C", height=2, width=6, command=clear)
clear_button.grid(row=1, column=0)
brackets_button = Button(frame, text="()", height=2, width=6, command=add_bracket)
brackets_button.grid(row=1, column=1)
percent_button = Button(frame, text="Modulo", height=2, width=6, command=lambda: button_press("%"))
percent_button.grid(row=1, column=2)
divide_button = Button(frame, text="÷", height=2, width=6, command=lambda: button_press("/"))
divide_button.grid(row=1, column=3)

button7 = Button(frame, text="7", height=2, width=6, command=lambda: button_press(7))
button7.grid(row=2, column=0)
button8 = Button(frame, text="8", height=2, width=6, command=lambda: button_press(8))
button8.grid(row=2, column=1)
button9 = Button(frame, text="9", height=2, width=6, command=lambda: button_press(9))
button9.grid(row=2, column=2)
multiply_button = Button(frame, text="×", height=2, width=6, command=lambda: button_press("*"))
multiply_button.grid(row=2, column=3)

button4 = Button(frame, text="4", height=2, width=6, command=lambda: button_press(4))
button4.grid(row=3, column=0)
button5 = Button(frame, text="5", height=2, width=6, command=lambda: button_press(5))
button5.grid(row=3, column=1)
button6 = Button(frame, text="6", height=2, width=6, command=lambda: button_press(6))
button6.grid(row=3, column=2)
subtract_button = Button(frame, text="-", height=2, width=6, command=lambda: button_press("-"))
subtract_button.grid(row=3, column=3)

button1 = Button(frame, text="1", height=2, width=6, command=lambda: button_press(1))
button1.grid(row=4, column=0)
button2 = Button(frame, text="2", height=2, width=6, command=lambda: button_press(2))
button2.grid(row=4, column=1)
button3 = Button(frame, text="3", height=2, width=6, command=lambda: button_press(3))
button3.grid(row=4, column=2)
add_button = Button(frame, text="+", height=2, width=6, command=lambda: button_press("+"))
add_button.grid(row=4, column=3)

plusminus_button = Button(frame, text="±", height=2, width=6, command=togglesign)
plusminus_button.grid(row=5, column=0)
button0 = Button(frame, text="0", height=2, width=6, command=lambda: button_press(0))
button0.grid(row=5, column=1)
decimal_button = Button(frame, text=".", height=2, width=6, command=lambda: button_press("."))
decimal_button.grid(row=5, column=2)
equals_button = Button(frame, text="=", height=2, width=6, command=equals)
equals_button.grid(row=5, column=3)

left_frame = Frame(window, bg="black")
right_frame = Frame(window, bg="black")

button_sin = Button(left_frame, text="sin", height=2, width=6, command=lambda: button_press("sin("))
button_cos = Button(left_frame, text="cos", height=2, width=6, command=lambda: button_press("cos("))
button_tan = Button(left_frame, text="tan", height=2, width=6, command=lambda: button_press("tan("))
button_sqrt = Button(left_frame, text="√", height=2, width=6, command=lambda: button_press("sqrt("))
button_log = Button(right_frame, text="log", height=2, width=6, command=lambda: button_press("log10("))
button_ln = Button(right_frame, text="ln", height=2, width=6, command=lambda: button_press("log("))
button_e = Button(right_frame, text="e", height=2, width=6, command=lambda: button_press("e"))
button_exp = Button(right_frame, text="exp", height=2, width=6, command=lambda: button_press("exp("))

button_sin.grid(row=0, column=0, padx=3, pady=3)
button_cos.grid(row=1, column=0, padx=3, pady=3)
button_tan.grid(row=2, column=0, padx=3, pady=3)
button_sqrt.grid(row=3, column=0, padx=3, pady=3)
button_log.grid(row=0, column=0, padx=3, pady=3)
button_ln.grid(row=1, column=0, padx=3, pady=3)
button_e.grid(row=2, column=0, padx=3, pady=3)
button_exp.grid(row=3, column=0, padx=3, pady=3)

for container in [frame, left_frame, right_frame]:
    for widget in container.winfo_children():
        widget.config(font=("consolas", 15), bg="#444444", fg="white", relief=FLAT, activebackground="#666666", activeforeground="white")
        widget.grid_configure(padx=3, pady=3)

clear_button.config(bg="#b33939", activebackground="#cf4646")

window.mainloop()