import string
from collections import Counter

with open("sample-file.txt","r") as sample_file_2:
    sample_file_content_2 = sample_file_2.read().lower().split()

sample_file_content_lower_split_form = []



def check_words_and_return_token_counts(sample_file_content_2):
    for word in sample_file_content_2:
        if len(word) >= 2:
            if any(char in string.punctuation for char in word):
                word = word.translate(str.maketrans("","",string.punctuation))
            sample_file_content_lower_split_form.append(word)
        else:
            continue
    return sample_file_content_lower_split_form

bigrams_paired = []

def pair_bigrams(sample_file_content_lower_split_form):
    i = 1
    for i in range(1,len(sample_file_content_lower_split_form)):
        bigrams_paired.append((sample_file_content_lower_split_form[i-1]+ " " +sample_file_content_lower_split_form[i]))

def find_top_ten_digrams(bigrams_paired):
    words_count = Counter(bigrams_paired)
    for word, count in words_count.most_common(10):
        print(f"{word} -> {count}")

check_words_and_return_token_counts(sample_file_content_2)
pair_bigrams(sample_file_content_lower_split_form)
find_top_ten_digrams(bigrams_paired)