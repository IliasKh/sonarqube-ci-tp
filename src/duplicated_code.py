def summarize(values):
    result = {}
    result["count"] = len(values)
    result["total"] = sum(values)
    result["average"] = result["total"] / max(1, result["count"])
    return result
 
 
def summarize_sales(sales):
    return summarize(sales)
 
 
def summarize_purchases(purchases):
    return summarize(purchases)
