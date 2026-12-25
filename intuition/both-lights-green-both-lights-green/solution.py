def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    both = 0
    for day in log:
        if day[0] == 1 and day[1] == 1:
            both += 1
    return both / len(log)
