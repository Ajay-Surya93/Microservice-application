from flask import Flask,jsonify,request
import psycopg2

app = Flask(__name__)


def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="login_db",
        user="postgres",
        password="#ajaysurya"
    )
    return conn

@app.route('/login', methods=['POST'])
def register_user():
    data = request.get_json()
    username = data.get('username')
    password = data.get('pass')   

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("INSERT INTO users (username, pass) VALUES (%s, %s)", (username, password))
    conn.commit()
    message = {"message": "Login successfully"}

    cur.close()
    conn.close()

    return jsonify(message)


@app.route('/user/<username>', methods=['GET'])
def get_user(username):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM USERS WHERE username=%s",(username,))
    row=cur.fetchone()
    print(row)
    cur.close()
    conn.close()
    if row:
        message = {"message": "User found"}
    else:
        message = {"message": "User not found"}
    return jsonify(message)



app.run(debug=True)
