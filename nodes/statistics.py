import statistics
import re

def parse_numbers(text):
    # Remove words and split by commas or whitespace
    # Extract numbers (including decimals and negatives)
    numbers = re.findall(r'-?\d+(?:\.\d+)?', text)
    if not numbers:
        raise ValueError("No numbers found. Provide numbers separated by spaces or commas.")
    return [float(num) for num in numbers]

def mean_solver(numbers):
    return statistics.mean(numbers)

def median_solver(numbers):
    return statistics.median(numbers)

def mode_solver(numbers):
    try:
        return statistics.mode(numbers)
    except statistics.StatisticsError:
        return "No unique mode found"

def variance_solver(numbers):
    return statistics.variance(numbers)

def std_solver(numbers):
    return statistics.stdev(numbers)

def statistics_solver(state):
    query = state["user_input"].lower()

    try:
        if "mean" in query:
            numbers_text = re.sub(r'\bmean\b', '', query, flags=re.IGNORECASE).strip()
            numbers = parse_numbers(numbers_text)
            result = mean_solver(numbers)
            return {"result": f"Mean: {result}", "steps": [f"Numbers: {numbers}", f"Sum = {sum(numbers)}", f"Count = {len(numbers)}", f"Mean = {sum(numbers)}/{len(numbers)} = {result}"]}

        elif "median" in query:
            numbers_text = re.sub(r'\bmedian\b', '', query, flags=re.IGNORECASE).strip()
            numbers = parse_numbers(numbers_text)
            result = median_solver(numbers)
            return {"result": f"Median: {result}", "steps": [f"Numbers: {sorted(numbers)}", f"Middle value(s) = {result}"]}

        elif "mode" in query:
            numbers_text = re.sub(r'\bmode\b', '', query, flags=re.IGNORECASE).strip()
            numbers = parse_numbers(numbers_text)
            result = mode_solver(numbers)
            return {"result": f"Mode: {result}", "steps": [f"Numbers: {numbers}", f"Most frequent value = {result}"]}

        elif "variance" in query:
            numbers_text = re.sub(r'\bvariance\b', '', query, flags=re.IGNORECASE).strip()
            numbers = parse_numbers(numbers_text)
            result = variance_solver(numbers)
            return {"result": f"Variance: {result}", "steps": [f"Mean = {statistics.mean(numbers)}", f"Squared deviations computed", f"Variance = {result}"]}

        elif "standard deviation" in query or "std" in query:
            numbers_text = re.sub(r'\b(standard deviation|std)\b', '', query, flags=re.IGNORECASE).strip()
            numbers = parse_numbers(numbers_text)
            result = std_solver(numbers)
            return {"result": f"Standard Deviation: {result}", "steps": [f"Variance = {statistics.variance(numbers)}", f"Std Dev = sqrt(Variance) = {result}"]}

        else:
            return {"result": "Unknown statistics operation. Use: mean, median, mode, variance, or standard deviation."}

    except Exception as e:
        return {"error": str(e)}