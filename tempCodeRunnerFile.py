coding={"Dara","Shokha"}
robotics={"Sokha","Bopha"}
print("union:",sorted(coding|robotics))
print("Intersection:",sorted(coding&robotics))
print("Difference:",sorted(coding-robotics))
coding.add("Vireak")
coding.discard("Dara")
print("Updated coding club:",sorted(coding))