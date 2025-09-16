from flask import Flask,jsonify,request
import psycopg2

app=Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="personalinfo_db",
        user="postgres",
        password="#ajaysurya"
    )
    return conn

@app.route('/personalinfo', methods=['POST'])
def personal_details():
    data=request.get_json()
    fullname=data.get('fullname')
    reg_no=data.get('reg_no')
    email=data.get('email')
    address=data.get('address')
    conn=get_db_connection()
    cur=conn.cursor()
    cur.execute("Insert into personal_info(fullname,reg_no,email,address) values(%s,%s,%s,%s)",(fullname,reg_no,email,address))
    conn.commit()
    message={"message":"Details added"}
    cur.close() 
    conn.close()
    return jsonify(message)

@app.route('/details', methods=['GET'])
def get_details():
    conn = get_db_connection()
    cur=conn.cursor()
    cur.execute("Select fullname,reg_no,email,address from personal_info")
    rows=cur.fetchall()
    cur.close()
    conn.close()
    details=[{"fullname":row[0], "reg_no":row[1], "email":row[2], "address":row[3]} for row in rows]
    return jsonify(details)

@app.route('/info/<username>', methods=['GET'])
def get_user_details(username):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM personal_info WHERE fullname=%s",(username,))
    row=cur.fetchone()
    print(row)
    cur.close()
    conn.close()
    if row:
        info = {"fullname": row[0], "reg_no":row[1], "email": row[2], "address": row[3]}
        return jsonify(info)
    else:
        return jsonify({"message": "No personal info found for this user"})



app.run(debug=True,port=5001)