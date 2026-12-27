def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    n = len(values)
    mean = sum(values) / n
    return (sum([(elem - mean) ** 2 for elem in values]) / n) ** (1/2)
    pass
