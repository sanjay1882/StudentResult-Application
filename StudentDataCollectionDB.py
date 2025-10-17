
from flask import Flask,render_template,session,request
from pymongo import MongoClient
client=MongoClient("localhost:27017")
db=client["Examresults"]
collections=db["Studentdata"]

app=Flask(__name__)
@app.route("/admin/student/create")
def admin():

    return render_template("StudentDataForm.html")

@app.route("/admin/student/db",methods=["POST"])
def datadb():
    data={"student":{"name":request.form.get("name"),
          "registration_number":request.form.get("registration_number"),
          "date_of_birth":request.form.get("date_of_birth"),
          "gender": request.form.get("gender"),
          "college": request.form.get("college"),
          "department": request.form.get("department"),
          "semester": request.form.get("semester"),
          "contact":{
              "email":request.form.get("email"),
              "phone": request.form.get("phone"),
              "address":{
                "street": request.form.get("street"),
                "city":request.form.get("city"),
                "state":request.form.get("state"),
                "postal_code": request.form.get("postal_code")
              }
          }
    }
          }
    if collections.insert_one(data):
        return "Saved Successfully"
    else:
        return "Not Saved in the database"

app.run()