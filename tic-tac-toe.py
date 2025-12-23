import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")

buttons = []
current_player = "X"

def check_winner():
    win_combos = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for combo in win_combos:
        if buttons[combo[0]]['text'] == buttons[combo[1]]['text'] == buttons[combo[2]]['text'] != "":
            for i in combo:
                buttons[i].config(bg="lightgreen")

            messagebox.showinfo(
                "Tic Tac Toe",
                f"Player {buttons[combo[0]]['text']} wins!"
            )
            root.quit()

def on_click(index):
    global current_player
    if buttons[index]['text'] == "":
        buttons[index]['text'] = current_player
        check_winner()
        current_player = "O" if current_player == "X" else "X"

for i in range(9):
    btn = tk.Button(
        root,
        text="",
        font=("Arial", 20),
        width=5,
        height=2,
        command=lambda i=i: on_click(i)
    )
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

root.mainloop()
