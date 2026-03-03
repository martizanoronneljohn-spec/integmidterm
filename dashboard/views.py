from django.shortcuts import render, redirect
from .firebase import db  



def add_students(request):
    if request.method == "POST":
        name = request.POST.get("name")
        score = request.POST.get("score")
        subject = request.POST.get("subject")
        exam_date = request.POST.get("exam_date")

        
        if not name or not score or not subject or not exam_date:
            
            return render(request, "add_student.html", {"error": "All fields are required."})

        student = {
            "name": name,
            "score": int(score),
            "subject": subject,
            "exam_date": exam_date,
        }

        
        db.collection("students").add(student)

        return redirect("/dashboard/")

    return render(request, "add_student.html")



def student_data(request):
    docs = db.collection("students").stream()

    names = []
    scores = []
    records = []   

    for doc in docs:
        data = doc.to_dict()
        names.append(data.get("name"))
        scores.append(data.get("score"))

        records.append({
            "student_name": data.get("name"),
            "subject_name": data.get("subject"),
            "exam_date": data.get("exam_date"),
            "score": data.get("score"),
        })

    context = {
        "names": names,       
        "scores": scores,     
        "records": records,   
    }

    return render(request, "dashboard.html", context)