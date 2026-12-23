# smart gocery billing system 
n = input("enter the name:") 
num = int(input("enter the products numbers: "))
tq = 0
st = 0
ds = 0
gs = 0
fa = 0
for i in range(1,num+1):
    pn = input("enter the product name: ")
    qu = int(input("enter the quantity: "))
    pr = int(input("enter the product prize: "))
    tq += qu
    st += qu * pr
    ds =  (st*0.10) if st>=2000 else st
    gs = (st*8)/100
    fa =  st + gs - ds
print(f"Customer: {n}") 
print(f"total quantity: {tq}")
print(f"subtotal: {st}")
print(f"discount: {ds}")
print(f"GST: {gs}")
print(f"final amount: {fa}")

