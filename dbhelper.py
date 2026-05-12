import mysql.connector

class DBhelper:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(host="localhost",username = 'root',password="",database="hit-db-demo")
            self.mycursor = self.conn.cursor()
        except:
            print("connected to database")
        else:
            print("could not ocnnect to database")