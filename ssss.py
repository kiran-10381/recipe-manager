"""
from tkinter import*
def values():
    name=e1.get()
    age=e2.get()
    address=e3.get()
    r.config(text="name="+name+"\nage="+age)  
root=Tk()
root.geometry("500x500")
root.title("registeration form")
l1=Label(root,text="name")
l1.place(x=20,y=20)
e1=Entry(root)
e1.place(x=40,y=40)
l2=Label(root,text="age")
l2.place(x=60,y=60)
e2=Entry(root)
e2.place(x=80,y=80)
l3=Label(root,text="address")
l3.place(x=100,y=100)
e3=Entry(root)
e3.place(x=120,y=120)
s=Button(root,text="submit",command=values)
s.place(x=150,y=150)
r=Label(root,text="")
r.place(x=200,y=200)
root.mainloop()

from tkinter import*
import sqlite3
con=sqlite3.connect("neww.db")
cursor=con.cursor()
def values():
    cursor.execute("insert into andugundu(name,feedback) values(?,?)",(e1.get(),e2.get()))
    con.commit()
root=Tk()
root.geometry("500x500")
root.title("registeration form")
l1=Label(root,text="name")
l1.place(x=20,y=20)
e1=Entry(root)
e1.place(x=40,y=40)
l2=Label(root,text="feedback")
l2.place(x=60,y=60)
e2=Entry(root)
e2.place(x=80,y=80)
s=Button(root,text="submit",command=values)
s.place(x=150,y=150)
root.mainloop()

from tkinter import*
import sqlite3
con=sqlite3.connect("neww.db")
cursor=con.cursor()
def values():
    cursor.execute("insert into andugundu(name,feedback) values(?,?)",(e1.get(),e2.get()))
    con.commit()
root=Tk()
root.geometry("500x500")
root.title("registeration form")
l1=Label(root,text="name")
l1.place(x=20,y=20)
e1=Entry(root)
e1.place(x=40,y=40)
l2=Label(root,text="feedback")
l2.place(x=60,y=60)
e2=Entry(root)
e2.place(x=80,y=80)
s=Button(root,text="submit",command=values)
s.place(x=150,y=150)
root.mainloop()
"""
def file():
    file_path = r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\write.txt"
    f = open(file_path, "a")
    d = input("Enter text to write to file: ")
    f.write(d + "\n")  # Adding a newline for better formatting
    f.close()  # Close the file after writing

    # Open the file in read mode and print its contents
    f = open(file_path, "r")
    print(f.read())  # Fixed the missing parenthesis
    f.close()  # Close the file after reading

file()
























