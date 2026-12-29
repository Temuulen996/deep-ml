def best_guess(readings, wobbles):
    """Return the inverse-variance weighted estimate of temperature."""
    if not readings or len(readings) != len(wobbles):
        raise ValueError("readings and wobbles must be non-empty and the same length")

    weighted_sum = 0.0
    total_weight = 0.0

    for reading, wobble in zip(readings, wobbles):
        if wobble < 0:
            raise ValueError("wobbles must be non-negative")

        # If a thermometer has essentially zero wobble, trust it directly.
        if wobble == 0:
            return float(reading)

        weight = 1.0 / (wobble ** 2)
        weighted_sum += weight * reading
        total_weight += weight

    return weighted_sum / total_weight