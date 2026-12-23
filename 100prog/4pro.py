# online food order
n = int(input("enter the no of items: "))
tq = 0
tb = 0
vp = 0
nvp = 0
dp = 0  
di = 0
ta = 0
adi =0
fi = 0
for i in range (1,n+1):
    it = input("enter the name: ")
    qu = int(input("enter the quantity: "))
    pr = int(input("price per unit: "))
    ca = input("enter the catagory: ")
    tq += qu
    if ca =="veg":
        vp += pr*qu
    elif ca == "nonveg":
        nvp += pr*qu
    elif ca == "dessert":
        dp += pr*qu
    tb = vp + nvp + dp
    if tb >= 3000:
        di = tb*0.15
    elif 1500<=tb<3000:
        di = tb*0.10
    else:
        di = 0
    adi = tb-di
    ta = adi*0.05
    fi = adi+ta
    
print(f"total qantity: {tq}")
print(f"Total bill: {tb}")
print(f"veg amount: {vp}")
print(f"nonveg amount: {nvp}")
print(f"dessert amount: {dp}")
print(f"most expansive dish name ")
print(f"disscount {di}")
print(f"dilivery tax: {ta}")
print(f"fianl amount: {fi}")









