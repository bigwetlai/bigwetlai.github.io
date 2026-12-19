def factors(value):
    factors = []
    while value > 1:
        for i in range(2, value+1):
            if value % i == 0:
                factors.append(i)
                value = value // i
                break
            if value == 1:
                break
    return factors