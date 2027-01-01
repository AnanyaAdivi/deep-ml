def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    if not speeds:
        return 0
    return len(speeds)/ sum(1/v for v in speeds)    
    pass
