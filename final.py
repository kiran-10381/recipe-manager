from tkinter import*
import sqlite3 as sq
from tkinter.simpledialog import askinteger
from tkinter import messagebox,ttk
from PIL import Image,ImageTk
global e1,e2,e3,e4
win=Tk()
win.geometry("700x450")
win.title("Recipe Management")
image_path = r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\8.png"
image = Image.open(image_path)
image=image.resize((700,450))
photo = ImageTk.PhotoImage(image)
label = Label(win, image=photo)
label.place(x=0, y=0)
label.image = photo
con=sq.connect("recipes.db")
cr=con.cursor()
def passwin():
    win.withdraw()
    def passchk():
        conn=sq.connect("user_password.db")
        ps=conn.cursor()
        us=ps.execute('SELECT * FROM PS')
        usr=[]
        pas=[]
        global user
        user=e1.get()
        print(user)
        for i in us:
            usr.append(i[0])    #username
            pas.append(i[1])    #password
        if(e1.get() not in usr):
            messagebox.showerror("Error","Username not found")
            e1.delete(0,END)
            e2.delete(0,END)
        elif(e1.get() in usr):
            indx=usr.index(e1.get())
            if(e1.get()==usr[indx]) and (e2.get()==pas[indx]):
                chef()
                win1.destroy()
            else:
                messagebox.showerror("Incorrect","Password incorrect")
                e2.delete(0,END)
    def newreg():
        def bk():
            win1.deiconify()
            nwin.withdraw()
        win1.withdraw()
        conn=sq.connect("user_password.db")
        ps=conn.cursor()
        us=ps.execute('SELECT * FROM PS')
        usr=[]
        for i in us:
            usr.append(i[0])
        def new():
            nusr = e1.get().strip()  # Get username and remove leading/trailing whitespace
            pswd = e2.get().strip()  # Get password and remove leading/trailing whitespace
            ph = e3.get().strip()     # Get phone number and remove leading/trailing whitespace

            # Check if any of the fields are empty
            if not nusr or not pswd or not ph:
                messagebox.showerror("Input Error", "All fields must be filled out.")
                return

            # Check if username already exists
            if nusr in usr:
                messagebox.showerror("Error", "Username already present")
                e1.delete(0, END)  # Clear the username field
                e2.delete(0, END)  # Clear the password field
                e3.delete(0, END)  # Clear the phone number field
                return

            # Validate phone number length
            if len(ph) != 10:
                messagebox.showerror("Invalid Number", "Enter only 10 digits of phone number.")
                e3.delete(0, END)  # Clear the phone number field
                return

            # Insert new user into the database
            ps.execute('INSERT INTO PS (username, password, phone) VALUES (?, ?, ?)', (nusr, pswd, ph))
            conn.commit()
            messagebox.showinfo("Success", "Registered Successfully")
        nwin=Toplevel()
        nwin.geometry("850x500")
        nwin.title("Register")
        image_resized = image.resize((850, 500))
        photo_resized = ImageTk.PhotoImage(image_resized)
        label = Label(nwin, image=photo_resized)
        label.place(x=0, y=0)
        label.image = photo_resized
        userr = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\USERNAME.png")
        userr = userr.resize((80, 30))
        phot = ImageTk.PhotoImage(userr)
        userrr = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\PASS.png")
        userrr = userrr.resize((80, 30))
        pho = ImageTk.PhotoImage(userrr)
        userrrr = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\mobile.png")
        userrrr = userrrr.resize((80, 30))
        ph = ImageTk.PhotoImage(userrrr) 
        l1=Label(nwin,image=phot).place(x=120,y=90)
        l2=Label(nwin,image=pho).place(x=120,y=150)
        l3=Label(nwin,image=ph).place(x=120,y=210)
        e1=Entry(nwin,textvariable=StringVar(),width=40,bg="#efe6cf")
        e1.place(x=240,y=100)
        e2=Entry(nwin,textvariable=StringVar(),width=40,bg="#efe6cf")
        e2.place(x=240,y=160)
        e3=Entry(nwin,textvariable=StringVar(),width=40,bg="#efe6cf")
        e3.place(x=240,y=220)
        userrRR = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\register.png")
        userrRR = userrRR.resize((150, 40))
        photRR = ImageTk.PhotoImage(userrRR)
        b1=Button(nwin,image=photRR,command=new).place(x=260,y=300)
        userrRRR = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\back.png")
        userrRRR = userrRRR.resize((40, 30))
        photRRR = ImageTk.PhotoImage(userrRRR)
        b2=Button(nwin,image=photRRR,command=bk).place(x=310,y=400)
        nwin.mainloop()
    def newpass():
        username = e11.get().strip()  # Get username and remove leading/trailing whitespace
        phone = e22.get().strip()      # Get phone number and remove leading/trailing whitespace
        new_password = e33.get().strip()  # Get new password

        # Check if any of the fields are empty
        if not username or not phone or not new_password:
            messagebox.showerror("Input Error", "Fields cannot be empty.")
            return

        # Validate phone number length
        if len(phone) != 10:
            messagebox.showerror("Invalid Number", "Enter only 10 digits.")
            return

        # Connect to the database
        conn = sq.connect("user_password.db")
        ps = conn.cursor()

        # Check if the username and phone match a record in the database
        user_info = ps.execute('SELECT * FROM PS WHERE username = ? AND phone = ?', (username, phone)).fetchone()
        
        if user_info:
            old_password = user_info[1]  # Assuming the old password is stored at index 1

            # Check if the new password is the same as the old password
            if new_password == old_password:
                messagebox.showinfo("Change Password", "New password cannot be the same as the old password.")
                return
            
            # Update the password in the database
            ps.execute('UPDATE PS SET password = ? WHERE username = ?', (new_password, username))
            conn.commit()
            messagebox.showinfo("Success", "Password updated successfully.")
        else:
            messagebox.showerror("Error", "Username or phone number is incorrect.")



    def minimize():
            nnwin.withdraw()
            win1.deiconify()   
    def forgetpass():
        win1.withdraw()
        global e11,e22,e33,nnwin
        nnwin=Toplevel()
        nnwin.geometry("850x500")
        nnwin.title("Forgot password")
        image_resized = image.resize((850, 500))
        photo_resized = ImageTk.PhotoImage(image_resized)
        label = Label(nnwin, image=photo_resized)
        label.place(x=0, y=0)
        label.image = photo_resized
        userr = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\USERNAME.png")
        userr = userr.resize((80, 30))
        phot = ImageTk.PhotoImage(userr)
        userrr = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\mobile.png")
        userrr = userrr.resize((80, 30))
        pho = ImageTk.PhotoImage(userrr)
        userrrr = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\new pass.png")
        userrrr = userrrr.resize((90, 30))
        ph = ImageTk.PhotoImage(userrrr)
        l1 = Label(nnwin, image=phot).place(x=120, y=90)
        l2 = Label(nnwin, image=pho).place(x=120, y=160)
        l3 = Label(nnwin, image=ph).place(x=120, y=230)
        e11 = Entry(nnwin, textvariable=StringVar(), width=40,bg="#efe6cf")
        e11.place(x=240, y=100)
        e22=Entry(nnwin,width=40,bg="#efe6cf")
        e22.place(x=240,y=170)
        e33=Entry(nnwin,textvariable=StringVar(),width=40,bg="#efe6cf")
        e33.place(x=240,y=240)
        userrRR = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\enter.png")
        userrRR = userrRR.resize((130, 40))
        photRR = ImageTk.PhotoImage(userrRR)                        
        b1=Button(nnwin,image=photRR,command=newpass).place(x=220,y=300)
        userrRRR = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\back.png")
        userrRRR = userrRRR.resize((40, 30))
        photRRR = ImageTk.PhotoImage(userrRRR)
        b2=Button(nnwin,image=photRRR,command=minimize).place(x=270,y=400)
        nnwin.mainloop()
    
    def bk():
        win1.withdraw()
        win.deiconify()
    global win1
    win1=Toplevel()
    win1.geometry("800x500")
    image_path = r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\5.png"
    image = Image.open(image_path)
    image_r=image.resize((800, 500))
    photo = ImageTk.PhotoImage(image_r)
    label = Label(win1, image=photo)
    label.place(x=0, y=0)
    label.image = photo
    userr = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\USERNAME.png")
    userr = userr.resize((80, 30))
    phot = ImageTk.PhotoImage(userr)
    userrr = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\PASS.png")
    userrr = userrr.resize((80, 30))
    pho = ImageTk.PhotoImage(userrr)  
    l1=Label(win1,image=phot).place(x=80,y=130)
    l2=Label(win1,image=pho).place(x=80,y=200)
    e1=Entry(win1,textvariable=StringVar().set(""),width=35,bg="#efe6cf")
    e1.place(x=185,y=135)
    e2=Entry(win1,textvariable=StringVar().set(""),width=35,show="*",bg="#efe6cf")
    e2.place(x=185,y=205)
    imagee = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\login-button_592324-17754-removebg-preview.png")
    imagee_resized = imagee.resize((70, 30)) 
    photo_login = ImageTk.PhotoImage(imagee_resized)
    b1 = Button(win1, image=photo_login, font=(2), command=passchk)
    b1.place(x=200, y=250)
    b1.image = photo_login
    userrR = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\FORGOT.png")
    userrR = userrR.resize((160, 30))
    photR = ImageTk.PhotoImage(userrR)
    b4=Button(win1,image=photR,command=forgetpass).place(x=150,y=320)
    userrRR = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\NEW.png")
    userrRR = userrRR.resize((160, 30))
    photRR = ImageTk.PhotoImage(userrRR)
    b3=Button(win1,image=photRR,command=newreg).place(x=150,y=380)
    userrRRR = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\back.png")
    userrRRR = userrRRR.resize((40, 30))
    photRRR = ImageTk.PhotoImage(userrRRR)
    b2=Button(win1,image=photRRR,command=bk).place(x=210,y=430)
    win1.resizable(False,False)
    win1.mainloop()
    
