import tkinter as tk
from gui import PasswordApp

def main():
    root = tk.Tk()
    root.title("Password Strength Analyzer")
    root.geometry("400x400")
    app = PasswordApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()