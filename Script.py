
from flask import Flask, render_template, request, jsonify

from DatabaseHandle import fetch_results



app=Flask(__name__)





@app.route("/results",methods=["POST"])
def results():
    reg_no = request.form.get("regno")
    dob = request.form.get("dob")
    data=fetch_results(reg_no,dob)
    if not data:
        return render_template("results.html",data=False)
    results=data['results']

    return render_template("results.html",student=data['student'],results=results,cgpa=data['cgpa'],data=True)



@app.route("/")

def login():
    return render_template("loginpage.html")




app.run()