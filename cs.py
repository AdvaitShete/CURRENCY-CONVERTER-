from tkinter import *
from tkinter import ttk, messagebox

exchange_rates = {
    'USD': {'INR': 83.0, 'EUR': 0.92, 'JPY': 146.5},
    'INR': {'USD': 0.012, 'EUR': 0.011, 'JPY': 1.76},
    'EUR': {'USD': 1.09, 'INR': 90.0, 'JPY': 159.3},
    'JPY': {'USD': 0.0068, 'INR': 0.57, 'EUR': 0.0063}
}

currencies = list(exchange_rates.keys())

def convert():
    try:
        amount = float(entry_amount.get())
        from_curr = combo_from.get()
        to_curr = combo_to.get()

        if from_curr == to_curr:
            messagebox.showinfo("Info", "Source and Target currencies are the same.")
            return

        if from_curr in exchange_rates and to_curr in exchange_rates[from_curr]:
            rate = exchange_rates[from_curr][to_curr]
            result = amount * rate
            result_label.config(
                text=f"{round(result, 2)} {to_curr}",
                fg="white",         
                bg="#4caf50"         
            )
        else:
            messagebox.showerror("Conversion Error", "Conversion rate not available.")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid amount.")

root = Tk()
root.title("Offline Currency Converter")
root.geometry("400x300")
root.config(bg="#fffde7")

Label(root, text="Currency Converter", font=("Helvetica", 18, "bold"), bg="#fffde7").pack(pady=10)

Label(root, text="Amount:", font=("Arial", 12), bg="#fffde7").pack()
entry_amount = Entry(root, font=("Arial", 12), justify="center")
entry_amount.pack(pady=5)

Label(root, text="From Currency:", font=("Arial", 12), bg="#fffde7").pack()
combo_from = ttk.Combobox(root, values=currencies, font=("Arial", 12), state="readonly")
combo_from.pack(pady=5)
combo_from.set(currencies[0])

Label(root, text="To Currency:", font=("Arial", 12), bg="#fffde7").pack()
combo_to = ttk.Combobox(root, values=currencies, font=("Arial", 12), state="readonly")
combo_to.pack(pady=5)
combo_to.set(currencies[1])

Button(root, text="Convert", command=convert, font=("Arial", 12), bg="#43a047", fg="white").pack(pady=10)

result_label = Label(root, text="", font=("Arial", 14, "bold"), bg="#fffde7")
result_label.pack(pady=10, ipadx=10, ipady=5)

root.mainloop()