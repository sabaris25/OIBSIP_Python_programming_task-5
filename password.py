#!/usr/bin/env python3
import tkinter as tk
from tkinter import ttk, messagebox
import string
import secrets
import math

AMBIGUOUS = 'lI1O0'
SYMBOLS = string.punctuation

def build_charset(options, exclude):
    parts = []
    if options['lower']:
        parts.append(string.ascii_lowercase)
    if options['upper']:
        parts.append(string.ascii_uppercase)
    if options['digits']:
        parts.append(string.digits)
    if options['symbols']:
        parts.append(SYMBOLS)
    charset = ''.join(parts)
    if exclude:
        for ch in set(exclude):
            charset = charset.replace(ch, '')
    return charset, parts

def generate_strong_password(length, options, exclude, require_each):
    charset, parts = build_charset(options, exclude)
    if not charset:
        raise ValueError("No characters available. Enable at least one character type.")
    if require_each and len(parts) > length:
        raise ValueError("Length too short for 'require each type' rule.")
    password_chars = []
    if require_each:
        for part in parts:
            password_chars.append(secrets.choice(part))
    remaining = length - len(password_chars)
    for _ in range(remaining):
        password_chars.append(secrets.choice(charset))
    secrets.SystemRandom().shuffle(password_chars)
    return ''.join(password_chars)

def estimate_entropy(length, charset_size):
    if charset_size <= 1:
        return 0.0
    return round(length * math.log2(charset_size), 1)

class PasswordApp:
    def __init__(self, root):
        self.root = root
        root.title("Advanced Password Generator")
        root.geometry("520x320")
        frm = ttk.Frame(root, padding=12)
        frm.pack(fill='both', expand=True)

        ttk.Label(frm, text="Length:").grid(row=0, column=0, sticky='w')
        self.length_var = tk.IntVar(value=16)
        self.length_scale = ttk.Scale(frm, from_=4, to=128, orient='horizontal',
                                      command=self.on_length_change, variable=self.length_var)
        self.length_scale.grid(row=0, column=1, columnspan=3, sticky='ew', padx=6)
        self.length_label = ttk.Label(frm, text="16")
        self.length_label.grid(row=0, column=4, sticky='e')

        self.lower_var = tk.BooleanVar(value=True)
        self.upper_var = tk.BooleanVar(value=True)
        self.digit_var = tk.BooleanVar(value=True)
        self.symbol_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(frm, text="Lowercase", variable=self.lower_var).grid(row=1, column=0, sticky='w')
        ttk.Checkbutton(frm, text="Uppercase", variable=self.upper_var).grid(row=1, column=1, sticky='w')
        ttk.Checkbutton(frm, text="Digits", variable=self.digit_var).grid(row=1, column=2, sticky='w')
        ttk.Checkbutton(frm, text="Symbols", variable=self.symbol_var).grid(row=1, column=3, sticky='w')

        self.require_each_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(frm, text="Require at least one of each selected type",
                        variable=self.require_each_var).grid(row=2, column=0, columnspan=4, sticky='w', pady=(6,0))

        ttk.Label(frm, text="Exclude characters:").grid(row=3, column=0, sticky='w', pady=(8,0))
        self.exclude_var = tk.StringVar()
        ttk.Entry(frm, textvariable=self.exclude_var, width=30).grid(row=3, column=1, columnspan=3, sticky='w', padx=6, pady=(8,0))

        self.generate_btn = ttk.Button(frm, text="Generate", command=self.on_generate)
        self.generate_btn.grid(row=4, column=0, pady=12)

        self.copy_btn = ttk.Button(frm, text="Copy", command=self.copy_to_clipboard)
        self.copy_btn.grid(row=4, column=1, pady=12)

        self.pw_var = tk.StringVar()
        self.pw_entry = ttk.Entry(frm, textvariable=self.pw_var, font=('Consolas', 12), width=36)
        self.pw_entry.grid(row=5, column=0, columnspan=5, pady=(4,0))

        self.entropy_label = ttk.Label(frm, text="Entropy: 0 bits")
        self.entropy_label.grid(row=6, column=0, columnspan=2, sticky='w', pady=(8,0))

        self.strength_label = ttk.Label(frm, text="Strength: N/A")
        self.strength_label.grid(row=6, column=2, columnspan=3, sticky='e', pady=(8,0))

        for i in range(5):
            frm.columnconfigure(i, weight=1)

    def on_length_change(self, _=None):
        v = int(self.length_var.get())
        self.length_label.config(text=str(v))

    def on_generate(self):
        length = int(self.length_var.get())
        options = {
            'lower': self.lower_var.get(),
            'upper': self.upper_var.get(),
            'digits': self.digit_var.get(),
            'symbols': self.symbol_var.get()
        }
        exclude = self.exclude_var.get()
        try:
            pwd = generate_strong_password(length, options, exclude, self.require_each_var.get())
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return
        self.pw_var.set(pwd)
        charset, parts = build_charset(options, exclude)
        entropy = estimate_entropy(length, len(set(charset)))
        self.entropy_label.config(text=f"Entropy: {entropy} bits")
        strength = self.rate_strength(entropy)
        self.strength_label.config(text=f"Strength: {strength}")

    def copy_to_clipboard(self):
        pw = self.pw_var.get()
        if not pw:
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(pw)
        messagebox.showinfo("Copied", "Password copied to clipboard")

    @staticmethod
    def rate_strength(entropy):
        if entropy < 28:
            return "Very weak"
        if entropy < 36:
            return "Weak"
        if entropy < 60:
            return "Moderate"
        if entropy < 80:
            return "Strong"
        return "Very strong"

if __name__ == '__main__':
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()