student={"Name":"dara","age":20,"score":85}
student["score"]=90
student["class"]="Ml"
print("Updated student:",student)
student.pop("age")
print("After removal:",student)
print("Email:",student.get("email","Not provided"))
