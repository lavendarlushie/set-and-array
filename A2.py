setx={"green","blue"}
sety={"red","yellow","blue"}

print("\n Original Set elements : ",setx ,"\n" , sety)
print("\n Intersection of sets :")

setz=setx.intersection(sety)
print(setz)

print("Union of set : \n")
seta=setx.union(sety)
print(seta)

print("Difference of set : \n")
sets=setx.difference(sety)
print(sets)

print("Symmetric of set : \n")
setb=setx.symmetric_difference(sety)
print(setb)