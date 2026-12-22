
from flask import Flask
import sqlite3
from html import escape
app=Flask(__name__)
DATABASE="school.db"
def setupDatabase():
 connection=sqlite3.connect(DATABASE)
 cursor=connection.cursor()
 cursor.execute("CREATE TABLE STUDENTS (STUDENTID INTEGER PRIMARY KEY,FIRSTNAME TEXT,LASTNAME TEXT,CLASSNAME TEXT,BIRTHDATE TEXT,GUARDIANPHONENO TEXT)")
 cursor.execute("CREATE TABLE TEACHERS (TEACHERID INTEGER PRIMARY KEY,TEACHERNAME TEXT,SUBJECT TEXT,EMAIL TEXT,CLASSNAME TEXT)")
 students=[(123,"Ahmed","Siyabi","Grade 10A","15-MAR-09","99123456"),(321,"Sara","Riyami","Grade 10B","20-JUL-09","92123456"),(456,"Omar","Kalbani","Grade 11A","10-JAN-08","98123456"),(654,"Fatima","Rawahi","Grade 11B","25-NOV-08","95123456"),(789,"Khalid","Senaidi","Grade 12A","05-MAY-07","96123456"),(987,"Noor","Balushi","Grade 12B","06-NOV-06","96754832")]
 cursor.executemany("INSERT INTO STUDENTS VALUES (?,?,?,?,?,?)",students)
 teachers=[(211,"Mohammed Yusuf","Mathematics","mohammed@uis.com","Grade 10A"),(212,"Aisha Hassan","English","aisha@uis.com","Grade 10B"),(213,"Mehdi Yahya","Science","mehdi@uis.com","Grade 11A"),(214,"Ahmed Salman","ICT","ahmed@uis.com","Grade 11B"),(215,"Jameel Mohsen","Physics","jameel@uis.com","Grade 12A"),(216,"Hassen Ahmed","Arabic","hassen@uis.com","Grade 12B")]
 cursor.executemany("INSERT INTO TEACHERS VALUES (?,?,?,?,?)",teachers)
 cursor.execute("CREATE VIEW STUDENTPUBLICVIEW AS SELECT S.STUDENTID,S.FIRSTNAME || ' ' || S.LASTNAME AS STUDENTNAME,S.CLASSNAME,T.TEACHERNAME,T.SUBJECT FROM STUDENTS S JOIN TEACHERS T ON S.CLASSNAME=T.CLASSNAME")
 connection.commit()
 connection.close()
def getTable(connection,query):
 cursor=connection.cursor()
 cursor.execute(query)
 columns=[description[0] for description in cursor.description]
 rows=cursor.fetchall()
 result="<table border='1' cellpadding='8' cellspacing='0'><tr>"
 for column in columns:
  result+="<th>"+escape(column)+"</th>"
 result+="</tr>"
 for row in rows:
  result+="<tr>"
  for value in row:
   result+="<td>"+escape(str(value))+"</td>"
  result+="</tr>"
 result+="</table>"
 return result
@app.route("/")
def home():
 connection=sqlite3.connect(DATABASE)
 studentTable=getTable(connection,"SELECT * FROM STUDENTS")
 teacherTable=getTable(connection,"SELECT * FROM TEACHERS")
 publicView=getTable(connection,"SELECT * FROM STUDENTPUBLICVIEW")
 connection.close()
 return f"<html><head><title>School Database</title><style>body{{font-family:Arial;margin:35px;background:#f4f6f8}}table{{border-collapse:collapse;background:white;margin-bottom:30px}}th{{background:#dce6f1}}td,th{{padding:10px}}h1,h2{{color:#24364b}}</style></head><body><h1>School Database Management System</h1><h2>1. Students Table</h2>{studentTable}<h2>2. Teachers Table</h2>{teacherTable}<h2>3. Student Public View</h2>{publicView}<p>The public view displays student IDs, names, classes, teacher names and subjects while excluding sensitive information.</p></body></html>"
if __name__=="__main__":
 setupDatabase()
app.run(debug=True,use_reloader=False)