from tkinter import*
import sqlite3 as sq
from tkinter import messagebox,ttk

global e1,e2,e3,e4,e5

def chef():
    def back():
        win2.withdraw()
        win.deiconify()
    
    #win1.withdraw()  # Hide the previous window
    global e1, e2, e3, e4, e5, category_combobox, win2
    win2 = Tk()
    win2.title("Chef")
    win2.geometry("800x650")  # Adjusted height for additional fields

    l = Label(win2, text="I AM CHEF", font=("Times", 25, "bold"))
    l.place(x=100, y=50)

    l1 = Label(win2, text="Recipe Name      : ")
    l1.place(x=100, y=100)
    e1 = Entry(win2, textvariable=StringVar(), width=50)
    e1.place(x=300, y=100)

    l2 = Label(win2, text="Main Ingredients : ")
    l2.place(x=100, y=150)
    e2 = Entry(win2, textvariable=StringVar(), width=50)
    e2.place(x=300, y=150)

    l3 = Label(win2, text="Description      : ")
    l3.place(x=100, y=200)
    e3 = Text(win2, width=50,height=8)
    e3.place(x=300, y=200)

    l4 = Label(win2, text="Preparation Time  : ")
    l4.place(x=100, y=350)
    e4 = Entry(win2, width=50)
    e4.place(x=300, y=350)

    # New Cuisine Label and Entry
    l5 = Label(win2, text="Cuisine           : ")
    l5.place(x=100, y=400)
    e5 = Entry(win2, width=50)
    e5.place(x=300, y=400)

    # New Category Label and Combobox
    l6 = Label(win2, text="Category         : ")
    l6.place(x=100, y=450)
    category_combobox = ttk.Combobox(win2, values=["Veg", "Non-Veg"], width=45)  # Create a Combobox
    category_combobox.place(x=300, y=450)

    b1 = Button(win2, text="Add", font=("Times", 20), command=insert)
    b1.place(x=150, y=550)
    
    b2 = Button(win2, text="Delete", font=("Times", 20), command=delete)
    b2.place(x=250, y=550)
    
    b3 = Button(win2, text="Back", font=("Times", 20), command=back)
    b3.place(x=500, y=550)
    
    b4 = Button(win2, text="My recipes", font=("Times", 20), command=mydishes)
    b4.place(x=350, y=550)
    win2.mainloop()
