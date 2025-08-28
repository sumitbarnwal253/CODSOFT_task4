from tkinter import *
import random

window = Tk()
window.geometry('400x400')
window.title('Rock Paper Scissors Game')
window.configure(bg='VioletRed1')

l1 = Label(window, text="let's play rock paper scissors!!", font=('arial', 15), bg='yellow', fg='blue')
l1.pack(pady=10)

playbutton_frame = Frame(window, bg='yellow')
playbutton_frame.pack()

l2 = Label(window, bg='yellow')
l2.pack(pady=10)

l3 = Label(window, bg='orange')
l3.pack(pady=5)

a, b = 0, 0
l4 = Label(window, text=f'User: {a} | CPU: {b}', bg='yellow')
l4.pack(pady=5)


def update_score():
    l4.configure(text=f'User: {a} | CPU: {b}')


options = ['Rock', 'Paper', 'Scissors']


def play(user_choice):
    global a, b
    com_choice = random.choice(options)
    res = f'You: {user_choice} | Computer: {com_choice}'
    l2.configure(text=res)
    if (user_choice == 'Rock' and com_choice == 'Scissors') or (user_choice == 'Paper' and com_choice == 'Rock') or (
            user_choice == 'Scissors' and com_choice == 'Paper'):
        l3.configure(text='You Win :)')
        a += 1
        update_score()
    elif user_choice == com_choice:
        l3.configure(text='Draw!')
    else:
        l3.configure(text='You Lose :(')
        b += 1
        update_score()


b1 = Button(playbutton_frame, text='Rock', width=10, command=lambda: play('Rock'))
b1.pack(side=LEFT, padx=10)

b2 = Button(playbutton_frame, text='Paper', width=10, command=lambda: play('Paper'))
b2.pack(side=LEFT, padx=10)

b3 = Button(playbutton_frame, text='Scissors', width=10, command=lambda: play('Scissors'))
b3.pack(side=LEFT, padx=10)


def reset():
    global a, b
    a, b = 0, 0
    update_score()


b4 = Button(window, text='Reset Game', width=10, command=reset)
b4.pack(padx=10, pady=5)

window.mainloop()