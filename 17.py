def count_words(sentence):
    return len(sentence.split())

sentence = input("Enter a sentence: ")

print("Words =", count_words(sentence))