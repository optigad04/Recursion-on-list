def find_max(scores, level=0):
    indent = " " * level
    print(f"{indent}Checking: {scores}")

    if len(scores) == 1:
        print(f"{indent}Base case reached:{scores[0]}")
        return scores[0]

    first = scores[0]
    rest = scores[1:]

    max_of_rest = find_max(rest, level + 1)

    if first>max_of_rest:
        print(f"{indent}Comparing {first} vs {max_of_rest}: {first} wins")
        return first
    else:
        print(f"{indent}Comparing {first} vs {max_of_rest}: {max_of_rest} wins")
        return max_of_rest

test_scores = [42, 18, 67, 27, 44]
highest = find_max(test_scores)
print(f"The highest score is: {highest}")