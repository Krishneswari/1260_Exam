from flask import Flask,request,render_template 
app=Flask(__name__)
@app.route('/')
def index():
    return render_template('form.html')
@app.route('/submit' ,methods=['POST'])
def submit():
    uname=request.form['uname']
    email=request.form['email']
    rollno=request.form['rollno']
    year=request.form['year']
    return render_template("result.html", uname=uname, email=email, rollno=rollno, year=year)
if __name__=="__main__":
    app.run(host='0.0.0.0',port=5000,debug=True)