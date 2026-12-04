def signal(price, ema):
    if price > ema:
        return "цена выше EMA"
    elif price == ema:
        return "цена на уровне EMA"
    else:
        return "цена ниже EMA"

closes = [3700, 3720, 3680, 3750]
count = 0

for close in closes:
    if close > 3700:
        count = count + 1

print(count)