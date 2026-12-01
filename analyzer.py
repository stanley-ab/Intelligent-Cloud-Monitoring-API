import statistics

def check_for_anomaly(current_metric: float, historical_metrics: list[float]) -> bool:
    # We need at least 10 data points to calculate a meaningful baseline
    if len(historical_metrics) < 10:
        return False

    mean = statistics.mean(historical_metrics)
    stdev = statistics.stdev(historical_metrics)

    # Prevent division by zero if all historical metrics are exactly the same
    if stdev == 0:
        return False

    # Calculate the Z-score
    z_score = (current_metric - mean) / stdev

    # If the metric is more than 2 standard deviations away, flag it as an anomaly
    if z_score > 2 or z_score < -2:
        return True
        
    return False