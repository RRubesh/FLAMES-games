import tkinter as tk
from tkinter import messagebox

def calculate_flames():
    name1 = entry1.get().lower().replace(" ", "")
    name2 = entry2.get().lower().replace(" ", "")

    if not name1 or not name2:
        messagebox.showwarning("Input Error", "Please enter both names")
        return

    list1 = list(name1)
    list2 = list(name2)

    # Remove common characters
    for char in name1:
        if char in list2:
            list1.remove(char)
            list2.remove(char)

    count = len(list1) + len(list2)

    if count == 0:
        result_label.config(text="Result: Siblings ❤️")
        return

    flames = ["F", "L", "A", "M", "E", "S"]

    while len(flames) > 1:
        index = (count % len(flames)) - 1
        if index >= 0:
            flames = flames[index + 1:] + flames[:index]
        else:
            flames = flames[:len(flames) - 1]

    result_map = {
        "F": "Friends 🤝",
        "L": "Love ❤️",
        "A": "Affection 😊",
        "M": "Marriage 💍",
        "E": "Enemies 😈",
        "S": "Siblings 👨‍👩‍👧"
    }

    result_label.config(text="Result: " + result_map[flames[0]])

# ---------------- UI ---------------- #

root = tk.Tk()
root.title("🔥 FLAMES Game 🔥")
root.geometry("400x350")
root.resizable(False, False)

title = tk.Label(root, text="FLAMES Game", font=("Arial", 20, "bold"))
title.pack(pady=10)

tk.Label(root, text="Enter Name 1").pack()
entry1 = tk.Entry(root, font=("Arial", 14))
entry1.pack(pady=5)

tk.Label(root, text="Enter Name 2").pack()
entry2 = tk.Entry(root, font=("Arial", 14))
entry2.pack(pady=5)

tk.Button(root, text="Calculate FLAMES", font=("Arial", 14),
          bg="orange", command=calculate_flames).pack(pady=15)

result_label = tk.Label(root, text="Result: ", font=("Arial", 16, "bold"))
result_label.pack(pady=10)

root.mainloop()
