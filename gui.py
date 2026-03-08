import tkinter as tk
from tkinter import messagebox, ttk
from analyzer import check_strength
from hashing import hash_password
from database import save_password, get_all_passwords

class PasswordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Secure Password Strength Analyzer")
        self.root.geometry("900x600")
        self.root.configure(bg="#2b2b3b")  # Dark base

        # Title
        title = tk.Label(root, text="🔐 Password Strength Analyzer", font=("Roboto", 24, "bold"),
                         bg="#2b2b3b", fg="#ffffff")
        title.pack(pady=15)

        # Password Entry Frame
        entry_frame = tk.Frame(root, bg="#2b2b3b")
        entry_frame.pack(pady=10)

        tk.Label(entry_frame, text="Enter Password:", font=("Roboto", 14), bg="#2b2b3b", fg="#ffffff").grid(row=0, column=0, padx=5, pady=5)
        self.password_entry = tk.Entry(entry_frame, show="*", width=35, font=("Roboto", 14))
        self.password_entry.grid(row=0, column=1, padx=5, pady=5)

        # Buttons Frame
        btn_frame = tk.Frame(root, bg="#2b2b3b")
        btn_frame.pack(pady=10)

        self.check_btn = tk.Button(btn_frame, text="Check Strength", bg="#4CAF50", fg="white", width=15, font=("Roboto", 12, "bold"), command=self.analyze)
        self.check_btn.grid(row=0, column=0, padx=5)

        self.save_btn = tk.Button(btn_frame, text="Save Securely", bg="#2196F3", fg="white", width=15, font=("Roboto", 12, "bold"), command=self.save)
        self.save_btn.grid(row=0, column=1, padx=5)

        self.clear_btn = tk.Button(btn_frame, text="Clear", bg="#f44336", fg="white", width=15, font=("Roboto", 12, "bold"), command=self.clear)
        self.clear_btn.grid(row=0, column=2, padx=5)

        # Password Strength Bar
        self.strength_var = tk.DoubleVar()
        self.progress = ttk.Progressbar(root, orient="horizontal", length=600, mode="determinate", variable=self.strength_var)
        self.progress.pack(pady=10)

        self.result_label = tk.Label(root, text="", font=("Roboto", 16, "bold"), bg="#2b2b3b", fg="#ffffff")
        self.result_label.pack(pady=5)

        # Saved Passwords Frame
        saved_frame = tk.LabelFrame(root, text="Saved Password Hashes", font=("Roboto", 14, "bold"),
                                    bg="#2b2b3b", fg="#ffffff", padx=10, pady=10)
        saved_frame.pack(pady=15, fill="both", expand=True)

        self.password_listbox = tk.Listbox(saved_frame, font=("Courier", 12), bg="#1e1e2e", fg="#ffffff",
                                           selectbackground="#4CAF50", selectforeground="#ffffff")
        self.password_listbox.pack(padx=5, pady=5, fill="both", expand=True)

        # Scrollbar
        scrollbar = tk.Scrollbar(self.password_listbox, command=self.password_listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.password_listbox.config(yscrollcommand=scrollbar.set)

        self.load_saved_passwords()

    def analyze(self):
        password = self.password_entry.get()
        if not password:
            messagebox.showwarning("Input Error", "Please enter a password!")
            return

        strength, score = check_strength(password)
        if strength == "Weak":
            color = "#f44336"
            self.strength_var.set(33)
        elif strength == "Moderate":
            color = "#FF9800"
            self.strength_var.set(66)
        else:
            color = "#4CAF50"
            self.strength_var.set(100)

        self.result_label.config(text=f"Strength: {strength} (Score: {score})", fg=color)

    def save(self):
        password = self.password_entry.get()
        if not password:
            messagebox.showwarning("Input Error", "Please enter a password!")
            return

        hashed = hash_password(password)
        save_password(hashed)
        messagebox.showinfo("Success", "Password saved securely!")
        self.load_saved_passwords()
        self.clear()

    def clear(self):
        self.password_entry.delete(0, tk.END)
        self.result_label.config(text="")
        self.strength_var.set(0)

    def load_saved_passwords(self):
        self.password_listbox.delete(0, tk.END)
        passwords = get_all_passwords()
        for idx, pwd in enumerate(passwords, start=1):
            self.password_listbox.insert(tk.END, f"{idx}. {pwd[0]}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()