def normalize_value(value, maximum):
    if maximum == 0:
        raise ValueError("Maximum cannot be zero")

    return value / maximum
