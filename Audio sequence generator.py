import tkinter as tk
from tkinter import filedialog, messagebox
from pydub import AudioSegment
import os

def is_valid_audio(file):
    try:
        audio = AudioSegment.from_file(file)
        return True
    except Exception as e:
        return False

def select_files():
    files = filedialog.askopenfilenames(filetypes=[("Audio Files", "*.mp3;*.wav")])
    if len(files) > 25:
        messagebox.showwarning("Limit Exceeded", "You can only select up to 25 files.")
        return
    for file in files:
        if is_valid_audio(file):
            listbox.insert(tk.END, file)  # Append valid files in selected order
        else:
            messagebox.showwarning("Invalid File", f"{file} is not a valid audio file and was skipped.")

def generate_sequence():
    files = listbox.get(0, tk.END)
    if not files:
        messagebox.showerror("Error", "No valid files selected.")
        return
    
    output_audio = AudioSegment.silent(duration=0)
    fade_duration = 2000  # 2 seconds fade duration
    
    for i, file in enumerate(files):
        try:
            audio = AudioSegment.from_file(file)
            audio = audio.normalize()
        except Exception as e:
            messagebox.showwarning("File Skipped", f"Could not process {file}. Skipping.\nError: {e}")
            continue  # Skip this file
        
        if i > 0:
            audio = audio.fade_in(fade_duration)
            output_audio = output_audio.fade_out(fade_duration)
        
        output_audio += audio
    
    output_file = filedialog.asksaveasfilename(defaultextension=".mp3", filetypes=[("MP3 Files", "*.mp3")])
    if output_file:
        try:
            output_audio.export(output_file, format="mp3")
            messagebox.showinfo("Success", "Audio sequence generated successfully!")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export audio: {e}")

def clear_list():
    listbox.delete(0, tk.END)

root = tk.Tk()
root.title("Bran's Audio Cycle Sequence Generator")
root.configure(bg="black")
root.geometry("600x500")

title_label = tk.Label(root, text="Bran's Audio Cycle Sequence Generator", fg="white", bg="black", font=("Arial", 20, "bold"))
title_label.pack(pady=10)

listbox = tk.Listbox(root, width=80, height=15, bg="black", fg="white")
listbox.pack(pady=10)

btn_select = tk.Button(root, text="Select Files", command=select_files, bg="gray", fg="white", width=20)
btn_select.pack(pady=5)

btn_generate = tk.Button(root, text="Generate Sequence", command=generate_sequence, bg="gray", fg="white", width=20)
btn_generate.pack(pady=5)

btn_clear = tk.Button(root, text="Clear List", command=clear_list, bg="gray", fg="white", width=20)
btn_clear.pack(pady=5)

root.mainloop()
