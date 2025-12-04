from tkinter import *
window = Tk()
window.geometry("600x600")
window.title("Menu")

menubar = Menu(window)
window.config(menu = menubar)

#adding different parts of a menu
filemenu = Menu(menubar, tearoff = 0)
editmenu = Menu(menubar, tearoff = 0)

#adding commands to these menu parts
filemenu.add_command(label = "new")
filemenu.add_command(label = "open")
filemenu.add_command(label = "save")

editmenu.add_command(label = "undo")
editmenu.add_command(label = "redo")
editmenu.add_command(label = "cut")
editmenu.add_command(label = "copy")
editmenu.add_command(label = "paste")

#adding the ability to open the menu + parts
menubar.add_cascade(label = "file", menu = filemenu)
menubar.add_cascade(label = "edit", menu = editmenu)

window.mainloop()