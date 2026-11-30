prices = [500,1200,800,2500,300]


def apply_discount(price,discount=10):
    final = price -(price  * discount / 100)
    return final


for i in prices:
    print("Discount price for", i, apply_discount(i))


def total(*values):
    return sum(values)

print("Toatl", total(90,456,499))

def describe(**values):
    for key,value in values.items():
        print(key,":",value)


describe(name="John", age=25, city="Pondicherry")



above_1000=[i for i in prices if i > 1000]

with_gst = list(map(lambda price:(price *1.18,2),prices))

below_1000 = list(filter(lambda i:i<1000,prices))

print("Above 1000", above_1000)
print("With GST",with_gst)
print("Below_100",below_1000)







sales = [12000, 0, 8500, 15000, -200, 9800]

total = 0
i = 0

while i < len(sales):

    sale = sales[i]

    i += 1

    if sale <= 0:
        print("Skipped invalid value", sale)
        continue

    total += sale

    print("Added", sale, "total", total)

    if total > 30000:
        break

if total > 30000:
    print("Target reached. Stopped at", total)

elif total == 30000:
    print("Target exactly reached")

else:
    print("Target not reached. Total:", total)


