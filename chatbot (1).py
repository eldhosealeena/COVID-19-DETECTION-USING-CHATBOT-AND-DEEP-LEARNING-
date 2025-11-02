from tkinter import *
from tkinter import messagebox,filedialog
from tkinter import ttk
from PIL import ImageTk,Image
import time
import sqlite3
count=0
answer=[None,None,None,None,None,None,None,None,None,None]
with sqlite3.connect('covid_info.db') as db:
    c = db.cursor()
c.execute('CREATE TABLE IF NOT EXISTS patients_info (Name text,Address text,Gender text,Age text,Phone text,Result text );')
db.commit()
db.close()
class Values:
    def Validate(self, Name, Age, Phone):
        if not (Name.isalpha()):
            return "Name"
        elif not (Age.isdigit() and (len(Age) == 2)):
            return "Age"
        elif not (Phone.isdigit() and (len(Phone) == 10)):
            return "Phone"
        else:
            return "SUCCESS"
class chatbot:
    def __init__(self):
        self.root=Tk()
        self.root.title("Chatbot")
        self.root.geometry("720x500")
        self.root.configure(bg='white')
        self.var=IntVar()
        self.var1=IntVar()
        self.var2=IntVar()
        self.var3=IntVar()
        self.var4=IntVar()
        self.var5=IntVar()
        self.var6=IntVar()
        self.var7=IntVar()
        self.var8=IntVar()
        self.var9=IntVar()
        self.name=StringVar()
        self.address=StringVar()
        self.age=StringVar()
        self.phone=StringVar()
        self.var0=IntVar()
        self.details()
    def details(self):
        self.root.geometry("720x500")
        self.root.configure(bg='white')
        self.name.set('')
        self.address.set('')
        self.age.set('')
        self.phone.set('')
        
        self.title=Label(self.root,text='Enter Details',font=('times new roman',40,'bold'),fg='green',bd=10,bg='white')
        self.title.grid(row=1,column=2,padx=50,pady=10)
        self.lblname=Label(self.root,text='Name',font=('times new roman',20,'bold'),bg='white')
        self.lblname.grid(row=4,column=1,padx=20,pady=10)
        self.txtname=Entry(self.root,bd=1,textvariable=self.name,relief=SOLID,font=("",15))
        self.txtname.grid(row=4,column=2,padx=20)
        self.lbladd=Label(self.root,text='Addess',font=('times new roman',20,'bold'),bg='white')
        self.lbladd.grid(row=5,column=1,padx=20,pady=10)
        self.txtadd=Entry(self.root,bd=1,textvariable=self.address,relief=SOLID,font=("",15))
        self.txtadd.grid(row=5,column=2,padx=20)
        self.lblgen=Label(self.root,text='Gender',font=('times new roman',20,'bold'),bg='white')
        self.lblgen.grid(row=6,column=1,padx=20,pady=10)
        self.r10=Radiobutton(self.root, text="Male", variable=self.var0,value=1,command=self.selection0,bg='white')
        self.r10.place(x=250,y=235)
        self.r20=Radiobutton(self.root, text="Female", variable=self.var0,value=2,command=self.selection0,bg='white')
        self.r20.place(x=310,y=235)
        self.r30=Radiobutton(self.root, text="Transgender", variable=self.var0,value=3,command=self.selection0,bg='white')
        self.r30.place(x=382,y=235)
        self.lblage=Label(self.root,text='Age',font=('times new roman',20,'bold'),bg='white')
        self.lblage.grid(row=7,column=1,padx=20,pady=10)
        self.txtage=Entry(self.root,bd=1,textvariable=self.age,relief=SOLID,font=("",15))
        self.txtage.grid(row=7,column=2,padx=20)
        self.lblph=Label(self.root,text='Phone no',font=('times new roman',20,'bold'),bg='white')
        self.lblph.grid(row=8,column=1,padx=20,pady=10)
        self.txtph=Entry(self.root,bd=1,textvariable=self.phone,relief=SOLID,font=("",15))
        self.txtph.grid(row=8,column=2,padx=20)
        
      
        self.B0 = Button(self.root, text ="Next",command=self.question)
        self.B0.place(x=300,y=420)
        self.B = Button(self.root, text ="Next",command=self.go)
        
        self.B1 = Button(self.root, text ="Submit",command=self.submit)
        self.B2 = Button(self.root, text ="Back",command=self.back)

    def question(self):
        
        self.values = Values()
        self.test = self.values.Validate(self.name.get(),self.age.get(),self.phone.get())
        if self.name.get()=="" or self.address.get()=="" or self.age.get()=="" or self.phone.get()=="":
             messagebox.showerror("Error","All fields are required!!")
        elif(self.test == "SUCCESS"):
            with sqlite3.connect('covid_info.db') as db:
                c = db.cursor()
            insert = 'INSERT INTO patients_info(Name,Address,Gender,Age,Phone,Result) VALUES(?,?,?,?,?,?)'
            c.execute(insert,[self.name.get(),self.address.get(),self.A0,self.age.get(),self.phone.get(),1])
            db.commit()
            self.root.geometry("720x250")
            self.B0.place_forget()
            self.title.grid_forget()
            self.lblname.grid_forget()
            self.txtname.grid_forget()
            self.lbladd.grid_forget()
            self.txtadd.grid_forget()
            self.lblgen.grid_forget()
            self.r10.place_forget()
            self.r20.place_forget()
            self.r30.place_forget()
            self.lblage.grid_forget()
            self.txtage.grid_forget()
            self.lblph.grid_forget()
            self.txtph.grid_forget()
            self.B.place(x=300,y=200)
            self.Q1=Label(self.root,text='1. Do you suffer any of the given disease',bg='white',font=('times new roman',25,'bold'))
            self.r11=Radiobutton(self.root, text="Fever",font=('times new roman',15,'bold'), variable=self.var,value=1,command=self.selection,bg='white')
            self.r12=Radiobutton(self.root, text="Dry Cough",font=('times new roman',15,'bold'), variable=self.var,value=2,command=self.selection,bg='white')
            self.r13=Radiobutton(self.root, text="Aches and pains",font=('times new roman',15,'bold'), variable=self.var,value=3,command=self.selection,bg='white')
            self.r14=Radiobutton(self.root, text="None of the above",font=('times new roman',15,'bold'), variable=self.var,value=4,command=self.selection,bg='white')

            self.Q2=Label(self.root,text='2. Is there is any difficulty in breathing',bg='white',font=('times new roman',25,'bold'))
            self.r21=Radiobutton(self.root, text="Yes",font=('times new roman',15,'bold'), variable=self.var1,value=1,command=self.selection1,bg='white')
            self.r22=Radiobutton(self.root, text="No",font=('times new roman',15,'bold'), variable=self.var1,value=2,command=self.selection1,bg='white')

            self.Q3=Label(self.root,text='3. Do you have chest pain',bg='white',font=('times new roman',25,'bold'))
            self.r31=Radiobutton(self.root, text="Yes",font=('times new roman',15,'bold'), variable=self.var2,value=1,command=self.selection2,bg='white')
            self.r32=Radiobutton(self.root, text="No",font=('times new roman',15,'bold'), variable=self.var2,value=2,command=self.selection2,bg='white')

            self.Q4=Label(self.root,text='4. Is there is any loss of smell or taste',bg='white',font=('times new roman',25,'bold'))
            self.r41=Radiobutton(self.root, text="Yes",font=('times new roman',15,'bold'), variable=self.var3,value=1,command=self.selection3,bg='white')
            self.r42=Radiobutton(self.root, text="No",font=('times new roman',15,'bold'), variable=self.var3,value=2,command=self.selection3,bg='white')

            self.Q5=Label(self.root,text='5. What about your blood pressure',bg='white',font=('times new roman',25,'bold'))
            self.r51=Radiobutton(self.root, text="High",font=('times new roman',15,'bold'), variable=self.var4,value=1,command=self.selection4,bg='white')
            self.r52=Radiobutton(self.root, text="Low",font=('times new roman',15,'bold'), variable=self.var4,value=2,command=self.selection4,bg='white')
            self.r53=Radiobutton(self.root, text="Normal",font=('times new roman',15,'bold'), variable=self.var4,value=3,command=self.selection4,bg='white')

            self.Q6=Label(self.root,text='6. How many days ago did your fever start',bg='white',font=('times new roman',25,'bold'))
            self.r61=Radiobutton(self.root, text="2",font=('times new roman',15,'bold'), variable=self.var5,value=1,command=self.selection5,bg='white')
            self.r62=Radiobutton(self.root, text="3",font=('times new roman',15,'bold'), variable=self.var5,value=2,command=self.selection5,bg='white')
            self.r63=Radiobutton(self.root, text="5",font=('times new roman',15,'bold'), variable=self.var5,value=3,command=self.selection5,bg='white')

            self.Q7=Label(self.root,text='7. Do you have headache',bg='white',font=('times new roman',25,'bold'))
            self.r71=Radiobutton(self.root, text="Yes",font=('times new roman',15,'bold'), variable=self.var6,value=1,command=self.selection6,bg='white')
            self.r72=Radiobutton(self.root, text="No",font=('times new roman',15,'bold'), variable=self.var6,value=2,command=self.selection6,bg='white')

            self.Q8=Label(self.root,text='8. What about your boody temparature',bg='white',font=('times new roman',25,'bold'))
            self.r81=Radiobutton(self.root, text="High",font=('times new roman',15,'bold'), variable=self.var7,value=1,command=self.selection7,bg='white')
            self.r82=Radiobutton(self.root, text="Low",font=('times new roman',15,'bold'), variable=self.var7,value=2,command=self.selection7,bg='white')
            self.r83=Radiobutton(self.root, text="Normal",font=('times new roman',15,'bold'), variable=self.var7,value=3,command=self.selection7,bg='white')

            self.Q9=Label(self.root,text='9. Do you feel tiredness but no fever',bg='white',font=('times new roman',25,'bold'))
            self.r91=Radiobutton(self.root, text="Yes",font=('times new roman',15,'bold'), variable=self.var8,value=1,command=self.selection8,bg='white')
            self.r92=Radiobutton(self.root, text="No",font=('times new roman',15,'bold'), variable=self.var8,value=2,command=self.selection8,bg='white')

            self.Q10=Label(self.root,text='10. Is anyone else in your home covid positive ',bg='white',font=('times new roman',25,'bold'))
            self.r101=Radiobutton(self.root, text="Yes",font=('times new roman',15,'bold'), variable=self.var9,value=1,command=self.selection9,bg='white')
            self.r102=Radiobutton(self.root, text="No",font=('times new roman',15,'bold'), variable=self.var9,value=2,command=self.selection9,bg='white')
            self.go()
        else:
            self.valueErrorMessage = "Invalid input in field " + self.test 
            messagebox.showerror("Value Error", self.valueErrorMessage)
        self.root.mainloop()
        
    def go(self):
        global count
        count=count+1
        print(count)
        if(count==1):
            
            self.Q1.place(x=25,y=25)
            self.r11.place(x=30,y=100)
            self.r12.place(x=120,y=100)
            self.r13.place(x=250,y=100)
            self.r14.place(x=420,y=100)
            self.B.place(x=300,y=200)
            self.B2.place_forget()
            self.B1.place_forget()
            self.Q2.place_forget()
            self.r21.place_forget()
            self.r22.place_forget()
        
        if(count==2):
            self.Q1.place_forget()
            self.r11.place_forget()
            self.r12.place_forget()
            self.r13.place_forget()
            self.r14.place_forget()
            self.Q2.place(x=25,y=25) 
            self.r21.place(x=70,y=100) 
            self.r22.place(x=160,y=100)
            self.B.place(x=400,y=200)
            self.B2.place(x=300,y=200)
            self.B1.place_forget()
            self.Q3.place_forget()
            self.r31.place_forget()
            self.r32.place_forget()
        if(count==3):
            self.Q2.place_forget()
            self.r21.place_forget()
            self.r22.place_forget()
            self.Q3.place(x=25,y=25)
            self.r31.place(x=70,y=100)
            self.r32.place(x=160,y=100)
            self.B.place(x=400,y=200)
            self.B2.place(x=300,y=200)
            self.B1.place_forget()
            self.Q4.place_forget()
            self.r41.place_forget()
            self.r42.place_forget()
            
        if(count==4):
            self.Q3.place_forget()
            self.r31.place_forget()
            self.r32.place_forget()
            self.Q4.place(x=25,y=25)
            self.r41.place(x=70,y=100)
            self.r42.place(x=160,y=100)
            self.B.place(x=400,y=200)
            self.B2.place(x=300,y=200)
            self.B1.place_forget()
            self.Q5.place_forget()
            self.r51.place_forget()
            self.r52.place_forget()
            self.r53.place_forget()
        if(count==5):
            self.Q4.place_forget()
            self.r41.place_forget()
            self.r42.place_forget()
            self.Q5.place(x=25,y=25)
            self.r51.place(x=70,y=100)
            self.r52.place(x=160,y=100)
            self.r53.place(x=250,y=100)
            self.B.place(x=400,y=200)
            self.B2.place(x=300,y=200)
            self.B1.place_forget()
            self.Q6.place_forget()
            self.r61.place_forget()
            self.r62.place_forget()
            self.r63.place_forget()
        if(count==6):
            self.Q5.place_forget()
            self.r51.place_forget()
            self.r52.place_forget()
            self.r53.place_forget()
            self.Q6.place(x=25,y=25)
            self.r61.place(x=70,y=100)
            self.r62.place(x=160,y=100)
            self.r63.place(x=250,y=100)
            self.B.place(x=400,y=200)
            self.B2.place(x=300,y=200)
            self.B1.place_forget()
            self.Q7.place_forget()
            self.r71.place_forget()
            self.r72.place_forget()
        if(count==7):
            self.Q6.place_forget()
            self.r61.place_forget()
            self.r62.place_forget()
            self.r63.place_forget()
            self.Q7.place(x=25,y=25)
            self.r71.place(x=70,y=100)
            self.r72.place(x=160,y=100)
            self.B.place(x=400,y=200)
            self.B2.place(x=300,y=200)
            self.B1.place_forget()
            self.Q8.place_forget()
            self.r81.place_forget()
            self.r82.place_forget()
            self.r83.place_forget()
        if(count==8):
            self.Q7.place_forget()
            self.r71.place_forget()
            self.r72.place_forget()
            self.Q8.place(x=25,y=25)
            self.r81.place(x=70,y=100)
            self.r82.place(x=160,y=100)
            self.r83.place(x=250,y=100)
            self.B.place(x=400,y=200)
            self.B2.place(x=300,y=200)
            self.B1.place_forget()
            self.Q9.place_forget()
            self.r91.place_forget()
            self.r92.place_forget()
        if(count==9):
            self.Q8.place_forget()
            self.r81.place_forget()
            self.r82.place_forget()
            self.r83.place_forget()
            self.Q9.place(x=25,y=25)
            self.r91.place(x=70,y=100)
            self.r92.place(x=160,y=100)
            self.B.place(x=400,y=200)
            self.B2.place(x=300,y=200)
            self.B1.place_forget()
            self.Q10.place_forget()
            self.r101.place_forget()
            self.r102.place_forget()
        if(count==10):
            self.Q9.place_forget()
            self.r91.place_forget()
            self.r92.place_forget()
            self.Q10.place(x=25,y=25)
            self.r101.place(x=70,y=100)
            self.r102.place(x=160,y=100)
            self.B.place_forget()
            
            self.B1.place(x=400,y=200)
            self.B2.place(x=300,y=200)

    def back(self):
        global count
        count=count-2
        self.go()
    def selection0(self):
        choice = self.var0.get()
        
        
        if choice==1:
            self.A0='Male'
        elif choice==2:
            self.A0='Female'
        else:
            self.A0='Transgender'
            
    def selection(self):
        choice = self.var.get()
        
        
        if choice==1:
            self.A1='Fever'
        elif choice==2:
            self.A1='Dry Cough'
        elif choice==3:
            self.A1='Aches and pains'
        else:
            self.A1='All of the above'
        print(self.A1)
        answer[0]=(self.A1)
    def selection1(self):
        choice = self.var1.get()
       
        if choice==1:
            self.A2='Yes'
        else:
            self.A2='No'
        print(self.A2)
        answer[1]=(self.A2)
    def selection2(self):
        choice = self.var2.get()
        if choice==1:
            self.A3='Yes'
        else:
            self.A3='No'
        print(self.A3)
        answer[2]=(self.A3)
    def selection3(self):
        choice = self.var3.get()
        if choice==1:
            self.A4='Yes'
        else:
            self.A4='No'
        print(self.A4)
        answer[3]=(self.A4)
    def selection4(self):
        choice = self.var4.get()
        if choice==1:
            self.A5='High'
        elif choice==2:
            self.A5='Low'
        else:
            self.A5='Normal'
        print(self.A5)
        answer[4]=(self.A5)
    def selection5(self):
        choice = self.var5.get()
        if choice==1:
            self.A6='1'
        elif choice==2:
            self.A6='3'
        else:
            self.A6='5'
        print(self.A6)
        answer[5]=(self.A6)
    def selection6(self):
        choice = self.var6.get()
        if choice==1:
            self.A7='Yes'
        else:
            self.A7='No'
        print(self.A7)
        answer[6]=(self.A7)
    def selection7(self):
        choice = self.var7.get()
        if choice==1:
            self.A8='High'
        elif choice==2:
            self.A8='Low'
        else:
            self.A8='Normal'
        print(self.A8)
        answer[7]=(self.A8)
    def selection8(self):
        choice = self.var8.get()
        if choice==1:
            self.A9='Yes'
        else:
            self.A9='No'
        print(self.A9)
        answer[8]=(self.A9)
    def selection9(self):
        choice = self.var9.get()
        if choice==1:
            self.A10='Yes'
        else:
            self.A10='No'
        print(self.A10)
        answer[9]=(self.A10)
    def submit(self):
        print(answer)
        if answer[3]=='Yes':
            with sqlite3.connect('covid_info.db') as db:
                c = db.cursor()

            self.sql_update_query = """Update patients_info set Result = ?  where Name = ?"""
        
            self.columnValues = ("you might have covid positive",self.name.get())
            c.execute(self.sql_update_query,self.columnValues)
            db.commit()
            messagebox.showinfo("Result","you might have covid positive")
        elif answer[9]=='Yes' and answer[0]=='Fever' and answer[1]=='Yes':
            with sqlite3.connect('covid_info.db') as db:
                c = db.cursor()

            self.sql_update_query = """Update patients_info set Result = ?  where Name = ?"""
        
            self.columnValues = ("Please do RTPSR test",self.name.get())
            c.execute(self.sql_update_query,self.columnValues)
            db.commit()
            messagebox.showinfo("Result","Please do RTPSR test")
        elif answer[9]=='Yes':
            with sqlite3.connect('covid_info.db') as db:
                c = db.cursor()

            self.sql_update_query = """Update patients_info set Result = ?  where Name = ?"""
        
            self.columnValues = ("Please go self quarantine",self.name.get())
            c.execute(self.sql_update_query,self.columnValues)
            db.commit()
            messagebox.showinfo("Result","Please go self quarantine")
        else:
            with sqlite3.connect('covid_info.db') as db:
                c = db.cursor()

            self.sql_update_query = """Update patients_info set Result = ?  where Name = ?"""
        
            self.columnValues = ("you have no covid",self.name.get())
            c.execute(self.sql_update_query,self.columnValues)
            db.commit()
            messagebox.showinfo("Result","you have no covid")
        self.Q10.place_forget()
        self.r101.place_forget()
        self.r102.place_forget()
        self.B1.place_forget()
        self.B2.place_forget()
        self.details()
        

chatbot()
