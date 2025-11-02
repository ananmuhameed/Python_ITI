def count_freq(txt):
    counts = {}
    for char in txt:
        if char in counts:
            counts[char] = counts.get(char)+1
        else:
            counts[char] = 1
    return counts

def main():
    import re
    user_input = input("Enter text: ")
    print(f"Total characters (with spaces): {len(user_input)}")
    no_spaces = re.sub(" ","",user_input)
    print(f"Total characters (without spaces): {len(no_spaces)}")
    words = user_input.split()
    print(f"Total words: {len(words)}")
    counts = count_freq(user_input)
    print(f"Character frequency:: {counts}")

    maximum = max(counts.values())
    most_common = [k for k,v in counts.items() if v==maximum]
    print(f"Most common character: {most_common} (appears {maximum} times)")

    print(f"Is palindrome: {user_input == user_input[::-1]}")
    print(f"Reversed: {user_input[::-1]}")
    

main()