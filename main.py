# main.py
from giao_dien.gui import GiaoDienChinh 
import tkinter as tk
if __name__ == "__main__":
    root = tk.Tk()
    app = GiaoDienChinh(root)
    root.mainloop()