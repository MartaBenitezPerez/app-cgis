import tkinter as tk
from vista.paginas import Paginas

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Medical Manager v5.0")
    root.geometry("1100x850")
    app = Paginas(root)
    root.mainloop()