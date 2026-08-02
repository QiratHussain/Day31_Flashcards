from tkinter import *
BACKGROUND_COLOR = "#B1DDC6"

# TODO: 1. create screen
window= Tk()
window.minsize(width=800, height=526)
window.title("Flashy")
window.config(padx=50,pady=50, bg=BACKGROUND_COLOR)


# TODO: 2. set image
front_card= PhotoImage(file="card_front.png")
back_card= PhotoImage(file="card_back.png")

canvas= Canvas(width=800, height= 526, bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.create_image((400,263),image= front_card)
canvas.grid(row=1, column=1)

#buttons
tick= PhotoImage(file="tick.png")
cross= PhotoImage(file="wrong.png")

check_button= Button(image=tick)
check_button.grid(row=3, column=2)
cross_button= Button(image=cross)
cross_button.grid(row=3, column=0)

# TODO: 3. read csv to df
# TODO: 4. choose random word
# TODO: 5. display meaning
# TODO: 6. tick option to remove from to_learn and go ahead
# TODO: 7. cross option to go ahead

window.mainloop()