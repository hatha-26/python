import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        price = float(entry_price.get())
        discount = float(entry_discount.get())
        quantity = float(entry_quantity.get())

        if not (0 <= discount <= 100):
            messagebox.showerror("Error", "Diskon harus antara 0-100%")
            return

        discount_amount = price * (discount / 100)
        final_price = (price - discount_amount) * quantity

        label_result.config(
            text=f"Final Price: Rp {final_price:,.2f}",
            fg="green"
        )
    except ValueError:
        messagebox.showerror("Error", "Masukkan angka yang valid!")

# Setup window
root = tk.Tk()
root.title("Discount Calculator")
root.geometry("400x350")
root.resizable(False, False)

# Widgets
tk.Label(root, text="Original Price:", font=("Geist", 11)).pack(pady=(20, 2))
entry_price = tk.Entry(root, width=30, font=("Geist", 11), highlightthickness=0.5, highlightbackground="gray")
entry_price.pack()

tk.Label(root, text="Discount (%):", font=("Geist", 11)).pack(pady=(10, 2))
entry_discount = tk.Entry(root, width=30, font=("Geist", 11), highlightthickness=0.5, highlightbackground="gray")
entry_discount.pack()

tk.Label(root, text="Quantity:", font=("Arial", 11)).pack(pady=(10, 2))
entry_quantity = tk.Entry(root, width=30, font=("Geist", 11), highlightthickness=0.5, highlightbackground="gray")
entry_quantity.insert(0, "1")
entry_quantity.pack()

tk.Button(root, text="Calculate", command=calculate,
          width=15, font=("Geist", 11)).pack(pady=20)

label_result = tk.Label(root, text="", font=("Geist", 12, "bold"))
label_result.pack()

root.mainloop()