def mydishes():
    win2.withdraw()  

    def bck():
        dwin.withdraw()  
        win2.deiconify()  

    dwin = Toplevel()
    dwin.geometry("700x450")
    dwin.title("My Recipes")

    t = Text(dwin, height=25, width=85, bg="#efe6cf")
    t.place(x=7, y=2)

    a = cr.execute('SELECT * FROM RECIPE WHERE OWNER=?', (user,))
    s = a.fetchall()

    if not s:
        messagebox.showinfo("No Recipes", "You have not added any recipes yet.")
        dwin.withdraw()  
        win2.deiconify()
        return  
    for i in s:
        x = f"Recipe: {i[0]}\nIngredients: {i[1]}\nDescription: {i[2]}\nPreparation Time: {i[3]}\nRating:{i[5]}\n\n\n"
        t.insert(END, x)

    b1 = Button(dwin, text="Back", font=("Times", 15), bg="#efe6cf", command=bck)
    b1.place(x=300, y=410)

    dwin.resizable(False, False)
    dwin.mainloop()

def insert():
    try:
        # Get the selected category from the Combobox
        category = category_combobox.get()  # Assuming category_combobox is defined globally
        
        # Insert recipe details including the new fields
        cr.execute('INSERT INTO RECIPE (RECIPE_NAME, MAIN_INGREDIENT, DESCRIPTION, PREPARATION_TIME, CUISINE, CATEGORY, OWNER) VALUES (?, ?, ?, ?, ?, ?, ?) ',
                   (e1.get(), e2.get(), e3.get(), e4.get(), e5.get(), category, user))
        con.commit()
        messagebox.showinfo("Success", "New Recipe Inserted")
    except sq.Error as e:
        messagebox.showerror("Error", f"An error occurred: {e}")
        
