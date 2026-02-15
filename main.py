import tkinter as tk 
uname = "Joe"
pwd = "Raa15***"
def valid_email(email):
    # email= "Joe.Ch@gmail.com"     ["Joe.Ch", "gmail.com"]
    domain= email.split("@")[-1]
    if email[0].isalpha() or email[0].isdigit():

        if "." in domain and domain.endswith(".com"):
            return True
        else:
            return False
        
    else:
        return False
        
def valid_password(password):
    for char in password :
        if char.isupper():
            upper = True
        elif char.islower():
            lower= True
        elif char.isdigit():
            digit = True
        else:
            symbol =True
    
    if len(password) > 8 and upper and lower and digit and symbol:
        return True
    else:
        return False


def submit():
    u = username.get()
    p = password.get()
    window.destroy()
    new_window=tk.Tk()
    new_window.geometry("400x300")
    # if uname == u and pwd == p:
    if valid_email(u) and valid_password(p) :
        # message = "Login succesful"
        title= tk.Label(new_window,text="Personal Details",fg="black",font = ("Ariel",16,"bold"))
        title.grid(row = 0, columnspan=3,pady=10)

        name= tk.Label(new_window,text="Name : Alex",fg="black",font=("Ariel",12))
        name.grid(row=1,columnspan=2,pady=10,padx=10,sticky="w")

        age = tk.Label(new_window,text= "Age: 13", fg= "black",font=("Ariel",12))
        age.grid(row=2,columnspan=2,pady=10,padx=10,sticky="w")

        gender = tk.Label(new_window,text= "Gender", fg= "black",font=("Ariel",12))
        gender.grid(row=1,columnspan=3,pady=10,padx=10,sticky="w")

        male = tk.Radiobutton(new_window,text = "Male",value= "Male",font=("Ariel",12))
        male.grid(row=2,column=3,sticky="w")

        female = tk.Radiobutton(new_window,text = "Female",value= "Female",font=("Ariel",12))
        female.grid(row=3,column=3,sticky="w")

        country =tk.Label(new_window,text= "Country : Indonesia",fg= "black",font=("Ariel",12))
        country.grid(row = 3, columnspan=2,pady=10,padx= 10, sticky="w")

    else :
        title= tk.Label(new_window,text="Login Failed",fg="black",font=("Ariel",17,"bold"))
        title.place(relx=0.5,rely=0.5,anchor="center")


window = tk.Tk()
window.geometry("400x300")
window['bg']= "grey"
window.title("Login")
# main_frame = tk.Frame(window)
# main_frame.pack(anchor="center",pady=40,padx =40)


title= tk.Label(window, text="Login", fg = "Black" ,bg="white",font =("Ariel",16))
title.grid(row=0, columnspan= 2,padx = 30,pady= 30)

username_label = tk.Label(window, text= "Username: ", fg ="black",font=("Ariel",12))
username_label.grid(row=1,column = 0,pady=10,padx=10 )

username = tk.Entry(window, fg="black", bg="white",width=15,font=("Ariel",12))
username.grid(row = 1, column=1,pady=10,padx=10)

password_lable = tk.Label(window, text= " Password : ", fg = "black",font=("Ariel",12))
password_lable.grid(row= 2, column= 0 ,padx=10,pady=10)

password = tk.Entry(window,show="*",fg="black", bg="white",font=("Ariel",12))
password.grid(row= 2, column=1,padx=10,pady=10)

button = tk.Button(window,text = "Submit",command=submit,fg = "white",bg ="green",width=10,font =("Ariel",15))
button.grid(row=3,columnspan=2,pady=10)

window.mainloop()