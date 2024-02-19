def study_schedule(permanence_period, target_time):
    try:
        return sum(
            key <= target_time <= value for key, value in permanence_period
        )
    except TypeError:
        return None
