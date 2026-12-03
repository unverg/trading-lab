temps = [3800, 3924, 3627, 3782, 3841, 3698, 3920]
print(temps)
print(len(temps))

count = 0

for price in temps:
    print("цена закрытия", price)
    if price > 3700:
        count = count + 1
        print("цена выше уровня")
    elif price == 3700:
        print("цена на том же уровне")
    else:
        print("цена ниже уровня")

print("выше уровня", count)