from flask import Flask,request,jsonify,render_template
import mysql.connector
from datetime import datetime


app=Flask(__name__)
#MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="testproject"
)
cursor=conn.cursor(dictionary=True)

@app.route("/test",methods=["GET"])
def home():
    query="INSERT INTO bakerymanagement(name,description,price,create_at) VALUES(%s,%s,%s,%s)"
    cursor.execute(query,("TestName","TestDes",10,datetime.now()))
    conn.commit()
    return jsonify({"message":"product added"}),201


@app.route ("/get_data",methods=["POST"])
def get_products():
    cursor.execute("Select * FROM bakerymanagement")
    rows=cursor.fetchall()
    return jsonify(rows)
    

if __name__=="__main__":
    app.run(debug=True,port=8080,host="0.0.0.0")