def delete():
    a=cr.execute('SELECT * FROM RECIPE WHERE RECIPE_NAME=?',(e1.get(),))
    recipe_owner=[]
    for i in a:
        recipe_owner=i[4]
    if(user==recipe_owner):
        cr.execute('DELETE FROM RECIPE WHERE RECIPE_NAME=? and owner=?',(e1.get(),user))
        con.commit()
        print("Deleted")
        messagebox.showerror("Error","recipe deleted")
    else:
        messagebox.showerror("Error","This recipe is not created by you")
        e1.delete(0,END)

def searchbyname():
    new.withdraw()
    results = []  # Store search results
    current_recipe_index = 0  # Keep track of the current recipe being displayed

    def on_search():
        nonlocal results, current_recipe_index
        t.delete("0.0", "end")
        recipe_name = e1.get().strip()

        if not recipe_name:
            t.insert(END, "Please enter a recipe name.")
            rate_button.config(state=DISABLED)  # Disable Rate button if no input
            return

        # Query the database for recipes that match the entered name
        query = 'SELECT * FROM RECIPE WHERE RECIPE_NAME LIKE ?'
        res = cr.execute(query, ('%' + recipe_name + '%',))
        results = res.fetchall()

        if results:
            current_recipe_index = 0  # Start with the first result
            show_recipe(results[current_recipe_index])
            rate_button.config(state=NORMAL)  # Enable Rate button
            next_button.config(state=NORMAL)  # Enable Next button
            prev_button.config(state=DISABLED)  # Disable Previous button initially
        else:
            t.insert(END, "Recipe Not Found.")
            rate_button.config(state=DISABLED)  # Disable Rate button if no results
            next_button.config(state=DISABLED)  # Disable Next button
            prev_button.config(state=DISABLED)  # Disable Previous button

    def show_recipe(recipe):
        """Display the recipe details in the text widget."""
        t.delete("0.0", "end")
        ms = f"Recipe Name: {recipe[0]}\nIngredients: {recipe[1]}\nDescription: {recipe[2]}\nPreparation Time: {recipe[3]}\nRating: {recipe[4] if len(recipe) > 4 else 'Not rated'}\n\n"
        t.insert(END, ms)

    def next_recipe():
        """Show the next recipe if available."""
        nonlocal current_recipe_index
        if results and current_recipe_index < len(results) - 1:
            current_recipe_index += 1
            show_recipe(results[current_recipe_index])
            prev_button.config(state=NORMAL)  # Enable Previous button when moving forward
            if current_recipe_index == len(results) - 1:
                next_button.config(state=DISABLED)  # Disable Next button at the last recipe
        else:
            t.delete("0.0", "end")
            t.insert(END, "No more recipes.")

    def prev_recipe():
        """Show the previous recipe if available."""
        nonlocal current_recipe_index
        if results and current_recipe_index > 0:
            current_recipe_index -= 1
            show_recipe(results[current_recipe_index])
            next_button.config(state=NORMAL)  # Enable Next button when moving backward
            if current_recipe_index == 0:
                prev_button.config(state=DISABLED)  # Disable Previous button at the first recipe

    def rate_recipe():
        """Rate the currently displayed recipe."""
        if results:
            recipe_name = results[current_recipe_index][0]
            rating = askinteger("Rate Recipe", f"Rate the recipe '{recipe_name}' (0 to 5):", minvalue=0, maxvalue=5)
            if rating is not None:
                update_rating_in_db(recipe_name, rating)
                messagebox.showinfo("Rating Submitted", f"Thank you for rating '{recipe_name}' with a score of {rating}.")
                # Update the rating in the current recipe
                results[current_recipe_index] = (*results[current_recipe_index][:4], rating)
                show_recipe(results[current_recipe_index])

    def update_rating_in_db(recipe_name, new_rating):
        """Update the recipe rating in the database."""
        cr.execute('SELECT rating FROM RECIPE WHERE RECIPE_NAME=?', (recipe_name,))
        existing_ratings = cr.fetchall()

        if existing_ratings:
            total_rating = sum([r[0] for r in existing_ratings])
            count = len(existing_ratings)
            new_average = (total_rating + new_rating) / (count + 1)
        else:
            new_average = new_rating

        cr.execute('UPDATE RECIPE SET rating=? WHERE RECIPE_NAME=?', (new_average, recipe_name))
        con.commit()

    def bck():
        """Return to the previous window."""
        search_win.withdraw()
        new.deiconify()

    search_win = Toplevel()
    search_win.geometry("700x450")
    search_win.title("Search By Name")

    background = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\Beige and Brown Journal Food Presentation.png")
    background = background.resize((700, 450))
    background_photo = ImageTk.PhotoImage(background)
    background_label = Label(search_win, image=background_photo)
    background_label.image = background_photo
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    Label(search_win, text="Recipe Name:", bg="#f8d893").place(x=100, y=80)
    e1 = Entry(search_win, width=50, bg="#efe6cf")
    e1.place(x=260, y=80)

    t = Text(search_win, height=13, width=58, bg="#efe6cf")
    t.place(x=140, y=160)

    search_img = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\ENTERR.png")
    search_img = search_img.resize((80, 30))
    search_photo = ImageTk.PhotoImage(search_img)

    back_img = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\back.png")
    back_img = back_img.resize((40, 40))
    back_photo = ImageTk.PhotoImage(back_img)

    search_button = Button(search_win, image=search_photo, command=on_search)
    search_button.place(x=300, y=110)

    next_button = Button(search_win, text="Next", command=next_recipe, state=DISABLED)
    next_button.place(x=500, y=400)

    prev_button = Button(search_win, text="Previous", command=prev_recipe, state=DISABLED)
    prev_button.place(x=100, y=400)

    rate_button = Button(search_win, text="Rate", command=rate_recipe, state=DISABLED)
    rate_button.place(x=250, y=400)

    back_button = Button(search_win, image=back_photo, command=bck)
    back_button.place(x=320, y=400)

    search_win.resizable(False, False)
    search_win.mainloop()


