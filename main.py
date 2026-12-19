def add_prices(prices, level=0):
    indent = " " * level
    print(f"{indent}-> Calling add_prices({prices})")
    if not prices:
        print(f"{indent}<- Base case reached! Returning 0")
        return 0

    first = prices[0]
    rest = prices[1:]
    sub_total = add_prices(rest, level + 1)

    total = first + sub_total
    print(f"{indent}<- Returning {first} + {sub_total} = {total}")
    return total

cart = [10, 5, 20, 3]
final_total = add_prices(cart)
print(f"\nFinal Total: ${final_total}")