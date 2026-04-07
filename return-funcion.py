vowels = "aeiou"
def count_vowels(word):
    count = 0
    for letter in word.lower():
        if letter in vowels:
            count += 1

            return count
        
print(count_vowels("sAlom"))
print(count_vowels("python"))
print(count_vowels("bbb"))
