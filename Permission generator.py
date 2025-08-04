import tkinter as tk
from tkinter import font

# Function to generate the permission letter
def generate_letter(store_name, store_address, phone_number, sale_dates):
    letter_body = f"""{store_name}
{store_address}
Phone: {phone_number}

To Whom It May Concern,

Kenston Farms is authorized to conduct a meat sale at {store_name} through the dates of {sale_dates}, and has authorization to use the restroom facilities. Kenston Farms is required to obtain all necessary permits and/or licenses and maintain insurance coverage for the duration of the event.

Thank you,

STORE MGMT SIGNATURE_____________________________"""
    
    return letter_body

# Setup the GUI
root = tk.Tk()
root.title("Permission Letter Generator")
root.configure(bg='black')

# Custom font for the title
custom_font = font.Font(family="Helvetica", size=20, weight="bold")

# Title label
title_label = tk.Label(root, text="Permission Letter Generator", font=custom_font, bg='black', fg='white')
title_label.grid(row=0, columnspan=2)

# Labels and Entriesa
tk.Label(root, text="Store Name", bg='black', fg='white').grid(row=1)
store_entry = tk.Entry(root)
store_entry.grid(row=1, column=1)

tk.Label(root, text="Store Address", bg='black', fg='white').grid(row=2)
address_entry = tk.Entry(root)
address_entry.grid(row=2, column=1)

tk.Label(root, text="Phone Number", bg='black', fg='white').grid(row=3)
phone_entry = tk.Entry(root)
phone_entry.grid(row=3, column=1)

tk.Label(root, text="Sale Dates", bg='black', fg='white').grid(row=4)
sale_dates_entry = tk.Entry(root)
sale_dates_entry.grid(row=4, column=1)

# Function to handle the button click
def on_submit():
    store_name = store_entry.get()
    store_address = address_entry.get()
    phone_number = phone_entry.get()
    sale_dates = sale_dates_entry.get()
    letter_content = generate_letter(store_name, store_address, phone_number, sale_dates)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, letter_content)

# Submit button
submit_button = tk.Button(root, text="Generate Letter", command=on_submit)
submit_button.grid(row=5, columnspan=2)

# Text area to display the generated letter
output_text = tk.Text(root, height=10, width=80)
output_text.grid(row=6, columnspan=2)

root.mainloop()
