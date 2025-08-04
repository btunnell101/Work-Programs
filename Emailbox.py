import tkinter as tk
from tkinter import font

# Function to generate the email content and subject
def generate_email(city, state, spot_detail):
    if not spot_detail:  # Default to private property if spot_detail is blank
        spot_detail = "private property"
        subject = f"Inquiry on Hosting a Retail Sale in {city} (Private Property)"
    else:
        subject = f"Inquiry on Hosting a Retail Sale in {city} ({spot_detail})"

    email_body = f"""I hope this message finds you well. My name is Brandon, and I’m reaching out on behalf of Kenston Farms, a steak retail company based in Pelham, AL. We specialize in short-term retail sales events that drive customer traffic and create visibility for local businesses.\n\nWe are interested in setting up for 4-5 days on {spot_detail} within {city}, {state}, with written permission from the property owner. Typically, we partner with businesses like Tractor Supply, Advance Auto Parts, Ace Hardware, and similar establishments, where we set up in their parking lots. However, this sale would take place exclusively on private property in compliance with all local regulations.\n\nEvent Details:\n• Duration: 4-5 days, primarily over a weekend.\n• Setup: Refrigerated truck and a 10x10 tent, fire code compliant. Does not exceed 100Sqft\n• Space Required: 4-5 parking spaces.\n• Customer Traffic: Typically 5-7 customers per hour.\n• Insurance: We carry full liability insurance.\n\nWe exclusively sell USDA-inspected, prepackaged frozen steak products, and no food is prepared or cooked on-site. Our events are professional, well-organized, and minimally disruptive to the surrounding area.\n\nCould you please inform us of the necessary permits and the average turnaround time for approval in {city}? Most municipalities typically license us as an itinerant/transient vendor. Understanding the timeline will help us plan and advertise effectively.\n\nThank you for considering our request. I look forward to your response.\nWarm regards,"""
    
    return email_body, subject

# Setup the GUI
root = tk.Tk()
root.title("EMAILBOX")
root.configure(bg='black')

# Custom font for the title
custom_font = font.Font(family="Helvetica", size=20, weight="bold")

# Title label
title_label = tk.Label(root, text="Bran's Email Box", font=custom_font, bg='black', fg='white')
title_label.grid(row=0, columnspan=2)

# Labels and Entries
tk.Label(root, text="City", bg='black', fg='white').grid(row=1)
city_entry = tk.Entry(root)
city_entry.grid(row=1, column=1)

tk.Label(root, text="State", bg='black', fg='white').grid(row=2)
state_entry = tk.Entry(root)
state_entry.grid(row=2, column=1)

tk.Label(root, text="Spot Detail", bg='black', fg='white').grid(row=3)
spot_entry = tk.Entry(root)
spot_entry.grid(row=3, column=1)

# Function to handle the button click
def on_submit():
    city = city_entry.get()
    state = state_entry.get()
    spot_detail = spot_entry.get()
    email_content, subject = generate_email(city, state, spot_detail)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, email_content)
    subject_text.delete("1.0", tk.END)
    subject_text.insert(tk.END, subject)

# Submit button
submit_button = tk.Button(root, text="Submit", command=on_submit)
submit_button.grid(row=4, columnspan=2)

# Text area for the subject line
subject_text = tk.Text(root, height=1, width=80)
subject_text.grid(row=5, columnspan=2)

# Text area to display the generated email
output_text = tk.Text(root, height=20, width=80)
output_text.grid(row=6, columnspan=2)

root.mainloop()
