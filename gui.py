import tkinter as tk
from tkinter import filedialog, ttk
from lexer import lexer   # ✅ Importing core logic

def open_file():
    file_path = filedialog.askopenfilename(filetypes=[("C Files", "*.c")])
    if file_path:
        with open(file_path, "r") as f:
            code = f.read()

        tokens = lexer(code)

        # Clear table
        for row in tree.get_children():
            tree.delete(row)

        # Insert new data
        for token, ttype, line in tokens:
            tree.insert("", "end", values=(token, ttype, line))


# -----------------------------
# GUI WINDOW
# -----------------------------
root = tk.Tk()
root.title("Lexer Analyzer")
root.geometry("750x450")

# Button
btn = tk.Button(root, text="Open .c File", command=open_file)
btn.pack(pady=10)

# Table
tree = ttk.Treeview(root, columns=("Token", "Type", "Line"), show="headings")

tree.heading("Token", text="Token")
tree.heading("Type", text="Type")
tree.heading("Line", text="Line")

tree.column("Token", width=150)
tree.column("Type", width=150)
tree.column("Line", width=80)

tree.pack(fill="both", expand=True)

root.mainloop()