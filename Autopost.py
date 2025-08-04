import tkinter as tk
from tkinter import scrolledtext, LabelFrame

# Function to generate the event posts
def generate_posts(city, location):
    times = "9:00 A.M to 6:00 P.M"  # Common time for all posts
    posts = [
        ("6 P.M day before sale", f"Hey {city}! We are very excited to see you all for tomorrow's event! We will be there from {times} at {location}. Ribeye’s, Steak, Seafood, and tons more! Come see us!"),
        ("7:00 A.M on Day one", f"{city} we are setting up for today's event we will be there from {times} at {location}. Come on down and see us and get loaded up and stocked up on Chicken, Steak, Seafood, Pork, Ribeye’s and tons of other great deals. We'll have our world-famous Family bundles at BOGO prices so don't miss out, come see us today!"),
        ("7:00 A.M on Day 2", f"{city} we are restocked and heading your way for today's event we will be there from {times} at {location}. So if you're in the market for Chicken, Steak, Pork, Seafood, Ribeye’s, and tons more then you better get down here and check us out before we sell out for the day."),
        ("2 P.M on day one", f"Hey y'all we're still here and we got plenty of awesome deals. Come on down and see us before we leave. we'll be here until 6:00 P.M at {location}"),
        ("2 P.M on Last day", f"Hey y'all we're still here and we got plenty of awesome deals. Come on down and see us before we leave IT’S THE LAST DAY we'll be here until 6:00 P.M at {location}")
    ]
    return posts

# Setup the GUI
root = tk.Tk()
root.title("Autopost Gen")
root.geometry("800x600")  # Set the window size to 800x600 pixels

# Labels and Entries for input
tk.Label(root, text="City Name:").grid(row=0, column=0)
city_entry = tk.Entry(root)
city_entry.grid(row=0, column=1)

tk.Label(root, text="Event Location:").grid(row=1, column=0)
location_entry = tk.Entry(root)
location_entry.grid(row=1, column=1)

# Function to handle the button click
def on_submit():
    city = city_entry.get()
    location = location_entry.get()
    posts = generate_posts(city, location)
    for i, (time, post) in enumerate(posts):
        # Each post in a separate non-editable text box with a label
        frame = LabelFrame(root, text=time, fg='darkblue', font=('Arial', 12, 'bold'))
        frame.grid(row=i + 3, columnspan=2, sticky='ew', padx=5, pady=5, ipadx=5, ipady=5)
        text_box = scrolledtext.ScrolledText(frame, width=70, height=4, wrap=tk.WORD)
        text_box.insert(tk.END, post)
        text_box.config(state='disabled')  # make text box non-editable
        text_box.pack()

# Submit button
submit_button = tk.Button(root, text="Generate Posts", command=on_submit)
submit_button.grid(row=2, columnspan=2)

root.mainloop()
