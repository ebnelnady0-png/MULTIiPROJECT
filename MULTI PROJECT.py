import tkinter as tk
from tkinter import ttk, messagebox


root = tk.Tk()
root.title("نافذه")
root.geometry("300x200")


mybutton1 = tk.Button(root, text="FIRST BUTTON", bg="RED", fg="GREEN")
mybutton1.pack(pady=10)


mybutton2 = ttk.Button(root, text=" second button ")
mybutton2.pack()


spinbox = tk.Spinbox(root)
text = tk.Text(root)
canvas = tk.Canvas(root)
listbox = tk.Listbox(root)

combobox = ttk.Combobox(root)
treeview = ttk.Treeview(root)
separator = ttk.Separator(root)
notebook = ttk.Notebook(root)
root.mainloop()

#MAHMOUD WALID ELNADY