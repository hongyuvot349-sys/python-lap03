scores=[80,90,85]
total=0
for score in scores:
    total+=score
average=total/len(scores)
print("Total score:",total)
print("Average score:",average)
print("Total using sum():",sum(scores))
print("Highest score:",max(scores))
print("Lowest score:",min(scores))