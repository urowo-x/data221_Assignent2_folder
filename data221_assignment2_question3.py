import string
from collections import defaultdict, Counter

with open("sample-file.txt","r") as sample_file_Q3:
    lines = sample_file_Q3.readlines()

list_fixed_sentence = []

def fixed_text(line):
    for line in lines:
        line = line.lower().strip()
        line = line.replace(" ","")
        line = line.translate(str.maketrans('', '', string.punctuation))
        words = line.split()
        list_fixed_sentence.extend(words)


fixed_text(lines)
frequance_appear_in_text = Counter(list_fixed_sentence)
top_two_sentence = frequance_appear_in_text.most_common(2)


print("sentences and counts",top_two_sentence)