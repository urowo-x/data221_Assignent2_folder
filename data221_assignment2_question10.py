def find_lines_containing(filename, keyword):
    question10_result = []
    keyword = keyword.lower()
    with open(filename,'r',encoding="utf-8") as file:
        for line_number, line in enumerate(file,start=1):
            if keyword in line.lower():
                question10_result.append((line_number,line.strip()))
    return question10_result

keyword_find = find_lines_containing("sample-file.txt", "Lorem")
print("Number of matching lines:", len(keyword_find))
print("First 3 matching lines:")
for line_number, line_text in keyword_find[:3]:
    print(f"{line_number}: {line_text}")