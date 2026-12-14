def count_words(sentence):
    words = sentence.split()
    return len(words)

def longest_word(sentence):
    words = sentence.split()
    longest = max(words, key=len)
    return longest

def reverse_sentence(sentence):
    words = sentence.split()
    return ' '.join(reversed(words))

def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            return False
    return True

sentence = input("Enter a sentence: ")
number = int(input("Enter a number: "))

print("\n--- Result ---")
print("Word Count:", count_words(sentence))
print("Longest Word:", longest_word(sentence))
print("Reversed Sentence:", reverse_sentence(sentence))

if is_prime(number):
    print(f"{number} is a Prime Number")
else:
    print(f"{number} is NOT a Prime Number")
