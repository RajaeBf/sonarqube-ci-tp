def summarize_sales(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values, default=0)
    result["maximum"] = max(values, default=0)
    result["range"] = result["maximum"] - result["minimum"]
    result["positive"] = sum(value > 0 for value in values)
    result["negative"] = sum(value < 0 for value in values)
    result["zero"] = sum(value == 0 for value in values)
    result["absolute_total"] = sum(abs(value) for value in values)
    result["squares_total"] = sum(value ** 2 for value in values)
    return result


def summarize_purchases(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(values, default=0)
    result["maximum"] = max(values, default=0)
    result["range"] = result["maximum"] - result["minimum"]
    result["positive"] = sum(value > 0 for value in values)
    result["negative"] = sum(value < 0 for value in values)
    result["zero"] = sum(value == 0 for value in values)
    result["absolute_total"] = sum(abs(value) for value in values)
    result["squares_total"] = sum(value ** 2 for value in values)
    return result
