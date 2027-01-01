scores={"Sak":85,"Sovann":75,"Vireak":95}
for name,score in scores.items():
    if score>=50:
        print(name,"Pass")
    else:
        print(name,"fail")