from tkinter import *
from tkinter import messagebox

class MyWindow:
    def __init__(self, win):
        self.lbl1 = Label(win, text='First number')
        self.lbl2 = Label(win, text='Second number')
        self.lbl3 = Label(win, text='Result')

        self.t1 = Entry(bd=3)
        self.t2 = Entry()
        self.t3 = Entry()

        # all buttons
        self.b1 = Button(win, text='Add', command=self.add)
        self.b2 = Button(win, text='Subtract', command=self.sub)
        self.b3 = Button(win, text='Clear', command=self.clear) #1.1 CLEAR or RESET button that will clear the contents of the entry field
        self.b4 = Button(win, text='Multiply', command=self.multiply)
        self.b5 = Button(win, text='Divide', command=self.divide)
        self.b6 = Button(win, text='About', command=self.about) #1.2 Add an ABOUT button to display a MessageBox that will display your name, i.e. "Work of your Name"

        # layouts
        self.lbl1.place(x=100, y=50)
        self.t1.place(x=200, y=50)

        self.lbl2.place(x=100, y=100)
        self.t2.place(x=200, y=100)

        self.b1.place(x=100, y=150) #add
        self.b2.place(x=200, y=150) #sub
        self.b4.place(x=300, y=150) #multiply
        self.b5.place(x=400, y=150) #divide

        self.lbl3.place(x=100, y=200)
        self.t3.place(x=200, y=200)
        self.b3.place(x=150, y=240)

        self.b6.place(x=250, y=240) # about


    #add function
    def add(self):
        self.t3.config(state="normal")
        self.t3.delete(0, END)

        try: #1.3 Create a VALIDATION CODE (try-except block) that will prevent the USER from typing text entry and display the message "Text is not allowed! - "Numbers  Only"
            num1 = int(self.t1.get())
            num2 = int(self.t2.get())
        except ValueError:
            messagebox.showinfo("Invalid Input", "Text is not allowed! - Numbers Only")
            self.t3.config(state="readonly")
            return

        self.t3.insert(END, str(num1 + num2))
        self.t3.config(state="readonly")  #1.4 Make the Result text entry as READONLY/VIEW only

    #sub function
    def sub(self):
        self.t3.config(state="normal")
        self.t3.delete(0, END)
        num1 = int(self.t1.get())
        num2 = int(self.t2.get())
        self.t3.insert(END, str(num1 - num2))
        self.t3.config(state="readonly")

    #multiply function
    def multiply(self):
        self.t3.config(state="normal")
        self.t3.delete(0, END)
        num1 = int(self.t1.get())
        num2 = int(self.t2.get())
        self.t3.insert(END, str(num1 * num2))
        self.t3.config(state="readonly")

    #divide function
    def divide(self):
        self.t3.config(state="normal")
        self.t3.delete(0, END)
        num1 = int(self.t1.get())
        num2 = int(self.t2.get())
        self.t3.insert(END, str(num1 / num2))
        self.t3.config(state="readonly")

    #clear function
    def clear(self):
        self.t1.delete(0, END)
        self.t2.delete(0, END)
        self.t3.config(state="normal")
        self.t3.delete(0, END)
        self.t3.config(state="readonly")

    #about function
    def about(self):
        messagebox.showinfo("About", "Work of aj")

if __name__ == '__main__':
    window = Tk()
    mywin = MyWindow(window)
    window.title('Simple Calcu')
    window.geometry("500x400+50+50")
    window.mainloop()
