def first_non_repeating(s):
    count = {}

    for ch in s:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1

    for ch in s:
        if count[ch] == 1:
            return ch

    return -1


text = input("Enter a string: ")

result = first_non_repeating(text)

if result == -1:
    print("No non-repeating character found")
else:
    print("First non-repeating character is:", result)
