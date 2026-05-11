import tkinter as tk
from vista.paginas import Paginas

if __name__ == "__main__":
    root = tk.Tk()
    root.title("App Sanitaria")
    root.geometry("800x600")
    Paginas(root)
    root.mainloop()