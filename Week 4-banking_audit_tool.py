
def clean_transactions(amounts, min_threshold=10.0):
    valid = filter(lambda x: x > 0 and x >= min_threshold, amounts)
    return list(valid)



def apply_service_fee(amounts, fee_rate=0.02):
    processed = map(lambda x: round(x * (1 - fee_rate), 2), amounts)
    return list(processed)



def calculate_nested_total(data):

    if isinstance(data, (int, float)):
        return data

    if data == []:
        return 0.0

    return calculate_nested_total(data[0]) + calculate_nested_total(data[1:])


transactions = [100, 5, 50, -20, 0, 25, 8]


valid = clean_transactions(transactions)
processed = apply_service_fee(valid)

print("Original transactions:", transactions)
print("Valid transactions:", valid)
print("After 2% service fee:", processed)


nested = [100, [50, 25], [[10, 5], 40]]

print("Nested transactions:", nested)
print("Total transaction value:", calculate_nested_total(nested))


print("Empty list total:", calculate_nested_total([]))
print("Single transaction total:", calculate_nested_total(150))
