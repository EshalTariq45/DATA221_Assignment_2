#Question 1


opening_file=open(file='C:/Users/et827/Downloads/sample-file.txt',mode='r')
content_in_open_file=opening_file.read() #opening the sample-file.txt and reading from it
opening_file.close() #logically, the file has nothing to do with later processing so im closing it here to avoid crashes

#editing content within the file now:
content_with_all_lower_case_letters_in_file=content_in_open_file.lower()#this makes the file revert all uppercase letters into lower

content_after_splitting_words_into_file=content_with_all_lower_case_letters_in_file.split() #splitting words into tokens

#getting rid of punctuation
tokens_of_file_after_removing_punctuation=[]#making an empty list for the final result after the loop ahead
tokens_of_file_after_removing_less_than_2=[]#making an empty list for when I need to remove any words that have less than 2 alphabetic letters
punctuation= '?!.,:;"' #a list of punctuation that I want to remove

for words_in_content in content_after_splitting_words_into_file:
    cleaned_word=words_in_content.strip(punctuation)
    #here, I'm appending the empty list (tokens_of_file_after_removing_punctuation) so it can remove any punctuation in each stripped word


    letter_count_in_each_word=0
    for characters in cleaned_word:
        if characters.isalpha():
            letter_count_in_each_word=letter_count_in_each_word+1
            #here, im counting each alphabetical letter in each word with a loop

    if letter_count_in_each_word>=2:
        tokens_of_file_after_removing_less_than_2.append(cleaned_word)
        #here, im removing any word that has less than 2 alphabetical letters


frequency_of_final_list={} #making empty dictionary for frequencies

for words in tokens_of_file_after_removing_less_than_2:
    if words in frequency_of_final_list:
        frequency_of_final_list[words]+=1
    else:
        frequency_of_final_list[words]=1
#going through my list of the tokens one word at a time. if I have seen the word in the empty frequency list, i add a count. if not, its only 1

items=list(frequency_of_final_list.items())
items.sort(key=lambda x:x[1], reverse=True)

for words, count in items[:10]:
    print(words, "->", count)

#the code turns the word-frequency dictionary into a list of (word, count) pairs.
#it then sorts them from most frequent-least. then prints top 10 words in the format word->count


