from tkinter import *
import pandas as pd
import random as r
BACKGROUND_COLOR = "#B1DDC6"
current_word={}
to_learn={}



# TODO: 4. choose random word
def next_card():
    if len(to_learn) !=0:
        global current_word, flip_timer
        window.after_cancel(flip_timer)
        canvas.itemconfig(canvas_img,image= front_card)
        canvas.itemconfig(title_text,fill= 'black')
        canvas.itemconfig(word_text, fill='black')
        current_word= r.choice(to_learn)
        canvas.itemconfig(word_text,text= current_word['French'])
        canvas.itemconfig(title_text,text= "French")
        flip_timer= window.after(3000, flip_card)
    else:
        canvas.itemconfig(title_text, text= "Congrats!")
        canvas.itemconfig(word_text, text= "You are good to go")

# TODO: 5. display meaning
def flip_card():
    global current_word
    canvas.itemconfig(canvas_img, image= back_card)
    canvas.itemconfig(title_text, fill= 'white', text= 'English' )
    canvas.itemconfig(word_text, fill= 'white', text=current_word['English'])

# TODO: 6. tick option to remove from to_learn and go ahead
def is_known():
    to_learn.remove(current_word)
    next_card()

# TODO: 3. read csv to df

try:
    data= pd.read_csv("words_to_learn.csv")
except FileNotFoundError:
    original_data= pd.read_csv("french_words.csv")
    to_learn= original_data.to_dict(orient="records")
else:
    to_learn= data.to_dict(orient="records")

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

check_button= Button(image=tick, command=is_known)
check_button.grid(row=3, column=2)
cross_button= Button(image=cross,command=next_card)
cross_button.grid(row=3, column=0)

# text
title_text= canvas.create_text(400, 123, text=" ", font=('Arial', 28, 'normal'))
word_text= canvas.create_text(400, 263, text=" ", font=('Arial',40, 'italic'))


next_card()

# TODO: 7. cross option to go ahead

window.mainloop()