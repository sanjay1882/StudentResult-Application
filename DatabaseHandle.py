import json


from pymongo import MongoClient



client=MongoClient("localhost:27017")


db=client["Examresults"]

def add_sd(data):
    sd = db["Studentdata"]

    return True if sd.insert_many(data) else False

def add_rt(data):
    st = db["StudntsMarkstatement.semester3"]

    return True if st.insert_many(data) else False

def fetch_results(regNo=None,dob=None):

    if (regNo == None )or (dob == None) :
        return False
    sd=db["Studentdata"]
    rd=db["StudntsMarkstatement.semester3"]
    studentData=sd.find_one({"student.registration_number":regNo,"student.date_of_birth":dob})
    resultsData=rd.find_one({"registration_number":regNo})
    if studentData == None or resultsData==None:
        return False
    out={}
    for i in studentData:
        if i not in out:
            out[i]=studentData[i]

    for i in resultsData:
        if i not in out['student'] and i not in out:
            out[i]=resultsData[i]
    return out


