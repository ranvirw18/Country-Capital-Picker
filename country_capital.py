from tkinter import *
from tkinter import messagebox
import random

root = Tk()
root.geometry("500x650")
root.title("Country Capital picker")
root.config(bg="coral")

entry1 = Entry(root, width=50, font=("Arial", 12))
entry1.place(relx=0.5, rely=0.1, anchor=CENTER)
entry2 = Entry(root, width=50, font=("Arial", 12))
entry2.place(relx=0.5, rely=0.2, anchor=CENTER)

# Create Listbox widgets to display countries and capitals
listbox_frame = Frame(root, bg="coral")
listbox_frame.place(relx=0.5, rely=0.58, anchor=CENTER)

Label(listbox_frame, text="Countries", font=("Arial", 12, "bold"), bg="coral", fg="black").grid(row=0, column=0, padx=10)
Label(listbox_frame, text="Capitals", font=("Arial", 12, "bold"), bg="coral", fg="black").grid(row=0, column=1, padx=10)

country_listbox = Listbox(listbox_frame, width=20, height=8, font=("Arial", 10))
country_listbox.grid(row=1, column=0, padx=10)

capital_listbox = Listbox(listbox_frame, width=20, height=8, font=("Arial", 10))
capital_listbox.grid(row=1, column=1, padx=10)

text_country = Label(root)
text_country["text"] = "Country name"
text_country.place(relx=0.5, rely=0.05, anchor=CENTER)

text_capital = Label(root)
text_capital["text"] = "Capital name"
text_capital.place(relx=0.5, rely=0.15, anchor=CENTER)

display_random_country = Label(root, text="", font=("Arial", 12, "bold"), bg="coral", fg="darkblue")
display_random_country.place(relx=0.5, rely=0.88, anchor=CENTER)
display_random_capital = Label(root, text="", font=("Arial", 12, "bold"), bg="coral", fg="darkblue")       
display_random_capital.place(relx=0.5, rely=0.93, anchor=CENTER)


country_list = []
capital_list = []

def country_capital_list():
    country = entry1.get().strip()
    capital = entry2.get().strip()
    
    # Fix empty input bug: validate inputs before adding
    if not country or not capital:
        messagebox.showwarning("Empty Input", "Please enter both country and capital names!")
        return
    
    country_list.append(country)
    capital_list.append(capital)
    
    # Update listboxes instead of labels
    country_listbox.insert(END, country)
    capital_listbox.insert(END, capital)
    
    # Clear input fields after adding (UX improvement)
    entry1.delete(0, END)
    entry2.delete(0, END)
    entry1.focus()

def random_country_capital():
    # Fix crash bug: check if lists are empty before accessing
    if not country_list or not capital_list:
        messagebox.showwarning("Empty Lists", "Please add at least one country and capital first!")
        display_random_country["text"] = ""
        display_random_capital["text"] = ""
        return
    
    length1 = len(country_list)
    random_index1 = random.randint(0, length1 - 1)
    random_country = country_list[random_index1]
    display_random_country["text"] = "Random Country: " + random_country
    
    length2 = len(capital_list)
    random_index2 = random.randint(0, length2 - 1)
    random_capital = capital_list[random_index2]
    display_random_capital["text"] = "Random Capital: " + random_capital

btn1 = Button(root, text="Add Country and Capital", font=("Arial", 12, "bold"), bg="lightgreen", fg="black", command=country_capital_list)
btn1.place(relx=0.5, rely=0.3, anchor=CENTER)
btn2 = Button(root, text="Pick Random Country and Capital", font=("Arial", 12, "bold"), bg="lightblue", fg="black", command=random_country_capital)
btn2.place(relx=0.5, rely=0.4, anchor=CENTER)

root.mainloop()
    


