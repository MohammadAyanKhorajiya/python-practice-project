import tkinter as tk 
# aa ek gui and graphical interface bnava mate use thay che
from time import strftime
# aa time ne string ma convert karva mate use thay che

root = tk.Tk() # aa main window create thay che
root.title("Digital Clock")

def time():
    string = strftime("%H:%M:%S %p \n %D")
    label.config(text=string)
    label.after(1000,time)

label = tk.Label(root, font=("verdana",50,'bold'), background='lightgreen', foreground="white")
label.pack(anchor="center")

time()
root.mainloop() # aa main loop che je application ne run karva mate use thay che
