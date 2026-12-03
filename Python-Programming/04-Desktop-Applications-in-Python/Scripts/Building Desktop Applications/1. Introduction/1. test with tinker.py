import tkinter as tk

root = tk.Tk()
root.title("My First Tkinter App")
root.geometry("400x300")




# level 2 Add text label
label = tk.Label(root, text="Welcome to Tkinter!")
label.pack(pady=20)


# add a button
button = tk.Button(root, text="Click Me!", command=lambda: label.config(text="Button Clicked!"))



# add a function to change the label text when the button is clicked
# text to be printed Yaay!!
def update_label():
    label.config(text="Yaay!!")

button.pack(pady=10)

root.mainloop()