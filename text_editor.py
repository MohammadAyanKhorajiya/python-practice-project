import tkinter as tk
from tkinter import messagebox, filedialog

def new_file():
    text.delete(1.0, tk.END)
    
def open_file():
    filt_path = filedialog.askopenfilename(defaukltextension=".txt", filetype  =[("Text Documents","*.txt"), ("All Files","*.*")])
    if filt_path:
        with open(filt_path, "r") as file:
            read = file.read()
            text.delete(1.0, tk.END)
            text.insert(tk.END, read)
            
def save_file():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetype  =[("Text Documents","*.txt"), ("All Files","*.*")])
    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get(1.0, tk.END))   
            messagebox.showinfo("Save File", "File Saved Successfully!")

root = tk.Tk()
root.title("Simple Text Editor")
text = tk.Text(root, wrap='word', font=("Arial", 12))     
root.geometry("800x600")
text.pack(expand=1, fill='both')       

menu = tk.Menu(root)
root.config(menu=menu)
file_menu = tk.Menu(menu)
menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)  
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()   
file_menu.add_command(label="Exit", command=root.quit)

text = tk.Text(root, wrap='word', font=("Arial", 12), fg="black", bg="white")
text.pack(expand=tk.YES, fill=tk.BOTH)

root.mainloop()
           