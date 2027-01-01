students=[
    {"Name":"Dara","score":80},
    {"Name":"Sokha","score":45},
    {"Name":"Bopha","score":90}
]
for t in students:
    name=t["Name"]
    score=t["score"]
    if score>=50:
        print(name,score,"Pass")
    else:
        print(name,score,"flail")