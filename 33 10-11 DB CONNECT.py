import sqlite3
connect=sqlite3.connect('my_database.db')
cursor=connect.cursor()

##cursor.execute('''CREATE TABLE EMP(id INT PRIMARY KEY ,
##user_name VARCHAR(100) NOT NULL,
##AGE INTEGER)''')
##
##
##cursor.execute(''' INSERT INTO EMP VALUES (102,"BILL GATES", 28),
##                                         (104,"BHAVESH DADA", 27 )''')
##connect.commit()
##connect.close()



data=cursor.execute('''SELECT * FROM EMP''')

for v in data:
    print(v)

connect.commit()
connect.close()
