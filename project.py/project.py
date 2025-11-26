from tkinter import *
from tkinter import ttk
from db import Database 
from tkinter import messagebox
db=Database("Employee.db")
root=Tk()
root.title("Employee Management System")
root.geometry("1920x1080+0+0")
root.config(bg="#2c3e58")
root.state("zoomed")

name=StringVar()
age=StringVar()
doj=StringVar()
gender=StringVar()
email=StringVar()
contact=StringVar()
address=StringVar()


entries_frame=Frame(root,bg="#535c68")
entries_frame.pack(side=TOP,fill=X)
title=Label(entries_frame,text="Employee Management System",font=("Calibri",18,"bold"),bg="#535c68",fg="white")
title.grid(row=0,columnspan=2,padx=10,pady=20)

lblname=Label(entries_frame,text="Name",font=("Calibri",16),bg="#535c68",fg="white")
lblname.grid(row=1,column=0,sticky="w")
txtname=Entry(entries_frame,textvariable=name,font=("Calibri",16),width=30)
txtname.grid(row=1,column=1,padx=10,sticky="w")


lblage=Label(entries_frame,text="Age",font=("Calibri",16),bg="#535c68",fg="white")
lblage.grid(row=1,column=2,sticky="w")
txtage=Entry(entries_frame,textvariable=age,font=("Calibri",16),width=30)
txtage.grid(row=1,column=3,padx=10,pady=10,sticky="w")

lbldoj=Label(entries_frame,text="D.O.J",font=("Calibri",16),bg="#535c68",fg="white")
lbldoj.grid(row=2,column=0,sticky="w")
txtdoj=Entry(entries_frame,textvariable=doj,font=("Calibri",16),width=30)
txtdoj.grid(row=2,column=1,padx=10,pady=10,sticky="w")


lblgender=Label(entries_frame,text="Gender",font=("Calibri",16),bg="#535c68",fg="white")
lblgender.grid(row=2,column=2,sticky="w")
combobox=ttk.Combobox(entries_frame,font=("Calibri",16),width=28,textvariable=gender,state="readonly")
combobox["values"]=("Male","Female")
combobox.grid(row=2,column=3,sticky="w",padx=10,)
                      
                      

lblemail=Label(entries_frame,text="Email",font=("Calibri",16),bg="#535c68",fg="white")
lblemail.grid(row=3,column=0,sticky="w")
txtemail=Entry(entries_frame,textvariable=email,font=("Calibri",16),width=30)
txtemail.grid(row=3,column=1,padx=10,pady=10,sticky="w")

lblcontact=Label(entries_frame,text="Contact",font=("Calibri",16),bg="#535c68",fg="white")
lblcontact.grid(row=3,column=2,sticky="w")
txtcontact=Entry(entries_frame,textvariable=contact,font=("Calibri",16),width=30)
txtcontact.grid(row=3,column=3,padx=10,pady=10,sticky="w")


lbladdress=Label(entries_frame,text="Contact",font=("Calibri",16),bg="#535c68",fg="white")
lbladdress.grid(row=4,column=0,sticky="w")
txtaddress=Text(entries_frame,width=85,height=5,font=("Calibri",16))
txtaddress.grid(row=5,column=0,padx=10,sticky="w",columnspan=4)

def getData(event):
    selectedrow=tv.focus()
    data=tv.item(selectedrow)
    global row
    row=data["values"]
    name.set(row[1])
    age.set(row[2])
    doj.set(row[3])
    email.set(row[4])
    gender.set(row[5])
    contact.set(row[6])
    txtaddress.delete(1.0,END)
    txtaddress.insert(END,row[7])
def display_all():
    tv.delete(*tv.get_children())
    for row in db.fetch():
        tv.insert("",END,values=row)

def add_employee():
    if txtname.get()=="" or txtage.get()=="" or txtdoj.get()=="" or combobox.get()=="" or txtemail.get()=="" or txtcontact.get()=="" or txtaddress.get(1.0,END)=="":
        messagebox.showerror("Erroe in Input","Please Fill all the details")
        return
    db.insert(txtname.get(),txtage.get(),txtdoj.get(),txtemail.get(),combobox.get(),txtcontact.get(),txtaddress.get(1.0,END))
    messagebox.showinfo("Success","Record Inserted")
    clearAll_employee()
    display_all()
   
def update_employee():
    if txtname.get()=="" or txtage.get()=="" or txtdoj.get()=="" or combobox.get()=="" or txtemail.get()=="" or txtcontact.get()=="" or txtaddress.get(1.0,END)=="":
        messagebox.showerror("Erroe in Input","Please Fill all the details")
        return
    db.update(txtname.get(),txtage.get(),txtdoj.get(),txtemail.get(),combobox.get(),txtcontact.get(),txtaddress.get(1.0,END),row[0])
    messagebox.showinfo("Success","Record Updated")
    clearAll_employee()
    display_all()
   
    
    
    

def delete_employee():
  db.delete(row[0])
  clearAll_employee()
  display_all()



def clearAll_employee():
   name.set("")
   age.set("")
   doj.set("")
   gender.set("")
   email.set("")
   contact.set("")
   txtaddress.delete(1.0,END)


btn_frame=Frame(entries_frame,bg="#535c68")
btn_frame.grid(row=6,column=0,padx=10,pady=10,sticky="w")
btn_add=Button(btn_frame,command=add_employee,text="Add Details",width=15,font=("Calibri",16,"bold"),bg="green",fg="white",bd=0)
btn_add.grid(row=0,column=1)


btn_frame=Frame(entries_frame,bg="#535c68")
btn_frame.grid(row=6,column=1,padx=10,pady=10,sticky="w",columnspan=3)
btn_edit=Button(btn_frame,command=update_employee,text="Edit Details",width=15,font=("Calibri",16,"bold"),bg="violet",fg="white",bd=0)
btn_edit.grid(row=0,column=2)


btn_frame=Frame(entries_frame,bg="#535c68")
btn_frame.grid(row=6,column=2,padx=10,pady=10,sticky="w")
btn_delete=Button(btn_frame,command=delete_employee,text="Delete Details",width=15,font=("Calibri",16,"bold"),bg="red",fg="white",bd=0)
btn_delete.grid(row=0,column=3,columnspan=4)


btn_frame=Frame(entries_frame,bg="#535c68")
btn_frame.grid(row=6,column=3,padx=10,pady=10,sticky="w")
btn_clear=Button(btn_frame,command=clearAll_employee,text="Clear Details",width=15,font=("Calibri",16,"bold"),bg="yellow",fg="white",bd=0)
btn_clear.grid(row=0,column=4,columnspan=4)

tree_frame=Frame(root,bg="#ecf0f1")
tree_frame.place(x=0,y=450,width=1980,height=520)

style=ttk.Style()
style.configure("mystyle.Treeview",font=("Calibri",18),rowheight=58)
style.configure("mystyle.Treeview.heading",font=("Calibri",18))
tv=ttk.Treeview(tree_frame,columns=(1,2,3,4,5,6,7,8,),style="mystyle.Treeview")
tv.heading("1",text="ID")
tv.column("1",width=5)
tv.heading("2",text="Name")
tv.heading("3",text="Age")
tv.column("3",width=5)
tv.heading("4",text="D.O.B")
tv.column("4",width=10)
tv.heading("5",text="Email")
tv.heading("6",text="Gender")
tv.column("6",width=10)
tv.heading("7",text="Contact")
tv.heading("8",text="Address")
tv.pack(fill=X)
tv.bind("<ButtonRelease-1>",getData)
tv["show"]="headings"








root.mainloop()

