
def list_operations():
    user_list = input("Enter numbers separated by spaces: ").split()
    original = [int(item) for item in user_list]
    print(f"Original List: {original}")

    total = sum(original)
    length = len(original)
    average = total/length
    maximum = max(original)
    minimum = min(original)
    no_duplicates = list(set(original))

    print(f"Sum: {total}")
    print(f"Average: {average}")
    print(f"Max: {maximum}, Min: {minimum}")
    print(f"Without duplicates: {no_duplicates}")
    print(f"Sorted (asc): {sorted(no_duplicates)}")
    even = [item for item in no_duplicates if item%2==0]
    print(f"Even numbers: {even}")
    odd = [item for item in no_duplicates if item%2!=0]
    print(f"Odd numbers: {odd}")

list_operations()

