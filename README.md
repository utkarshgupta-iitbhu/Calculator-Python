

# 🧮 Calculator

A clean and functional desktop calculator built with Python and Tkinter, featuring both standard and scientific modes.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange)
![First Project](https://img.shields.io/badge/Project-First%20Python%20GUI-blue)
![Learning](https://img.shields.io/badge/Purpose-Learning-orange)
![Application](https://img.shields.io/badge/Application-Desktop-blueviolet)

---

## ✨ Features

- **Standard Calculator** — Addition, subtraction, multiplication, division, modulo, and decimal support
- **Scientific Mode** — Toggle to reveal additional functions:
  - Trigonometric: `sin`, `cos`, `tan`
  - Logarithmic: `log` (base 10), `ln` (natural log)
  - Other: `√` (square root), `exp`, `e`, `π`
- **Calculation History** — View all past calculations in a separate window with the option to clear history
- **Bracket Support** — Smart auto-toggle between opening and closing parentheses
- **Toggle Sign (±)** — Quickly negate the current value
- **Backspace** — Remove the last entered character
- **Error Handling** — Graceful messages for division by zero, syntax errors, and other exceptions
- **Keyboard Support** — Use your keyboard for fast input:

  | Key | Action |
  |---|---|
  | `0-9` | Number input |
  | `+ - * / . % ( )` | Operators |
  | `Enter` | Evaluate |
  | `Backspace` | Delete last character |
  | `Escape` | Clear all |
  | `H` | Open history |

---

## 🚀 Getting Started

### Option 1: Run the `.exe` (Windows)

1. Download `calculator.exe` from this repository.
2. Double-click to launch — no installation or Python required.

### Option 2: Run the Python script

**Prerequisites:**
- Python 3.x installed ([Download Python](https://www.python.org/downloads/))
- Tkinter (included with most standard Python installations)

**Steps:**

```bash
# Clone the repository
git clone https://github.com/yourusername/calculator.git

# Navigate to the project directory
cd calculator

# Run the calculator
python calculator.py
```

---

## 📂 Project Structure

```
calculator/
├── calculator.py    # Main source code
├── calculator.exe   # Standalone Windows executable
└── README.md        # Project documentation
```

---

## 🛠️ Built With

- **Python 3** — Core programming language
- **Tkinter** — GUI framework (part of Python's standard library)
- **math** — Python's built-in math module for scientific functions

---

## 🔮 Future Improvements

- [ ] Add modern styling with `customtkinter` or `ttkbootstrap`
- [ ] Implement memory functions (`M+`, `M-`, `MR`, `MC`)
- [ ] Add inverse trig functions (`asin`, `acos`, `atan`)
- [ ] Support exponentiation button (`xⁿ`)
- [ ] Add factorial (`n!`) and permutation/combination functions
- [ ] Copy result to clipboard with a button or `Ctrl+C`
- [ ] Persistent history — save calculations to a file across sessions
- [ ] Add unit conversions panel (length, weight, temperature, etc.)

---

## ⌨️ How It Works

The calculator constructs a string expression as the user presses buttons or types on the keyboard. When `=` is pressed, Python's `eval()` function evaluates the expression. The `math` module is imported to support scientific functions like `sin()`, `cos()`, `sqrt()`, `log10()`, etc.

> ⚠️ **Note:** This project uses `eval()` for expression evaluation. While convenient for a personal desktop tool, `eval()` should never be used with untrusted input in production applications.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---
