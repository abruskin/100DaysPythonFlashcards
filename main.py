from tkinter import *
import pandas as pd
from random import choice

from pandas.core.interchange.dataframe_protocol import DataFrame

BACKGROUND_COLOR = "#B1DDC6"
#Getting words from CSV
def setup():
    global to_learn
    try:
        with open("data/to_learn.csv") as f:
            data = pd.read_csv("data/to_learn.csv")
    except FileNotFoundError:
        data = pd.read_csv('data/french_words.csv')
    finally:
        to_learn=data.to_dict(orient="records")
        return to_learn



def new_card():
    global current_card, flip_timer, to_learn
    current_card=choice(to_learn)
    window.after_cancel(flip_timer)
    canvas.itemconfig(canvas_image, image=card_front_img)
    canvas.itemconfig(word_placeholder, text=current_card["French"], fill="black")
    canvas.itemconfig(language_title, text="French", fill="black")
    flip_timer=window.after(3000, flip_card)

def flip_card():

    canvas.itemconfig(canvas_image, image=card_back_img)
    canvas.itemconfig(language_title, text="English", fill="white")
    canvas.itemconfig(word_placeholder, text=current_card["English"], fill="white")

def known_word():
    global current_card, to_learn
    to_learn.remove(current_card)
    new_card()

def write_to_csv():
    global to_learn
    df2=pd.DataFrame.from_dict(to_learn)
    df2.to_csv("data/to_learn.csv", index=False)
#UI-------------
window=Tk()
window.title("Flashy")
window.config(padx=50,  pady=50)
window.config(background=BACKGROUND_COLOR)
current_card={}



canvas=Canvas(width=800, height=526,  highlightthickness=0, borderwidth=0, background=BACKGROUND_COLOR)
card_front_img=PhotoImage(file="images/card_front.png")
card_back_img=PhotoImage(file="images/card_back.png")
canvas_image=canvas.create_image(400, 526/2, image=card_front_img)
language_title = canvas.create_text(400, 150,  fill="black", font=("Arial", 40, "italic"))
word_placeholder=canvas.create_text(400, 263,  fill="black", font=("Arial", 60, "bold"))
canvas.grid(row=0, column=0, columnspan=2)

flip_timer=window.after(3000, flip_card)

no_image=PhotoImage(file="images/wrong.png")
no_button=Button(image=no_image, highlightthickness=0, borderwidth=0, command=new_card)
no_button.grid(row=1, column=0)

yes_image=PhotoImage(file="images/right.png")
yes_button=Button(image=yes_image, highlightthickness=0, borderwidth=0, command=known_word)
yes_button.grid(row=1, column=1)

setup()
new_card()
window.mainloop()
write_to_csv()


