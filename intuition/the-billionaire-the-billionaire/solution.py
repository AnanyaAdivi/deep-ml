def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    if not salaries:
        return 0
    ordered = sorted(salaries)
    mid = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2
