def update(average, count, new_value):
    new_count = count + 1
    return average + (new_value - average) / new_count