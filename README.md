# OIBSIP_Python_programming_task-5
# 🔐 Advanced Password Generator

A secure, feature-rich password generator built with Python and Tkinter. Generate strong passwords with customizable options and real-time entropy analysis.

---

## 📋 Features

- 🎚️ Adjustable password length (4 to 128 characters)
- ✅ Toggle character types: Lowercase, Uppercase, Digits, Symbols
- 🔒 Option to require at least one character from each selected type
- 🚫 Exclude specific characters (e.g. ambiguous ones like `l`, `1`, `O`, `0`)
- 📋 One-click copy to clipboard
- 📊 Real-time entropy calculation (in bits)
- 💪 Password strength rating: Very Weak → Very Strong
- 🛡️ Uses Python's `secrets` module for cryptographically secure generation

---

## 🖥️ Requirements

- Python 3.7 or higher
- No external libraries needed — uses only built-in modules:
  - `tkinter`
  - `secrets`
  - `string`
  - `math`

---

## 🚀 How to Run

**Step 1 — Clone or download the file:**
```bash
git clone https://github.com/yourusername/password-generator.git
cd password-generator
```

**Step 2 — Run the script:**
```bash
python password_generator.py
```

> No `pip install` needed. Everything is built into Python.

---

## 🎮 How to Use

1. **Set the length** using the slider (default: 16)
2. **Check/uncheck** character types you want
3. **Enable** "Require at least one of each" for guaranteed character variety
4. **Exclude characters** by typing them in the exclude box (e.g. `lI1O0`)
5. Click **Generate** to create your password
6. Click **Copy** to copy it to your clipboard
7. Check the **Entropy** and **Strength** rating at the bottom

---

## 📊 Strength Rating Guide

| Entropy        | Strength    |
|----------------|-------------|
| Below 28 bits  | Very Weak   |
| 28 – 35 bits   | Weak        |
| 36 – 59 bits   | Moderate    |
| 60 – 79 bits   | Strong      |
| 80+ bits       | Very Strong |

---

## 📁 Project Structure
