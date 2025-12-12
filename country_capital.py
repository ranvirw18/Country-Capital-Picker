from tkinter import *
from tkinter import ttk, messagebox
import random

# ==================== WINDOW SETUP ====================
root = Tk()
root.geometry("550x700")
root.title("🌍 Country Capital Picker")
root.config(bg="#2C3E50")
root.resizable(False, False)

# ==================== STYLES ====================
COLORS = {
    "bg_dark": "#2C3E50",
    "bg_light": "#34495E",
    "accent": "#1ABC9C",
    "accent_hover": "#16A085",
    "text_light": "#ECF0F1",
    "text_dark": "#2C3E50",
    "warning": "#E74C3C",
    "success": "#27AE60",
    "random_btn": "#3498DB",
    "random_btn_hover": "#2980B9"
}

FONTS = {
    "title": ("Segoe UI", 20, "bold"),
    "heading": ("Segoe UI", 12, "bold"),
    "normal": ("Segoe UI", 11),
    "button": ("Segoe UI", 11, "bold"),
    "listbox": ("Consolas", 10),
    "result": ("Segoe UI", 13, "bold")
}

# ==================== HEADER ====================
header_frame = Frame(root, bg=COLORS["accent"], height=80)
header_frame.pack(fill=X)
header_frame.pack_propagate(False)

title_label = Label(
    header_frame, 
    text="🌍 Country Capital Picker", 
    font=FONTS["title"], 
    bg=COLORS["accent"], 
    fg=COLORS["text_light"]
)
title_label.place(relx=0.5, rely=0.5, anchor=CENTER)

# ==================== INPUT SECTION ====================
input_frame = Frame(root, bg=COLORS["bg_dark"], pady=20)
input_frame.pack(fill=X, padx=30)

# Country input
Label(
    input_frame, 
    text="🏳️ Country Name", 
    font=FONTS["heading"], 
    bg=COLORS["bg_dark"], 
    fg=COLORS["text_light"]
).pack(anchor=W)

entry1 = Entry(
    input_frame, 
    width=45, 
    font=FONTS["normal"], 
    bg=COLORS["bg_light"], 
    fg=COLORS["text_light"],
    insertbackground=COLORS["text_light"],
    relief=FLAT,
    highlightthickness=2,
    highlightcolor=COLORS["accent"],
    highlightbackground=COLORS["bg_light"]
)
entry1.pack(pady=(5, 15), ipady=8)

# Capital input
Label(
    input_frame, 
    text="🏛️ Capital Name", 
    font=FONTS["heading"], 
    bg=COLORS["bg_dark"], 
    fg=COLORS["text_light"]
).pack(anchor=W)

entry2 = Entry(
    input_frame, 
    width=45, 
    font=FONTS["normal"], 
    bg=COLORS["bg_light"], 
    fg=COLORS["text_light"],
    insertbackground=COLORS["text_light"],
    relief=FLAT,
    highlightthickness=2,
    highlightcolor=COLORS["accent"],
    highlightbackground=COLORS["bg_light"]
)
entry2.pack(pady=(5, 15), ipady=8)

# ==================== BUTTONS ====================
button_frame = Frame(root, bg=COLORS["bg_dark"])
button_frame.pack(pady=10)

def on_enter_add(e):
    btn_add.config(bg=COLORS["accent_hover"])

def on_leave_add(e):
    btn_add.config(bg=COLORS["accent"])

def on_enter_random(e):
    btn_random.config(bg=COLORS["random_btn_hover"])

def on_leave_random(e):
    btn_random.config(bg=COLORS["random_btn"])

btn_add = Button(
    button_frame, 
    text="➕ Add Country & Capital", 
    font=FONTS["button"], 
    bg=COLORS["accent"], 
    fg=COLORS["text_light"],
    activebackground=COLORS["accent_hover"],
    activeforeground=COLORS["text_light"],
    relief=FLAT,
    cursor="hand2",
    padx=20,
    pady=10
)
btn_add.pack(pady=5)
btn_add.bind("<Enter>", on_enter_add)
btn_add.bind("<Leave>", on_leave_add)

btn_random = Button(
    button_frame, 
    text="🎲 Pick Random", 
    font=FONTS["button"], 
    bg=COLORS["random_btn"], 
    fg=COLORS["text_light"],
    activebackground=COLORS["random_btn_hover"],
    activeforeground=COLORS["text_light"],
    relief=FLAT,
    cursor="hand2",
    padx=20,
    pady=10
)
btn_random.pack(pady=5)
btn_random.bind("<Enter>", on_enter_random)
btn_random.bind("<Leave>", on_leave_random)

# ==================== LISTBOX SECTION ====================
listbox_container = Frame(root, bg=COLORS["bg_dark"], pady=15)
listbox_container.pack(fill=X, padx=30)

