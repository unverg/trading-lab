def signal(price, ema):
    if price > ema:
        return "цена выше EMA"
    elif price == ema:
        return "цена на уровне EMA"
    else:
        return "цена ниже EMA"

closes = [3620, 3690, 3700, 3750, 3790]
ema = 3700

for close in closes:
    print(close, signal(close, ema))