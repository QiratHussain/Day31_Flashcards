from tkinter import *
import pandas as pd
import random as r
BACKGROUND_COLOR = "#B1DDC6"
random_word={}




# TODO: 4. choose random word
def next_card():
    global random_word, flip_timer
    window.after_cancel(flip_timer)
    canvas.itemconfig(canvas_img,image= front_card)
    canvas.itemconfig(title_text,fill= 'black')
    canvas.itemconfig(word_text, fill='black')
    random_word= r.choice(lingo_dict)
    canvas.itemconfig(word_text,text= random_word['French'])
    canvas.itemconfig(title_text,text= "French")
    flip_timer= window.after(3000, flip_card)

# TODO: 5. display meaning
def flip_card():
    global random_word
    canvas.itemconfig(canvas_img, image= back_card)
    canvas.itemconfig(title_text, fill= 'white', text= 'English' )
    canvas.itemconfig(word_text, fill= 'white', text= random_word['English'])


# TODO: 1. create screen
window= Tk()
window.minsize(width=800, height=526)
window.title("Flashy")
window.config(padx=50,pady=50, bg=BACKGROUND_COLOR)
flip_timer= window.after(3000, flip_card)

# TODO: 2. set image
front_card= PhotoImage(file="card_front.png")
back_card= PhotoImage(file="card_back.png")

canvas= Canvas(width=800, height= 526, bg=BACKGROUND_COLOR, highlightthickness=0)
canvas_img= canvas.create_image((400,263),image= front_card)
canvas.grid(row=1, column=1)

#buttons
tick= PhotoImage(file="tick.png")
cross= PhotoImage(file="wrong.png")

check_button= Button(image=tick, command=next_card)
check_button.grid(row=3, column=2)
cross_button= Button(image=cross,command=next_card)
cross_button.grid(row=3, column=0)

# text
title_text= canvas.create_text(400, 123, text=" ", font=('Arial', 28, 'normal'))
word_text= canvas.create_text(400, 263, text=" ", font=('Arial',40, 'italic'))

# TODO: 3. read csv to df
lingo_df= pd.read_csv("french_words.csv")
lingo_dict= lingo_df.to_dict("records")

next_card()


# TODO: 6. tick option to remove from to_learn and go ahead
# TODO: 7. cross option to go ahead

window.mainloop()