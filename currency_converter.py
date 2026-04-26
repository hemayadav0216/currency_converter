import tkinter as tk
from tkinter import messagebox

# ------------------------------
# Currency Exchange Rates
# -------------------------------
rates = {
    "USD": 1,
    "INR": 83.12,
    "EUR": 0.92,
    "GBP": 0.78,
    "JPY": 150.25,
    "AUD": 1.52,
    "CAD": 1.36
}

# Currency Symbols
symbols = {
    "USD": "$",
    "INR": "₹",
    "EUR": "€",
    "GBP": "£",
    "JPY": "¥",
    "AUD": "A$",
    "CAD": "C$"
}

# Currency Full Names
currency_names = {
    "USD": "US Dollar",
    "INR": "Indian Rupee",
    "EUR": "Euro",
    "GBP": "British Pound",
    "JPY": "Japanese Yen",
    "AUD": "Australian Dollar",
    "CAD": "Canadian Dollar"
}

# Dropdown display format
currency_display = {
    f"{code} - {currency_names[code]}": code
    for code in rates.keys()
}

# List to store history
history = []

# -------------------------------
# Convert Function
# -------------------------------
def convert_currency():

    try:
        amount = float(amount_entry.get())

        from_curr = currency_display[from_currency.get()]
        to_curr = currency_display[to_currency.get()]

        usd = amount / rates[from_curr]
        result = usd * rates[to_curr]

        result = round(result,2)

        symbol = symbols[to_curr]

        result_label.config(
            text=f"Converted Amount: {symbol}{result} {to_curr}"
        )

        status_label.config(text="Conversion Successful")

        save_history(amount, from_curr, to_curr, result)

    except:
        messagebox.showerror("Error","Please enter a valid number")

# -------------------------------
# Save Conversion History
# -------------------------------
def save_history(amount, from_c, to_c, result):

    record = f"{amount} {from_c} → {result} {to_c}"

    history.append(record)

    history_listbox.insert(tk.END, record)

# -------------------------------
# Clear Input Fields
# -------------------------------
def clear_fields():

    amount_entry.delete(0, tk.END)

    result_label.config(text="")

    status_label.config(text="Fields Cleared")

# -------------------------------
# Swap Currencies
# -------------------------------
def swap_currencies():

    from_val = from_currency.get()
    to_val = to_currency.get()

    from_currency.set(to_val)
    to_currency.set(from_val)

    status_label.config(text="Currencies Swapped")

# -------------------------------
# Show Project Info
# -------------------------------
def show_info():

    messagebox.showinfo(
        "About Project",
        "Currency Converter\n\nDeveloped using Python and Tkinter.\nSupports multiple currencies and history tracking."
    )

# -------------------------------
# Main Window
# -------------------------------
root = tk.Tk()

root.title("Currency Converter System")

root.geometry("500x520")

root.configure(bg="#eaf4ff")

# -------------------------------
# Title
# -------------------------------
title = tk.Label(
    root,
    text="Currency Converter",
    font=("Arial",18,"bold"),
    bg="#eaf4ff"
)

title.pack(pady=10)

# -------------------------------
# Amount Input
# -------------------------------
tk.Label(
    root,
    text="Enter Amount",
    bg="#eaf4ff"
).pack()

amount_entry = tk.Entry(root, width=20)

amount_entry.pack(pady=5)

# -------------------------------
# From Currency
# -------------------------------
tk.Label(
    root,
    text="From Currency",
    bg="#eaf4ff"
).pack()

from_currency = tk.StringVar(value="USD - US Dollar")

tk.OptionMenu(root, from_currency, *currency_display.keys()).pack()

# -------------------------------
# To Currency
# -------------------------------
tk.Label(
    root,
    text="To Currency",
    bg="#eaf4ff"
).pack()

to_currency = tk.StringVar(value="INR - Indian Rupee")

tk.OptionMenu(root, to_currency, *currency_display.keys()).pack()

# -------------------------------
# Buttons Frame
# -------------------------------
button_frame = tk.Frame(root, bg="#eaf4ff")

button_frame.pack(pady=10)

convert_btn = tk.Button(
    button_frame,
    text="Convert",
    command=convert_currency,
    bg="#4CAF50",
    fg="white",
    width=10
)

convert_btn.grid(row=0,column=0,padx=5)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields,
    width=10
)

clear_btn.grid(row=0,column=1,padx=5)

swap_btn = tk.Button(
    button_frame,
    text="Swap",
    command=swap_currencies,
    width=10
)

swap_btn.grid(row=0,column=2,padx=5)

# -------------------------------
# Result Display
# -------------------------------
result_label = tk.Label(
    root,
    text="",
    font=("Arial",14,"bold"),
    bg="#eaf4ff"
)

result_label.pack(pady=10)

# -------------------------------
# Status Bar
# -------------------------------
status_label = tk.Label(
    root,
    text="Ready",
    bg="#d9e6ff",
    anchor="w"
)

status_label.pack(fill="x", side="bottom")

# -------------------------------
# History Section
# -------------------------------
tk.Label(
    root,
    text="Conversion History",
    font=("Arial",12,"bold"),
    bg="#eaf4ff"
).pack()

history_listbox = tk.Listbox(root, height=6, width=40)

history_listbox.pack(pady=5)

# -------------------------------
# Menu Bar
# -------------------------------
menu_bar = tk.Menu(root)

help_menu = tk.Menu(menu_bar, tearoff=0)

help_menu.add_command(label="About", command=show_info)

menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

# -------------------------------
# Run Application
# -------------------------------
root.mainloop()
