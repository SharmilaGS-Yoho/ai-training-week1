# 1. Variables and Type

sales = [12000,0,8500,-200,9800]

for i in sales:
    print(type(i))


a = 100
b= 12.3
c= True
d="Dog"
e=[12,34]
f = {"NO1": 23,"NO2":34}
g=(23,56)
h=(12,23)

print(a, type(a),b, type(b), c , type(c), d, type(d), e, type(e),type(f), g, type(g), h, type(h))

# 2. Sales Report

total = 0
for i in sales:
    if i <= 0:
        print("Skipped Invalid Value")
        continue

    total += i
    print("Added", i, "total", total)

    if total > 30000:
        break


if total > 30000:
    print("Target Reached, Stopped at", total)

elif  total == 30000:
    print("Target Exactly Reached")

else:
    print("Target not reached Total", total)
