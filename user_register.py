import mysql.connector as mysql
import tkinter as gui
import tkinter.messagebox
import time

#connection to mysql database
cn=mysql.connect(database='userdatabase1',user="root",password="nivasanalysis@2026")

#create gui window
w=gui.Tk()
w.geometry("300x200")
w.title("user register")


#define labels and entry fields for name username, and password
l1=gui.Label(w,text='Name',font=("Arial",14))
l2=gui.Label(w,text='Username',font=("Arial",14))
l3=gui.Label(w,text='password',font=("Arial",14))

e1=gui.Entry(w,width=20,font=("Arial",14))
e2=gui.Entry(w,width=20,font=("Arial",14))
e3=gui.Entry(w,width=20,font=("Arial",14),show='*')



#define a func to register the user
def register():
    c=cn.cursor()
    try:
        name=e1.get()
        user=e2.get()
        pwd=e3.get()
        rolln0=int(time.time())
        sql=("insert into user_register values(%s,%s,%s,%s)")
        values=(rolln0,name,user,pwd)
        c.execute(sql,values)
        tkinter.messagebox.showinfo(title="info",message="User Registered...")
        cn.commit()
        e1.delete(0,gui.END)     #cleare the rollno entry field
        e2.delete(0,gui.END)      #cleare the name entry field
        e3.delete(0,gui.END)         #claer the pwd field
    
    except:
        tkinter.messagebox.showerror(title="error",message="error in registering user")


#for close button
def close():
    w.destroy()


b1=gui.Button(w,text="Register",font=("Arial",14),command=register)
b2=gui.Button(w,text="Exit",width=10,font=("Arial",14),command=close)


#place labels, entry fields and buttons in the window
l1.grid(row=1,column=1)
l2.grid(row=2,column=1)
l3.grid(row=3,column=1)

e1.grid(row=1,column=2)
e2.grid(row=2,column=2)
e3.grid(row=3,column=2)

b1.grid(row=4,column=1)
b2.grid(row=4,column=2)




w.mainloop()