def searchbyingredients():
    new.withdraw()
    results = []  # Store search results
    current_recipe_index = 0  # Keep track of the current recipe being displayed

    def on_search():
        nonlocal results, current_recipe_index
        t.delete("0.0", "end")
        ingredients = e1.get().split(',')
        ingredients = [ingredient.strip() for ingredient in ingredients]
        
        if not any(ingredients):
            t.insert(END, "Please enter at least one ingredient.")
            rate_button.config(state=DISABLED)  # Disable Rate button if no input
            return

        # Build query with placeholders for each ingredient
        query = "SELECT * FROM RECIPE WHERE " + " AND ".join([f"main_ingredient LIKE ?" for _ in ingredients])
        params = [f"%{ingredient}%" for ingredient in ingredients]
        res = cr.execute(query, params)
        results = res.fetchall()

        if results:
            current_recipe_index = 0  # Start with the first result
            show_recipe(results[current_recipe_index])
            rate_button.config(state=NORMAL)  # Enable Rate button
            next_button.config(state=NORMAL)  # Enable Next button
            prev_button.config(state=DISABLED)  # Disable Previous button initially
        else:
            t.insert(END, "No recipes found with the specified ingredients.")
            rate_button.config(state=DISABLED)  # Disable Rate button if no results
            next_button.config(state=DISABLED)  # Disable Next button
            prev_button.config(state=DISABLED)  # Disable Previous button

    def show_recipe(recipe):
        """Display the recipe details in the text widget."""
        t.delete("0.0", "end")
        ms = f"Recipe: {recipe[0]}\nIngredients: {recipe[1]}\nDescription: {recipe[2]}\nPreparation Time: {recipe[3]}\nRating: {recipe[5] if len(recipe) > 4 else 'Not rated'}\n\n"
        t.insert(END, ms)

    def next_recipe():
        """Show the next recipe if available."""
        nonlocal current_recipe_index
        if results and current_recipe_index < len(results) - 1:
            current_recipe_index += 1
            show_recipe(results[current_recipe_index])
            prev_button.config(state=NORMAL)  # Enable Previous button when moving forward
            if current_recipe_index == len(results) - 1:
                next_button.config(state=DISABLED)  # Disable Next button at the last recipe
        else:
            t.delete("0.0", "end")
            t.insert(END, "No more recipes.")

    def prev_recipe():
        """Show the previous recipe if available."""
        nonlocal current_recipe_index
        if results and current_recipe_index > 0:
            current_recipe_index -= 1
            show_recipe(results[current_recipe_index])
            next_button.config(state=NORMAL)  # Enable Next button when moving backward
            if current_recipe_index == 0:
                prev_button.config(state=DISABLED)  # Disable Previous button at the first recipe

    def rate_recipe():
        """Rate the currently displayed recipe."""
        if results:
            recipe_name = results[current_recipe_index][0]
            rating = askinteger("Rate Recipe", f"Rate the recipe '{recipe_name}' (0 to 5):", minvalue=0, maxvalue=5)
            if rating is not None:
                update_rating_in_db(recipe_name, rating)
                messagebox.showinfo("Rating Submitted", f"Thank you for rating '{recipe_name}' with a score of {rating}.")
                # Update the rating in the current recipe
                results[current_recipe_index] = (*results[current_recipe_index][:4], rating)
                show_recipe(results[current_recipe_index])

    def update_rating_in_db(recipe_name, new_rating):
        """Update the recipe rating in the database."""
        cr.execute('SELECT rating FROM RECIPE WHERE RECIPE_NAME=?', (recipe_name,))
        existing_ratings = cr.fetchall()

        if existing_ratings:
            total_rating = sum([r[0] for r in existing_ratings])
            count = len(existing_ratings)
            new_average = (total_rating + new_rating) / (count + 1)
        else:
            new_average = new_rating

        cr.execute('UPDATE RECIPE SET rating=? WHERE RECIPE_NAME=?', (new_average, recipe_name))
        con.commit()

    def bck():
        """Return to the previous window."""
        search_win.withdraw()
        new.deiconify()

    search_win = Toplevel()
    search_win.geometry("700x450")
    search_win.title("Search By Ingredients")

    background = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\Beige and Brown Journal Food Presentation.png")
    background = background.resize((700, 450))
    background_photo = ImageTk.PhotoImage(background)
    background_label = Label(search_win, image=background_photo)
    background_label.image = background_photo
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    Label(search_win, text="Enter ingredients :", bg="#f8d893").place(x=100, y=80)
    e1 = Entry(search_win, width=50, bg="#efe6cf")
    e1.place(x=260, y=80)

    t = Text(search_win, height=13, width=58, bg="#efe6cf")
    t.place(x=140, y=160)

    search_img = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\ENTERR.png")
    search_img = search_img.resize((80, 30))
    search_photo = ImageTk.PhotoImage(search_img)

    back_img = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\back.png")
    back_img = back_img.resize((40, 40))
    back_photo = ImageTk.PhotoImage(back_img)

    search_button = Button(search_win, image=search_photo, command=on_search)
    search_button.place(x=300, y=110)

    next_button = Button(search_win, text="Next", command=next_recipe, state=DISABLED)
    next_button.place(x=500, y=400)

    prev_button = Button(search_win, text="Previous", command=prev_recipe, state=DISABLED)
    prev_button.place(x=100, y=400)

    rate_button = Button(search_win, text="Rate", command=rate_recipe, state=DISABLED)
    rate_button.place(x=250, y=400)

    back_button = Button(search_win, image=back_photo, command=bck)
    back_button.place(x=320, y=400)

    search_win.resizable(False, False)
    search_win.mainloop()

    
