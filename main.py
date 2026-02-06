from tkinter import *
from tkinter import messagebox
import subprocess
import random
import pyperclip


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_list = (
        [random.choice(letters) for _ in range(nr_letters)] +
        [random.choice(numbers) for _ in range(nr_numbers)] +
        [random.choice(symbols) for _ in range(nr_symbols)]
    )

    random.shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0,password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_entries():
    website = website_entry.get()
    email = eu_entry.get()
    password = password_entry.get()


    if len(website) < 1 or len(email) < 1 or len(password) <1:
        empty_fields = messagebox.showinfo(title="ERROR", message="ERROR\n\nPlease dont leave any fields empty!")

    else:
        is_ok = messagebox.askokcancel(title=website, message=f"These are the details entered: \n\n"
                                                              f"Website: {website}\nEmail: {email}\nPassword: {password}\n\nIs it okay to save?")
        if is_ok:
            file_path = "passwordfile.txt"
            with open (file_path, "a") as password_file:
                password_file.write(f"{website} | {email} | {password}\n")
            subprocess.run(["open", file_path], check=False)


    website_entry.delete(0, END)
    password_entry.delete(0, END)
    website_entry.focus_set()


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50, bg="white", cursor="xterm")



canvas = Canvas(width=200, height=200, bg="white", highlightthickness=0)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100,100, image= logo_img)
canvas.grid(row=0, column=1)

#Website Label Creation
website_label = Label(text="Website:", fg= "black", bg="white",highlightthickness=0)
website_label.grid(row=1, column=0)

#Website Entry Creation
website_entry = Entry(width=35,fg= "black", bg="white",highlightthickness=2, highlightbackground="lightgray", highlightcolor="dodgerblue")
website_entry.config(insertbackground= "black", insertwidth=1.5)
website_entry.focus()
website_entry.grid(row=1, column=1, columnspan=2, sticky="w")


#Email/Username Label Creation
eu_label = Label(text="Email/Username:", fg= "black", bg="white",highlightthickness=0)
eu_label.grid(row=2, column=0)

#Email/Username Entry Creation
eu_entry = Entry(width=35, fg= "black", bg="white", highlightthickness=2, highlightbackground="lightgray", highlightcolor="dodgerblue")
eu_entry.config(insertbackground= "black", insertwidth=1.5)
eu_entry.insert(0, "myemail@gmail.com")
eu_entry.grid(row=2, column=1, columnspan=2, sticky="w")


#Password Label Creation
password_label = Label(text="Password:", fg= "black", bg="white",highlightthickness=0)
password_label.grid(row=3, column=0)

#Password Entry Creation
password_entry = Entry(width=21, fg= "black", bg="white",highlightthickness=2, highlightbackground="lightgray", highlightcolor="dodgerblue")
password_entry.config(insertbackground= "black", insertwidth=1.5)
password_entry.grid(row=3, column=1, sticky="w")

# Generate Password Button
generate_button = Button(
    text="Generate Password", command=generate_password,
    bg="white", fg="black",
    activebackground="white", activeforeground="black",
    relief="flat", bd=0,
    highlightthickness=0,
    highlightbackground="white",   # important on mac
    takefocus=0                    # prevents focus ring
)
generate_button.grid(row=3, column=2)

# Add Button
add_button = Button(
    text="Add",
    command=save_entries,
    width=36,
    bg="white", fg="black",
    activebackground="white", activeforeground="black",
    relief="flat", bd=0,
    highlightthickness=0,
    highlightbackground="white",
    takefocus=0
)
add_button.grid(row=4, column=1, columnspan=2)


window.mainloop()