# Section title
Label(
    listbox_container, 
    text="📋 Your Lists", 
    font=FONTS["heading"], 
    bg=COLORS["bg_dark"], 
    fg=COLORS["accent"]
).pack(anchor=W, pady=(0, 10))

listbox_frame = Frame(listbox_container, bg=COLORS["bg_light"], padx=15, pady=15)
listbox_frame.pack(fill=X)

# Country listbox with scrollbar
country_frame = Frame(listbox_frame, bg=COLORS["bg_light"])
country_frame.pack(side=LEFT, expand=True, fill=BOTH, padx=(0, 10))

Label(
    country_frame, 
    text="🌍 Countries", 
    font=FONTS["heading"], 
    bg=COLORS["bg_light"], 
    fg=COLORS["text_light"]
).pack()

country_scroll = Scrollbar(country_frame, orient=VERTICAL)
country_listbox = Listbox(
    country_frame, 
    width=20, 
    height=6, 
    font=FONTS["listbox"],
    bg=COLORS["bg_dark"],
    fg=COLORS["text_light"],
    selectbackground=COLORS["accent"],
    selectforeground=COLORS["text_light"],
    relief=FLAT,
    highlightthickness=0,
    yscrollcommand=country_scroll.set
)
country_scroll.config(command=country_listbox.yview)
country_scroll.pack(side=RIGHT, fill=Y)
country_listbox.pack(side=LEFT, fill=BOTH, expand=True)

# Capital listbox with scrollbar
capital_frame = Frame(listbox_frame, bg=COLORS["bg_light"])
capital_frame.pack(side=RIGHT, expand=True, fill=BOTH, padx=(10, 0))

Label(
    capital_frame, 
    text="🏛️ Capitals", 
    font=FONTS["heading"], 
    bg=COLORS["bg_light"], 
    fg=COLORS["text_light"]
).pack()

capital_scroll = Scrollbar(capital_frame, orient=VERTICAL)
capital_listbox = Listbox(
    capital_frame, 
    width=20, 
    height=6, 
    font=FONTS["listbox"],
    bg=COLORS["bg_dark"],
    fg=COLORS["text_light"],
    selectbackground=COLORS["accent"],
    selectforeground=COLORS["text_light"],
    relief=FLAT,
    highlightthickness=0,
    yscrollcommand=capital_scroll.set
)
capital_scroll.config(command=capital_listbox.yview)
capital_scroll.pack(side=RIGHT, fill=Y)
capital_listbox.pack(side=LEFT, fill=BOTH, expand=True)

# ==================== RESULT SECTION ====================
result_frame = Frame(root, bg=COLORS["bg_light"], pady=15)
result_frame.pack(fill=X, padx=30, pady=20)

Label(
    result_frame, 
    text="🎯 Random Pick Result", 
    font=FONTS["heading"], 
    bg=COLORS["bg_light"], 
    fg=COLORS["accent"]
).pack()

display_random_country = Label(
    result_frame, 
    text="Country: —", 
    font=FONTS["result"], 
    bg=COLORS["bg_light"], 
    fg=COLORS["text_light"]
)
display_random_country.pack(pady=(10, 5))

display_random_capital = Label(
    result_frame, 
    text="Capital: —", 
    font=FONTS["result"], 
    bg=COLORS["bg_light"], 
    fg=COLORS["text_light"]
)
display_random_capital.pack()

# ==================== DATA & FUNCTIONS ====================
country_list = []
capital_list = []

def country_capital_list():
    country = entry1.get().strip()
    capital = entry2.get().strip()
    
    # Validate inputs
    if not country or not capital:
        messagebox.showwarning("⚠️ Empty Input", "Please enter both country and capital names!")
        return
    
    country_list.append(country)
    capital_list.append(capital)
    
    # Update listboxes
    country_listbox.insert(END, country)
    capital_listbox.insert(END, capital)
    
    # Auto-scroll to bottom
    country_listbox.see(END)
    capital_listbox.see(END)
    
    # Clear inputs
    entry1.delete(0, END)
    entry2.delete(0, END)
    entry1.focus()

def random_country_capital():
    if not country_list or not capital_list:
        messagebox.showwarning("⚠️ Empty Lists", "Please add at least one country and capital first!")
        display_random_country["text"] = "Country: —"
        display_random_capital["text"] = "Capital: —"
        return
    
    random_country = random.choice(country_list)
    random_capital = random.choice(capital_list)
    
    display_random_country["text"] = f"🌍 Country: {random_country}"
    display_random_capital["text"] = f"🏛️ Capital: {random_capital}"

# Bind buttons to functions
btn_add.config(command=country_capital_list)
btn_random.config(command=random_country_capital)

# Bind Enter key to add function
root.bind('<Return>', lambda e: country_capital_list())

# Set initial focus
entry1.focus()

root.mainloop()



