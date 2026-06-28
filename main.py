from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json


def generate_password():

    letters = [
        "a",
        "b",
        "c",
        "d",
        "e",
        "f",
        "g",
        "h",
        "i",
        "j",
        "k",
        "l",
        "m",
        "n",
        "o",
        "p",
        "q",
        "r",
        "s",
        "t",
        "u",
        "v",
        "w",
        "x",
        "y",
        "z",
        "A",
        "B",
        "C",
        "D",
        "E",
        "F",
        "G",
        "H",
        "I",
        "J",
        "K",
        "L",
        "M",
        "N",
        "O",
        "P",
        "Q",
        "R",
        "S",
        "T",
        "U",
        "V",
        "W",
        "X",
        "Y",
        "Z",
    ]
    numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    symbols = ["!", "#", "$", "%", "&", "(", ")", "*", "+"]

    password_letters = [random.choice(letters) for _ in range(random.randint(8, 10))]
    password_symbols = [random.choice(symbols) for _ in range(random.randint(2, 4))]
    password_numbers = [random.choice(numbers) for _ in range(random.randint(2, 4))]
    password_list = password_letters + password_symbols + password_numbers

    random.shuffle(password_list)
    password = "".join(password_list)
    pass_b.insert(0, password)
    pyperclip.copy(password)


def search():
    website = web_butt.get()
    try:
        with open("day-29/password.json", "r") as f:
            data = json.load(f)
            if website in data:
                key = data[website]
                em = key.get("email")
                p = key.get("password")

                messagebox.showinfo(
                    title=website, message=f"email : {em}\n password : {p}"
                )
            else:
                messagebox.showinfo(title="oops", message=f"no info of {website} found")
    except FileNotFoundError:
        messagebox.showinfo(title="oops", message="no data file found")


def new():
    website = web_butt.get()
    email = email_b.get()
    password = pass_b.get()
    new_dict = {website: {"email": email, "password": password}}
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="oops", message="make sure none field is empty")
    else:
        try:
            with open("day-29/password.json", "r") as f:
                data = json.load(f)

        except FileNotFoundError:
            with open("day-29/password.json", "w") as f:
                json.dump(new_dict, f, indent=4)
        else:
            f.update(new_dict)
            with open("day-29/password.json", "w") as f:
                json.dump(data, f, indent=4)
        finally:
            web_butt.delete(0, END)
            pass_b.delete(0, END)


window = Tk()
window.title("PASSWORD GENERATOR")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200, highlightthickness=2)
p = PhotoImage(file="day-29/logo.png")
canvas.create_image(100, 100, image=p)
canvas.grid(column=1, row=0)

website = Label(text="WEBSITE:")
website.grid(column=0, row=1)

web_butt = Entry(width=35)
web_butt.focus()
web_butt.grid(column=1, row=1)

gen_w = Button(text="SEARCH", command=search)
gen_w.grid(column=2, row=1)

email = Label(text="EMAIL/USERNAME:")
email.grid(column=0, row=2)

email_b = Entry(width=46)
email_b.insert(0, "mmaliktaha1@gmail.com")
email_b.grid(column=1, columnspan=2, row=2)

password = Label(
    text="PASSWORD:",
)
password.grid(column=0, row=3)

pass_b = Entry(
    width=35,
)
pass_b.grid(column=1, row=3)

gen_p = Button(text="GENERATE", command=generate_password)
gen_p.grid(column=2, row=3)


add = Button(width=39, text="ADD", command=new)
add.grid(column=1, columnspan=2, row=4)


window.mainloop()
