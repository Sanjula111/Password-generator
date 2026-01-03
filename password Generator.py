import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("500x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#6366f1")
        
        # Main container
        main_frame = tk.Frame(root, bg="#ffffff", padx=30, pady=30)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="🔐 Password Generator",
            font=("Arial", 24, "bold"),
            bg="#ffffff",
            fg="#4f46e5"
        )
        title_label.pack(pady=(0, 20))
        
        # Password display frame
        password_frame = tk.Frame(main_frame, bg="#f3f4f6", relief=tk.SOLID, bd=1)
        password_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.password_var = tk.StringVar()
        self.password_entry = tk.Entry(
            password_frame,
            textvariable=self.password_var,
            font=("Courier New", 14),
            bg="#f3f4f6",
            fg="#1f2937",
            relief=tk.FLAT,
            justify="center",
            state="readonly"
        )
        self.password_entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Copy button
        copy_btn = tk.Button(
            password_frame,
            text="📋",
            font=("Arial", 14),
            bg="#f3f4f6",
            fg="#4f46e5",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.copy_password
        )
        copy_btn.pack(side=tk.RIGHT, padx=10)
        
        # Strength indicator
        self.strength_frame = tk.Frame(main_frame, bg="#ffffff")
        self.strength_frame.pack(fill=tk.X, pady=(5, 20))
        
        self.strength_label = tk.Label(
            self.strength_frame,
            text="Password Strength",
            font=("Arial", 10),
            bg="#ffffff",
            fg="#6b7280"
        )
        self.strength_label.pack(anchor="w")
        
        self.strength_bar_bg = tk.Canvas(
            self.strength_frame,
            height=8,
            bg="#e5e7eb",
            highlightthickness=0
        )
        self.strength_bar_bg.pack(fill=tk.X, pady=(5, 0))
        
        self.strength_bar = self.strength_bar_bg.create_rectangle(
            0, 0, 0, 8,
            fill="#10b981",
            outline=""
        )
        
        # Length slider
        length_frame = tk.Frame(main_frame, bg="#ffffff")
        length_frame.pack(fill=tk.X, pady=(0, 20))
        
        length_label_frame = tk.Frame(length_frame, bg="#ffffff")
        length_label_frame.pack(fill=tk.X)
        
        tk.Label(
            length_label_frame,
            text="Password Length:",
            font=("Arial", 11, "bold"),
            bg="#ffffff",
            fg="#374151"
        ).pack(side=tk.LEFT)
        
        self.length_value = tk.Label(
            length_label_frame,
            text="16",
            font=("Arial", 11, "bold"),
            bg="#ffffff",
            fg="#4f46e5"
        )
        self.length_value.pack(side=tk.RIGHT)
        
        self.length_var = tk.IntVar(value=16)
        self.length_slider = ttk.Scale(
            length_frame,
            from_=8,
            to=32,
            orient=tk.HORIZONTAL,
            variable=self.length_var,
            command=self.update_length_label
        )
        self.length_slider.pack(fill=tk.X, pady=(10, 0))
        
        # Options frame
        options_frame = tk.Frame(main_frame, bg="#ffffff")
        options_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(
            options_frame,
            text="Options:",
            font=("Arial", 11, "bold"),
            bg="#ffffff",
            fg="#374151"
        ).pack(anchor="w", pady=(0, 10))
        
        # Checkboxes
        self.uppercase_var = tk.BooleanVar(value=True)
        self.lowercase_var = tk.BooleanVar(value=True)
        self.numbers_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        
        options = [
            (self.uppercase_var, "Uppercase (A-Z)"),
            (self.lowercase_var, "Lowercase (a-z)"),
            (self.numbers_var, "Numbers (0-9)"),
            (self.symbols_var, "Symbols (!@#$...)")
        ]
        
        for var, text in options:
            cb = tk.Checkbutton(
                options_frame,
                text=text,
                variable=var,
                font=("Arial", 10),
                bg="#ffffff",
                fg="#374151",
                activebackground="#ffffff",
                activeforeground="#4f46e5",
                selectcolor="#ffffff",
                cursor="hand2"
            )
            cb.pack(anchor="w", pady=5)
        
        # Generate button
        self.generate_btn = tk.Button(
            main_frame,
            text="🔄 Generate Password",
            font=("Arial", 13, "bold"),
            bg="#4f46e5",
            fg="#ffffff",
            activebackground="#4338ca",
            activeforeground="#ffffff",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.generate_password,
            padx=20,
            pady=15
        )
        self.generate_btn.pack(fill=tk.X, pady=(0, 10))
        
        # Status label
        self.status_label = tk.Label(
            main_frame,
            text="",
            font=("Arial", 10),
            bg="#ffffff",
            fg="#10b981"
        )
        self.status_label.pack()
        
        # Style configuration
        style = ttk.Style()
        style.configure("TScale", background="#ffffff")
        
    def update_length_label(self, value):
        self.length_value.config(text=str(int(float(value))))
    
    def generate_password(self):
        charset = ""
        password = ""
        
        if self.uppercase_var.get():
            charset += string.ascii_uppercase
        if self.lowercase_var.get():
            charset += string.ascii_lowercase
        if self.numbers_var.get():
            charset += string.digits
        if self.symbols_var.get():
            charset += string.punctuation
        
        if not charset:
            messagebox.showwarning("Warning", "Please select at least one option!")
            return
        
        length = int(self.length_var.get())
        
        # Ensure at least one character from each selected type
        if self.uppercase_var.get():
            password += random.choice(string.ascii_uppercase)
        if self.lowercase_var.get():
            password += random.choice(string.ascii_lowercase)
        if self.numbers_var.get():
            password += random.choice(string.digits)
        if self.symbols_var.get():
            password += random.choice(string.punctuation)
        
        # Fill remaining length
        for _ in range(length - len(password)):
            password += random.choice(charset)
        
        # Shuffle the password
        password_list = list(password)
        random.shuffle(password_list)
        password = ''.join(password_list)
        
        self.password_var.set(password)
        self.update_strength(password)
        self.status_label.config(text="")
    
    def update_strength(self, password):
        score = 0
        if len(password) >= 12:
            score += 1
        if len(password) >= 16:
            score += 1
        if any(c.islower() for c in password) and any(c.isupper() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(c in string.punctuation for c in password):
            score += 1
        
        width = self.strength_bar_bg.winfo_width()
        
        if score <= 2:
            strength = "Weak"
            color = "#ef4444"
            bar_width = width * 0.33
        elif score <= 3:
            strength = "Medium"
            color = "#eab308"
            bar_width = width * 0.66
        else:
            strength = "Strong"
            color = "#10b981"
            bar_width = width
        
        self.strength_label.config(text=f"Password Strength: {strength}")
        self.strength_bar_bg.coords(self.strength_bar, 0, 0, bar_width, 8)
        self.strength_bar_bg.itemconfig(self.strength_bar, fill=color)
    
    def copy_password(self):
        password = self.password_var.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            self.root.update()
            self.status_label.config(text="✓ Copied to clipboard!", fg="#10b981")
            self.root.after(2000, lambda: self.status_label.config(text=""))
        else:
            messagebox.showinfo("Info", "Generate a password first!")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()