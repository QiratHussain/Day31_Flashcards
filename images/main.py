from tkinter import *
import pandas as pd
import random as r
# ---------------------------------------------- CONSTANTS ----------------------------------------------------------
BACKGROUND_COLOR = "#B1DDC6"
current_card={}
to_learn= {}
# --------------------------------------- MAKE FLASHCARDS -----------------------------------------------------
try:
    data= pd.read_csv("words_to_learn.csv")
except FileNotFoundError:
    original_data= pd.read_csv("french_words.csv")
    to_learn= original_data.to_dict(orient="records")
else:
    to_learn= data.to_dict(orient="records")


def is_known():
    to_learn.remove(current_card)
    data = pd.DataFrame(to_learn)
    data.to_csv("words_to_learn.csv", index=False)
    next_card()

def next_card():
    if len(to_learn)!=0:
        global current_card, flip_timer
        window.after_cancel(flip_timer)
        current_card= r.choice(to_learn)
        canvas.itemconfig(card_title, text= "French",fill= 'black' )
        canvas.itemconfig(card_word,text= current_card['French'], fill= 'black')
        canvas.itemconfig(card_bg, image= card_front)
        flip_timer= window.after(3000, flip_card)
        
    else:
        canvas.itemconfig(card_title,text= "congrats! you'r done..")
        canvas.itemconfig(card_word,text= "")
    
    

def flip_card():
    global current_card
    canvas.itemconfig(card_title,text= "English", fill= 'white')
    canvas.itemconfig(card_word,text=  current_card['English'],fill= 'white')
    canvas.itemconfig(card_bg, image= card_back)
# ---------------------------------------------- UI -----------------------------------------------------------------
window= Tk()
window.minsize(width= 800, height= 526)
window.title("Flashy")
window.config(bg= BACKGROUND_COLOR, padx=50, pady=50)
flip_timer= window.after(3000, flip_card)

canvas= Canvas(width=800, height= 526)
card_front= PhotoImage(file="card_front.png")
card_back= PhotoImage(file= "card_back.png")

card_bg= canvas.create_image((400,263) ,image= card_front)
card_title= canvas.create_text(400, 150, font=('Arial', 40, 'italic'))
card_word= canvas.create_text(400, 263,font=('Arial', 60, 'bold'))
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.grid(row=0, column=0, columnspan=2)

# ---------------------------------------------- BUTTONS ------------------------------------------------------------
cross_image= PhotoImage(file="wrong.png")
unknown_button= Button(image=cross_image, highlightthickness=0,command=next_card)
unknown_button.grid(row=1, column=0)
check_image= PhotoImage(file="tick.png")
right_button= Button(image=check_image, highlightthickness=0,command=is_known)
right_button.grid(row=1, column=1)

next_card()



window.mainloop()