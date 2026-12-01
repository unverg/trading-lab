temps =  [2650, 2672, 2661, 2690, 2685, 2670]
print(temps)
print(len(temps))

count = 0

for price in temps:
    print("цена закрытия", price)
    if price > 2670:
        count = count + 1
        print("цена выше уровня")
    elif price == 2670:
        print("цена на том же уровне")
    else:
        print("цена ниже уровня")

print("выше уровня", count)