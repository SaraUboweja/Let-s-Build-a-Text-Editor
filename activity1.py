import tkinter as tk
from tkinter import filedialog
window = tk.Tk()
window.title("Codingal's Text Editor")
window.geometry("600x500")
window.rowconfigure(0, weight=1)
window.columnconfigure(0, weight=1)
def open_file():
    filepath = filedialog.askopenfilename(
        title="Open File",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not filepath:
        return
    
    try:
        txt_edit.delete(1.0, tk.END)

        with open(filepath, "r") as input_file:
            text = input_file.read()
            txt_edit.insert(tk.END, text)
    except FileNotFoundError:
        message = "Error: File not found."
        show_error_message(message)
    window.title(f"Codingal's Text Editor - {filepath}")
def show_error_message(message):
    error_window = tk.Tk()
    error_window.title("Error")
    error_label = tk.Label(error_window, text=message)
    error_label.pack()
    error_window.mainloop()
def save_file():
    filepath = filedialog.asksaveasfile(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not filepath:
        return
    
    try: 
        text = txt_edit.get(1.0, tk.END)
        with open(filepath, "w") as output_file:
            output_file.write(text)
    except (IOError, OSError) as e:
        message = f"Error saving file: {e}"
        show_error_message(message)
    window.title(f"Codingal's Text Editor = {filepath}")
txt_edit = tk.Text(window)
txt_edit.pack(fill=tk.BOTH, expand=True)
fr_buttons = tk.Frame(window)
btn_open = tk.Button(fr_buttons, text="Open", command=open_file)
btn_save = tk.Button(fr_buttons, text="Save As...", command=save_file)
btn_open.pack(side=tk.LEFT, padx=5, pady=5)
btn_save.pack(side=tk.LEFT, padx=5, pady=5)
fr_buttons.pack(fill=tk.X, padx=5, pady=5) 
window.mainloop()