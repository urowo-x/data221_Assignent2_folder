import string
from collections import Counter

with open("sample-file.txt","r") as sample_file :
    sample_file_content = sample_file.read().lower().split()

sample_file_content_final_form =[]

def check_words_and_return_token_counts(sample_file_content):
    for word in sample_file_content:
        if len(word) >= 2:
            if any(char in string.punctuation for char in word):
                word = word.translate(str.maketrans("","",string.punctuation))
            sample_file_content_final_form.append(word)
        else:
            continue
    return sample_file_content_final_form

def find_top_ten_words(sample_file_content_final_form):
    words_count = Counter(sample_file_content_final_form)
    for word, count in words_count.most_common(10):
        print(f"{word} -> {count}")

check_words_and_return_token_counts(sample_file_content)
find_top_ten_words(sample_file_content_final_form)