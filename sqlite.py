import sqlite3

##connect to sqllite
connection=sqlite3.connect("student.db")

##create a cursor object to insert record, create table
cursor=connection.cursor()

##create the table
table_info="""
create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25), SECTION VARCHAR(25), MARKS INT)

"""
cursor.execute(table_info)
cursor.execute('''Insert Into STUDENT values('Ayush','Data Science','A',90)''')
cursor.execute('''Insert Into STUDENT values('John','Data Science','A',100)''')
cursor.execute('''Insert Into STUDENT values('Mukesh','Data Science','A',86)''')
cursor.execute('''Insert Into STUDENT values('Jacob','DEVOPS','A',50)''')
cursor.execute('''Insert Into STUDENT values('Krish','DEVOPS','A',35)''')

print("The inserted records are")
data=cursor.execute('''Select * from STUDENT''')
for row in data:
    print(row)
connection.commit()
connection.close()
