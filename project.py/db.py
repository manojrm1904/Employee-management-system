import sqlite3
class Database:
    def __init__(self,db):
        self.con=sqlite3.connect(db)
        self.cur=self.con.cursor()
        sql="""
         CREATE TABLE IF NOT EXISTS employees(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age TEXT,
            DOJ TEXT,
            email TEXT,
            gender TEXT,
            contact TEXT,
            address TEXT
        )
        """
        self.cur.execute(sql)
        self.con.commit()

#---------------Insert Function-----------------
    def insert(self,name,age,doj,email,gender,contact,address):
       sql="INSERT INTO employees(name,age,doj,email,gender,contact,address) VALUES(?,?,?,?,?,?,?)"
       self.cur.execute(sql, (name, age, doj, email, gender, contact, address))
       self.con.commit()

#---------------Fetch All Data--------------------
    def fetch(self):
        self.cur.execute("SELECT * from employees")
        data=self.cur.fetchall()
        return data
#----------------Delete A Record------------------
    def delete(self,id):
        self.cur.execute("DELETE from employees where id=?",(id,))
        self.con.commit()
#-----------------Update A Record-----------------
    def update(self,name,age,doj,email,gender,contact,address,id):
       sql="""UPDATE employees SET
          name=?,
          age=?,
          doj=?,
          email=?,
          gender=?,
          contact=?,
          address=?
          WHERE id=?
          """
       self.cur.execute(sql,(name,age,doj,email,gender,contact,address,id))
       self.con.commit()
       
       
o=Database("Employee.db")
o.delete("1")
o.insert("Ram","20","12-12-2025","ram@gmail.com","male","123455678","salem")

       


