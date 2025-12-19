from DBConfig import getconnection
from flask import Flask, jsonify, render_template, request

app = Flask(__name__) #server is start wsgi now ready to register the methods

# @app.route("/getuser", method=['GET','POST']) # is also called as decorator method attribute take the list datatype
# we use this when we want to handle multiple request

# for a single request
@app.get('/getusers')
def userdetails():
    return jsonify({'message':'HEllo welcome'})

@app.get('/getuserdetails')
def getuser_detail():
    conn = getconnection()
    cn = conn.cursor(dictionary=True)
    cn.execute('select * from employees')
    result = cn.fetchall()
    cn.close()
    conn.close()
    return jsonify(result)

@app.get('/addtable')
def createTable():
    conn = getconnection()
    cn = conn.cursor(dictionary = True)    # using conn object we can access the cursor method of getconnection()
    cn.execute('create table try ( tid int ) ') # using cn object we can access the excute method of cursor
    cn.close()
    conn.close()
    return jsonify({'Message': 'Table Created Successfully'})

@app.route("/register", methods = ['GET','POST'])
def registerForm():
    return render_template('register.html')

@app.route("/login", methods = ['GET','POST'])
def logininsert():
    name = request.args.get('name')
    email = request.args.get('email')
    password = request.args.get('password')
    
    conn = getconnection()
    cn = conn.cursor(dictionary = True)
    cn.execute('insert into employees (e_name, e_email, e_password) values (%s, %s, %s)', (name, email, password))
    conn.commit()
    cn.close()
    conn.close()
    return jsonify({'message': 'User registered successfully'})

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=5500)

