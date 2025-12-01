import tkinter as tk
from tkinter import messagebox
import random

def validate_int(value, name):
    try:
        return int(value)
    except:
        raise ValueError(f"{name} musí byť celé číslo.")

def generate():
    try:
        N = validate_int(entry_N.get(), "N")
        A = validate_int(entry_A.get(), "A")
        B = validate_int(entry_B.get(), "B")
    except ValueError as e:
        messagebox.showerror("Chyba", str(e))
        return

    if A > B:
        A, B = B, A

    numbers = [random.randint(A, B) for _ in range(N)]

    pos = sum(1 for x in numbers if x > 0)
    zeros = sum(1 for x in numbers if x == 0)
    neg = sum(1 for x in numbers if x < 0)

    label_result.config(text=f"Kladné: {pos}\nNuly: {zeros}\nZáporné: {neg}")

    draw_graph(pos, zeros, neg)

def draw_graph(pos, zeros, neg):
    canvas.delete("all")

    values = [pos, zeros, neg]
    labels = ["Kladné", "Nuly", "Záporné"]
    colors = ["green", "gray", "red"]

    max_val = max(values) if max(values) > 0 else 1
    bar_width = 80
    spacing = 50
    x_start = 40

    for i, val in enumerate(values):
        height = int((val / max_val) * 200)
        x1 = x_start + i * (bar_width + spacing)
        y1 = 250 - height
        x2 = x1 + bar_width
        y2 = 250

        canvas.create_rectangle(x1, y1, x2, y2, fill=colors[i])
        canvas.create_text((x1 + x2) / 2, y1 - 10, text=str(val))
        canvas.create_text((x1 + x2) / 2, 260, text=labels[i])

# --- GUI ---
root = tk.Tk()
root.title("Generátor čísel")

tk.Label(root, text="N:").pack()
entry_N = tk.Entry(root)
entry_N.pack()
entry_N.insert(0, "20")

tk.Label(root, text="A:").pack()
entry_A = tk.Entry(root)
entry_A.pack()
entry_A.insert(0, "-10")

tk.Label(root, text="B:").pack()
entry_B = tk.Entry(root)
entry_B.pack()
entry_B.insert(0, "10")

tk.Button(root, text="Generuj", command=generate).pack(pady=5)

label_result = tk.Label(root, text="")
label_result.pack()

canvas = tk.Canvas(root, width=400, height=300, bg="white")
canvas.pack()

root.mainloop()
