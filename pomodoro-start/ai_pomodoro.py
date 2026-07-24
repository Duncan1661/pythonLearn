# ---------------------------- CONSTANTS ------------------------------- #

PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"

FONT_NAME = "Courier"

WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20



# ---------------------------- IMPORTS ------------------------------- #

from tkinter import *



# ---------------------------- TIMER VARIABLES ------------------------------- #

timer_sec = None
timer_min = None
check_timer = None


seconds_left = 0
minutes_left = WORK_MIN


# True = work session
# False = break session

work_session = True


# True = timer running
# False = paused/stopped

timer_running = False



# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #

def sec_count():

    global seconds_left
    global timer_sec
    global minutes_left
    global work_session


    # Update seconds display

    canvas.itemconfig(
        sec_text,
        text=f"{seconds_left:02}"
    )


    if timer_running:


        # When seconds reach zero

        if seconds_left == 0:


            # When minutes also reach zero,
            # the current session is complete

            if minutes_left == 0:


                # Finished work session

                if work_session:

                    work_session = False

                    minutes_left = SHORT_BREAK_MIN

                    Timer_label.config(
                        text="Break",
                        fg=RED
                    )


                # Finished break session

                else:

                    work_session = True

                    minutes_left = WORK_MIN

                    Timer_label.config(
                        text="Work",
                        fg=GREEN
                    )


            else:

                # Reset seconds and remove one minute

                seconds_left = 59

                minutes_left -= 1



        else:

            seconds_left -= 1



        timer_sec = window.after(
            1000,
            sec_count
        )





def min_count():

    global timer_min


    # Display minutes

    canvas.itemconfig(
        min_text,
        text=f"{minutes_left:02}"
    )


    if timer_running:

        timer_min = window.after(
            1000,
            min_count
        )





# ---------------------------- CHECK MARK SYSTEM ------------------------------- #

def check_mark_adder(checks):

    global check_timer


    checks += "✅"


    Check_mark_label.config(
        text=checks
    )


    check_timer = window.after(
        WORK_MIN * 60000,
        check_mark_adder,
        checks
    )





# ---------------------------- START / PAUSE / RESUME ------------------------------- #


def start():

    global timer_running


    Timer_label.config(
        text="Work",
        fg=GREEN
    )


    timer_running = True


    Start_button.config(
        text="Pause",
        command=pause
    )


    sec_count()
    min_count()


    check_mark_adder("")





def pause():

    global timer_running


    timer_running = False


    if timer_sec:
        window.after_cancel(timer_sec)


    if timer_min:
        window.after_cancel(timer_min)


    Start_button.config(
        text="Resume",
        command=resume
    )





def resume():

    global timer_running


    timer_running = True


    Start_button.config(
        text="Pause",
        command=pause
    )


    sec_count()
    min_count()




# ---------------------------- RESET FUNCTION ------------------------------- #

def reset():

    global timer_running
    global seconds_left
    global minutes_left
    global work_session


    timer_running = False


    if timer_sec:
        window.after_cancel(timer_sec)


    if timer_min:
        window.after_cancel(timer_min)



    seconds_left = 0
    minutes_left = WORK_MIN

    work_session = True



    Timer_label.config(
        text="Timer",
        fg=GREEN
    )


    canvas.itemconfig(
        min_text,
        text=f"{minutes_left:02}"
    )


    canvas.itemconfig(
        sec_text,
        text="00"
    )


    Check_mark_label.config(
        text=""
    )


    Start_button.config(
        text="Start",
        command=start
    )

# ---------------------------- UI SETUP ------------------------------- #

# Create the main window

window = Tk()


window.title("Pomodoro")


window.config(
    padx=100,
    pady=50,
    bg=YELLOW
)



# ---------------------------- TIMER DISPLAY ------------------------------- #

canvas = Canvas(
    width=200,
    height=224,
    bg=YELLOW,
    highlightthickness=0
)



# Load tomato image

tomato_img = PhotoImage(
    file="tomato.png"
)



# Put tomato image on canvas

canvas.create_image(
    100,
    112,
    image=tomato_img
)



# Minute display

min_text = canvas.create_text(
    80,
    130,
    text="25",
    fill="white",
    font=(FONT_NAME,35,"bold")
)



# Colon

canvas.create_text(
    112,
    130,
    text=":",
    fill="white",
    font=(FONT_NAME,35,"bold")
)



# Second display

sec_text = canvas.create_text(
    145,
    130,
    text="00",
    fill="white",
    font=(FONT_NAME,35,"bold")
)



canvas.grid(
    row=2,
    column=2
)





# ---------------------------- LABELS ------------------------------- #


Timer_label = Label(
    text="Timer",
    fg=GREEN,
    bg=YELLOW,
    font=(FONT_NAME,30)
)


Timer_label.grid(
    row=1,
    column=2
)





# ---------------------------- BUTTONS ------------------------------- #


# Start / Pause / Resume button

Start_button = Button(
    text="Start",
    highlightthickness=0,
    command=start
)


Start_button.grid(
    row=3,
    column=1
)




# Reset button

Reset_button = Button(
    text="Reset",
    highlightthickness=0,
    command=reset
)


Reset_button.grid(
    row=3,
    column=3
)





# Check mark display

Check_mark_label = Label(
    text="",
    bg=YELLOW
)


Check_mark_label.grid(
    row=4,
    column=2
)





# ---------------------------- START APPLICATION ------------------------------- #

window.mainloop()