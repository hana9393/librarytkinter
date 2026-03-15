from tkinter import *
from tkinter import ttk

# Create window
root = Tk()
root.title("Library Membership Form")
root.geometry("400x400")

# Title Label
title = Label(root, text="Library Membership Form", font=("Arial", 16))
title.pack(pady=10)

# Name
Label(root, text="Name").pack()
name_entry = Entry(root)
name_entry.pack()

# Age
Label(root, text="Age").pack()
age_entry = Entry(root)
age_entry.pack()

# Gender
Label(root, text="Gender").pack()

gender = StringVar()

Radiobutton(root, text="Male", variable=gender, value="Male").pack()
Radiobutton(root, text="Female", variable=gender, value="Female").pack()

# Email
Label(root, text="Email").pack()
email_entry = Entry(root)
email_entry.pack()

# Phone
Label(root, text="Phone Number").pack()
phone_entry = Entry(root)
phone_entry.pack()

# Book Category
Label(root, text="Preferred Book Category").pack()

category = ttk.Combobox(root)
category['values'] = ("Fiction", "Science", "History", "Technology")
category.pack()

# Submit Button
Button(root, text="Submit").pack(pady=10)

root.mainloop()