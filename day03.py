def signal(price, ema):
    if price > ema:
        return "цена выше EMA"
    elif price == ema:
        return "цена на уровне EMA"
    else:
        return "цена ниже EMA"

def count_above(closes, level):
    count = 0
    for close in closes:
        if close > level:
            count = count + 1
    return count

daily_closes = [3700, 3720, 3680, 3750]
result = count_above(daily_closes, 3700)
print("Closes above level:", result)