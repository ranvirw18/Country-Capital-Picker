from tkinter import *
import random

root = Tk()
root.geometry("400x600")
root.title("Country Capital picker")
root.config(bg="coral")

entry1 = Entry(root, width=50, font=("Arial", 12))
entry1.place(relx=0.5, rely=0.1, anchor=CENTER)
entry2 = Entry(root, width=50, font=("Arial", 12))
entry2.place(relx=0.5, rely=0.2, anchor=CENTER)

display_country_list = Label(root, text="", font=("Arial", 16, "bold"), bg="coral", fg="black")
display_country_list.place(relx=0.5, rely=0.6, anchor=CENTER)

display_capital_list = Label(root, text="", font=("Arial", 12), bg="coral", fg="black")
display_capital_list.place(relx=0.5, rely=0.7, anchor=CENTER)

text_country = Label(root)
text_country["text"] = "Country name"
text_country.place(relx=0.5, rely=0.05, anchor=CENTER)

text_capital = Label(root)
text_capital["text"] = "Capital name"
text_capital.place(relx=0.5, rely=0.15, anchor=CENTER)

display_random_country = Label(root, text="", font=("Arial", 12), bg="coral", fg="black")
display_random_country.place(relx=0.5, rely=0.8, anchor=CENTER)
display_random_capital = Label(root, text="", font=("Arial", 12), bg="coral", fg="black")       
display_random_capital.place(relx=0.5, rely=0.85, anchor=CENTER)


country_list = []
capital_list = []

def country_capital_list():
    country = entry1.get()
    country_list.append(country)
    display_country_list["text"] = "Countries: " + str(country_list)

    capital = entry2.get()
    capital_list.append(capital)
    display_capital_list["text"] = "Capitals: " + str(capital_list)

def random_country_capital():
    length1=len(country_list)
    random_index1 = random.randint(0, length1 - 1)
    random_country = country_list[random_index1]
    display_random_country["text"] = "Random Country: " + random_country
    length2=len(capital_list)
    random_index2 = random.randint(0, length2 - 1)
    random_capital = capital_list[random_index2]
    display_random_capital["text"] = "Random Capital: " + random_capital

btn1 = Button(root, text="Add Country and Capital", font=("Arial", 12, "bold"), bg="lightgreen", fg="black", command=country_capital_list)
btn1.place(relx=0.5, rely=0.3, anchor=CENTER)
btn2 = Button(root, text="Pick Random Country and Capital", font=("Arial", 12, "bold"), bg="lightblue", fg="black", command=random_country_capital)
btn2.place(relx=0.5, rely=0.4, anchor=CENTER)

root.mainloop()
    


