
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

# ---------------------------- TIMER RESET ------------------------------- # 

# ---------------------------- TIMER MECHANISM ------------------------------- # 

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
import time


# ---------------------------- UI SETUP ------------------------------- #

from tkinter import *

window = Tk()
window.title("Pomodoro")
window.config(padx=100, height=50, bg=YELLOW)

# def say_something(thing):
#     print(thing)
# window.after(10000,say_something,"Hello")

# def count_down(count):
#     seconds = count
#     minutes = 0
#     if count > 10:
#         minutes+=1
#         count=0
#
#
#
#
#
#
#     canvas.itemconfig(timer_text, text=f"{minutes}:{seconds}")
#     window.after(1000, count_down, count+1)
REP_COUNTER = 0
WORK_MINUTES = 0
WORK_BREAK = 0

def sec_count(count=59):
    seconds =  count

    if count <= 0 :
        count =60

    canvas.itemconfig(sec_text,text=f"{seconds:02}")
    window.after(1000,sec_count,count-1)

def min_count(min = WORK_MIN):
    minutes = min
    canvas.itemconfig(min_text,text=f"{minutes:02}")
    window.after(60000, min_count,min-1)








def check_mark_adder(checks):
    checks += "✅"
    Check_mark_label.config(text=checks)
    window.after(25*60000, check_mark_adder, checks)




def start():
    sec_count()
    min_count()
    check_mark_adder("")







canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file='tomato.png')
canvas.create_image(100,112, image=tomato_img)
sec_text = canvas.create_text(145,130, text="00", fill='white',font=(FONT_NAME,35,"bold"))

colon_separation = canvas.create_text(112,130, text=":", fill='white',font=(FONT_NAME,35,"bold"))

min_text = canvas.create_text(80,130, text="00", fill='white',font=(FONT_NAME,35,"bold"))


canvas.grid(row=2,column=2)

Timer_label = Label(text="Timer", fg=GREEN)
Timer_label.grid(row=1,column=2)
Start_button = Button(text="Start",highlightthickness=0,command=start)

Start_button.grid(row=3,column=1)
Reset_button = Button(text="Reset", highlightthickness=0, command=main)
Reset_button.grid(row=3,column=3)
Check_mark_label = Label(text="")
Check_mark_label.grid(row=4,column=2)




window.mainloop()