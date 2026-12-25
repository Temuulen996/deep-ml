def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    if not salaries:
        return 0
    sorted_salaries = sorted(salaries)
    length = len(sorted_salaries)
    if length % 2 == 1:
        return sorted_salaries[length // 2]
    return (sorted_salaries[length // 2] + sorted_salaries[(length // 2) - 1]) / 2 
    