def topdishes():
    new.withdraw()
    def bk():
        new.deiconify()
        topdishwin.withdraw()
        
    topdishwin=Tk()
    topdishwin.geometry("700x450")
    topdishwin.title("Top dishes")
    t = Text(topdishwin, height=25, width=85,bg="#efe6cf")
    t.place(x=7, y=1)
    con=sq.connect("recipes.db")
    cr=con.cursor()
    x=(cr.execute("SELECT * FROM RECIPE ORDER BY RATING DESC")).fetchall()
    for i in range(10):
        ms = f"\nRecipe: {x[i][0]}\nIngredients: {x[i][1]}\nDescription: {x[i][2]}\nPreparation Time: {x[i][3]}\nRating: {x[i][5]}\n"
        t.insert(END, ms)
    b=Button(topdishwin,text="Back", font=("Times", 15), bg="#efe6cf",command=bk)
    b.place(x=300,y=410)
    topdishwin.resizable(False,False)
    topdishwin.mainloop()
    
def recipe():
    win.withdraw()
    def bck():
        win.deiconify()
        new.withdraw()
    global new
    new = Toplevel()
    new.title("Need Recipe")
    new.geometry("700x450")
    background_img = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\Beige and Brown Journal Food Presentation.png")
    background_img = background_img.resize((700, 450))  
    background_photo = ImageTk.PhotoImage(background_img)
    background_label = Label(new, image=background_photo)
    background_label.image = background_photo  
    background_label.place(x=0, y=0, relwidth=1, relheight=1)
    imageee = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\SEARCH BY NAME.png")
    imageee = imageee.resize((200, 60))
    photoo = ImageTk.PhotoImage(imageee)
    imageeee = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\SEARCH BY INGREDIENT.png")
    imageeee = imageeee.resize((200, 60))
    photooo = ImageTk.PhotoImage(imageeee)
    image = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\TOP 10 DISHES.png")
    image = image.resize((160, 60))
    photo_top_dishes = ImageTk.PhotoImage(image)
    ima = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\back.png")
    ima = ima.resize((40, 40))
    photo_back = ImageTk.PhotoImage(ima)
    b1 = Button(new, image=photoo, command=searchbyname)
    b1.place(x=120, y=120)
    b2 = Button(new, image=photooo, command=searchbyingredients)
    b2.place(x=400, y=120)
    b3 = Button(new, image=photo_top_dishes, command=topdishes)
    b3.place(x=280, y=260)
    b5 = Button(new, image=photo_back, command=bck)
    b5.place(x=320, y=380)
    new.resizable(False,False)
    new.mainloop()
    
imageee = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\IM CHEF.png")
imageee = imageee.resize((160,60))
photoo = ImageTk.PhotoImage(imageee)

imageeee = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\NEED RECIPE.png")
imageeee = imageeee.resize((160,60))
photooo = ImageTk.PhotoImage(imageeee) 

image = Image.open(r"C:\Users\kiran suresh pillai\OneDrive\Desktop\recipes\sign-out.png")
image = image.resize((40, 40))
photo = ImageTk.PhotoImage(image)  

b1 = Button(win, image=photoo, command=passwin)
b1.place(x=110, y=200)

b2 = Button(win, image=photooo, command=recipe)
b2.place(x=400, y=200)

b3 = Button(win, image=photo, command=win.destroy, borderwidth=0)
b3.place(x=320, y=300)
win.resizable(False,False)
win.mainloop()
