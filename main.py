import tkinter as tk 
uname = "Joe"
pwd = "123456789"
def submit():
    u = username.get()
    p = password.get()
    if uname == u and pwd == p:
        message = "Login succesful"
    else :
        message= "Login failed"
    window.destroy()
    new_window = tk.Tk()
    new_window.geometry("400x300")
    new_window.title("Profile")

    title = tk.Label(new_window,text=message,fg="black", font=("Ariel",17, "bold"))
    title.place(relx= 0.5,rely= 0.5, anchor="center")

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