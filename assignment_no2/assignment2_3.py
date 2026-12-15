No1 = 10
No2 =  10
print(id(No1))
print(id(No2))
if id(No1) == id(No2):
    print("Same value")
else:
    print("Deffernt value")