pa = input("Enter the name: ")
st = input("Enter starting city: ")
de = input("Enter destination city: ")
ds = int(input("Enter distance: "))
np = int(input("Enter number of passengers: "))
ve = input("Enter vehicle: ").lower().strip()

fa = 0
di = 0

if ds <= 0:
    print("Invalid distance")

elif np <= 0:
    print("Invalid passengers")

elif ve not in ["car", "bus", "van"]:
    print("Invalid vehicle")

else:
    if ve == "car":
        fa = 15 * ds
    elif ve == "van":
        fa = 12 * ds
    else:
        fa = 8 * ds

    if np >= 4:
        di = fa * 0.05

    fi = fa - di

    print(f"Passenger: {pa}")
    print(f"Route: {st} to {de}")
    print(f"Passengers: {np}")
    print(f"Base fare: {fa}")
    print(f"Discount: {di}")
    print(f"Final fare: {fi}")