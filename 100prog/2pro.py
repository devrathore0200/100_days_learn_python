# univesity student progrmane anylzer
n = int(input("enter the no. of students: "))
sp = 0
sf = 0
for i in range(1,n+1):
    na = input("enter the name: ") 
    to = 0
    re = True
    for j in range(1,6):
        ma = int(input(f"enter the marks sub {j}: "))
        if ma < 40:
            re = False
        to += ma
    av = to /5
    res = True if av >= 50 else False 
    rusult = "pass" if re and res else "fail"
    if rusult == "pass":
        sp += 1
    else:
        sf += 1
    print(f"name: {na}")
    print(f"total: {to}")
    print(f"average: {av}")
    print(f"result: {rusult}")
print(f"pass student: {sp}")
print(f"fail student: {sf}")


