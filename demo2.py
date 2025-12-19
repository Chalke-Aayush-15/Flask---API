from DBConfig import getconnection
from flask import Flask, jsonify, render_template, request

app = Flask(__name__) #server is start wsgi now ready to register the methods

# @app.route("/getuser", method=['GET','POST']) # is also called as decorator method attribute take the list datatype
# we use this when we want to handle multiple request

# for a single request


@app.route("/register", methods = ['GET'])
def registerForm():
    return render_template('register.html')

@app.route("/savedata", methods = ['POST'])
def saveData():
    fname = request.form.get('first_name')
    lname = request.form.get('last_name')
    uemail = request.form.get('email')
    phone = request.form.get('phone_no')
    udob = request.form.get('dob')
    upassword = request.form.get('user_password')
    
    conn = getconnection()
    saveCn = conn.cursor()
    saveCn.execute('insert into user_details(first_name, last_name, email, phone_no, dob, user_password) values(%s, %s, %s, %s, %s, %s)',(fname,lname,uemail,phone,udob,upassword))
    conn.commit()
    saveCn.close()
    conn.close()
    return jsonify({"message" : "Data Inserted Successfully"})

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=5600)