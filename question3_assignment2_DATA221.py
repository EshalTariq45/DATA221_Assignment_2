#Question 3

opening_file=open(file='C:/Users/et827/Downloads/sample-file.txt', mode='r')
lines_in_opened_file= opening_file.readlines()
opening_file.close()

original_lines=[] #empty list for original lines
cleaned_file=[] #empty list for file after doing editing
punctuation= '?!.,:;-_"' #adding punctuation list

#making each line lower case and splitting it so i can remove whitespace and essentially 'merge' together
for each_line in lines_in_opened_file:
    original_text_after_strip= each_line.strip()

    each_line= each_line.lower()
    each_line= "".join(each_line.split())

    #replacing all punctuation now
    for char in punctuation:
        each_line = each_line.replace(char, "")

    if each_line=="": #if theres any empty lines, skip it and move onto the next line
        continue

#appending empty lists with each line
    original_lines.append(original_text_after_strip)
    cleaned_file.append(each_line)


# count=1
#
# for line in cleaned_file:
#     print(f'{count}-> {line}')
#     count=count+1

for first_line_index in range(len(cleaned_file)):
    for second_line_index in range(first_line_index+1, len(cleaned_file)):
        if cleaned_file[first_line_index]==cleaned_file[second_line_index]:
            print("Near-duplicate set detected in the file:")
            print(f"Line {first_line_index + 1}: {original_lines[first_line_index]}")
            print(f"Line {second_line_index+ 1}: {original_lines[second_line_index]}")
            print()
#comparing each cleaned line with the lines after it so it can find the duplicates



