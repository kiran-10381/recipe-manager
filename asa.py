"""
Write a program to 
(i) calculate area and perimeter of the square(accept side from user) 

l=int(input("enter"))
b=int(input("enter"))
a=l*b
p=2*(l+b)
print(a,p)
(ii) calculate factorial of a number using for loop
x=int(input("enter"))
f=1
for i in range(1,x+1):
    f=f*i
print(f)
2.Write a menu driven program to demonstrate use of list in python 
● Create a List. 
● Update the first element with X value and delete the middle element of 
the list. 
● Add N names into the existing number list and check if word python is 
present in the list.

l=[]
while True:
    print("\nMenu")
    print("1.create list")
    print("2.update first element")
    print("3.delete middle element")
    print("4.add n names")
    print("5.check puthon is in list")
    print("6.exit")
    c=int(input("enter c"))
    if c==1:
        n=int(input("enter n"))
        for i in range (n):
            x=int(input("enter x"))
            l.append(x)
        print(l)
    elif c==2:
        if l:
            n=int(input("enter"))
            l[0]=n
            print(l)
    elif c==3:
        if l:
            mid=len(l)//2
            r=l.pop(mid)
            print(r)
            print(l)
    elif c==4:
        n=int(input("enter n"))
        for i in range(n):
            n=input("enter n")
            l.append(n)
        print(l)
    elif c==5:
        if "python" in l:
            print("yes")


    
   
4.Write a menu driven program to demonstrate use of list in python 
● Create a List 
● Put Even and Odd elements into Two Different Lists. 
● Merge and sort the two lists. 

l=[]
e=[]
o=[]
while True:
    print("\nMenu")
    print("1.create list")
    print("2.even odd")
    print("3.merge sort")
    print("4.max min")
    print("5.show list")
    print("6.exit")
    c=int(input("enter c"))
    if c==1:
        n=int(input("enter n"))
        for i in range (n):
            x=int(input("enter x"))
            l.append(x)
        print(l)
    elif c==2:
        e=[]
        o=[]
        for n in l:
            if n%2==0:
                e.append(n)
            else:
                o.append(n)
        print(o)
        print(e)
    elif c==3:
        m=e+o
        m.sort()
        print(m)
    elif c==4:
        if m:
            mn=max(m)
            mm=min(m)
            print(mn)
            print(mm)
4.Write a menu-driven program to demonstrate the use of a dictionary in python 
● Create a key/value pair dictionary 
● Find a key and print its value 
● Map two list into a dictionary
            
d={}
def showmenu():
    print("\nChoose what you want to do:")
    print("1. Create a key/value dictionary")
    print("2. Find a key and print its value")
    print("3. Map two lists into a dictionary")
    print("4. Show the dictionary")
    print("5. Quit the program")
while True:
    showmenu()
    c= int(input("Enter a number (1-5): "))
    if c==1:
        n=int(input("enter"))
        d={}
        for i in range(n):
            k=int(input("enter"))
            v=int(input("enter"))
            d[k]=v
        print(d)
    elif c==2:
        k=int(input("enter"))
        if k in d:
            print(d[k])
    elif c==3:
        k=[]
        v=[]
        n=int(input("Enter no of elements:"))
        for i in range (0,n):
            ekey=int(input("Enter key:"))
            k.append(ekey)
            evalue=input("Enter value:")
            v.append(evalue)
            print("Key list:",k, "\nValue list:", v)
            d=dict(zip(k, v))
            print("Dictionary after mapping:",d)
            
Experiment to add and multiply two 2-dimensional matrix using Numpy


import numpy as np

# Define two matrices
matrix1 = np.array([[1, 2], [3, 4]])
matrix2 = np.array([[5, 6], [7, 8]])

# Add the two matrices
sum_matrix = matrix1 + matrix2
print("Sum of matrices:\n", sum_matrix)

# Multiply the two matrices
product_matrix = np.dot(matrix1, matrix2)
print("Product of matrices:\n", product_matrix)

7.Write a menu driven program to demonstrate use of set in python
● Accept two strings from the user
● Display Common Letters in Two Input Strings (Set Intersection)
● Displays Letters which are in the First String but not in the Second (Set
Difference)
● Displays set of all Letters of Both the Strings (Set Union)
● Displays Letters which are in the Two Strings but not in Both (Symmetric
Difference)

def showmenu():
    print("\nChoose what you want to do:")
    print("1. 2 str")
    print("2.common")
    print("3. first but not second")
    print("4. display all")
    print("5. in one but not other")
s1=""
s2=""
while True:
    showmenu()
    c= int(input("Enter a number (1-5): "))
    if c==1:
        s1=input("enter")
        s2=input("enter")
    elif c==2:
        set1=set(s1)
        set2=set(s2)
        d=set1&set2
        print(d)
    elif c==3:
        set1=set(s1)
        set2=set(s2)
        d=set1-set2
        print(d)
    elif c==4:
        set1=set(s1)
        set2=set(s2)
        d=set1|set2
        print(d)
    elif c==5:
        set1=set(s1)
        set2=set(s2)
        d=set1^set2
        print(d)
8.Write a menu driven python program to check if the 
(i)Entered number (Using Logic) is a palindrome 
(ii) Entered string is a palindrome

n=input("enter")
if n==n[::-1]:
    print("yes")
9. Write a python program to create a Rectangle class with length and width as 
instance variables. 
● Class should have a Perimeter, Area and display method, to calculate the 
perimeter of the rectangle ,area of the rectangle and display method that 
displays the length, width, perimeter and area. 
● Call the methods by creating objects of the class.

class rectangle:
    def __init__(self,l,w):
        self.l=l
        self.w=w
    def perimeter(self):
        return 2*self.l+self.w
    def area(self):
        return self.l+self.w
    def display(self):
        print(self.area())
l=int(input("enter"))
w=int(input("enter"))
rectangle=rectangle(l,w)
rectangle.display()

Create a python class called BankAccount which has AccountNo,Name and 
Balance as instance variables.Create a constructor,deposit and destructor 
method.Create bank fees method which will calculate 5% of balance as fees. 
Create a display method to display Account Details.
- class BankAccount:

def _init_(self, number, name, balance):

self.number = number

self.name = name

self.balance = balance

def deposit(self, amount):

self.balance += amount

print("Deposited:", amount)

print("New Balance:", self.balance)

def calculate_fees(self):

fees self.balance 0.05

self.balance - fees

print("Fees deducted:", fees)

print("New Balance:", self.balance)

def display(self):

print("Account Number:", self.number)

print("Account Holder Name:", self.name)

print("Balance:", self.balance)

def_del_(self):

Langu

print("Account", self.number, "of", self.name, "is closed.")

num = input("Enter account number: ")

name = input("Enter account holder name: ")

bal float(input("Enter initial balance: "))

account BankAccount(num, name, bal)

account.display()

amt float(input("Enter amount to deposit: "))

account.deposit(amt)

account.calculate_fees()

account.display()

del account
Create a class Manager which will inherit the Employee class with data 
members:Post,No_of_Employee. Create suitable methods for reading and 
printing Manager information(Single Inheritance,use Super method)

class employee:
    def __init__(self,empid,name):
        self.empid=empid
        self.name=name
    def displaye(self):
        print(self.name)
        print(self.empid)
class manager(employee):
    def __init__(self,empid,name,post,num_emp):
        super().__init__(empid,name)
        self.post=post
        self.num_emp=num_emp
    def displaym(self):
        self.displaye()
        print(self.post)
        print(self.num_emp)
name=input("enter")
empid=int(input("enter"))
post=input("enter")
num_emp=int(input("enter"))
manager=manager(name,empid,post,num_emp)
manager.displaym()
    

class incorrectpass(Exception):
    pass
def check():
    c="kiran123"
    attempts=3
    while attempts>0:
        u=input("enter")
        if u==c:
            print("access granted")
            return
        attempts=attempts-1
        print(attempts)
    raise incorrectpass("you hav eused all attempt")
try:
    check()
except incorrectpass as e:
    print(e)
      
def add():
    # Using a raw string to avoid issues with backslashes
    file_path = r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\write.txt"
    
    # Open the file in append mode and write user input
    f = open(file_path, "a")
    d = input("Enter text to write to file: ")
    f.write(d + "\n")  # Adding a newline for better formatting
    f.close()  # Close the file after writing

    # Open the file in read mode and print its contents
    f = open(file_path, "r")
    print(f.read())  # Fixed the missing parenthesis
    f.close()  # Close the file after reading

add()

from tkinter import*
def save():
    name=name.get()
    feedback=feedback.get()
    file_path = r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\write.txt"
    f = open(file_path, "a")
    f.write(name+)
    f.write(feedback+)
root=Tk()
root.title("form")
root.geometry("500x500")
l1=Label(root,text="name")
l1.place(x=20,y=20)
l2=Label(root,text="feedback")
l2.place(x=40,y=40)
e1=Entry(root,width=20).place(x=30,y=20)
e2=Entry(root,width=20).place(x=60,y=20)
l2=Button(root,text="save",command=save)
l2.place(x=60,y=40)

from tkinter import*
import sqlite3 as s
con=s.connect("simple.db")
cursor=con.cursor()
def save():
    cursor.execute("insert into demo(name,feedback) values(?,?)",(name.get(),feedback.get()))
    d.commit()
root=Tk()
root.geometry("500x500")
root.title("form")
l1=Label(root,text="name")
l1.place(x=20,y=20)
name=Entry(root)
name.place(x=40,y=40)
l2=Label(root,text="feedback")
l2.place(x=60,y=60)
feedback=Entry(root)
feedback.place(x=80,y=80)
l3=Button(root,text="save",command=save).place(x=100,y=100)
root.mainloop()
d.close()
"""
from tkinter import*
def values():
    pass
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
root.mainloop()
`













































