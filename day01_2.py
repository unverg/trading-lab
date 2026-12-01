open_price = 2650
print(open_price)
close_price = 2600
print(close_price)
print(close_price - open_price)
symbol = "XAU/USD"
change = close_price - open_price
print(symbol, "изменение цены", change)
if change > 0:
    print("цена выросла")
elif change == 0:
    print("цена не изменилась")
else:
    print("цена снизилась")
