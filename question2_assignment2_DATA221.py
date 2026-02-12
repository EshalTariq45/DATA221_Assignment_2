#Question 2

#note- question 1 has the same code format as code 2, so i just used what i wrote for code 1 up until keeping tokens that contain two alphabetic characters

opening_file=open(file='C:/Users/et827/Downloads/sample-file.txt',mode='r')
content_in_open_file=opening_file.read() #opening the sample-file.txt and reading from it
opening_file.close() #logically, the file has nothing to do with later processing so im closing it here to avoid crashes

#editing content within the file now:
content_with_all_lower_case_letters_in_file=content_in_open_file.lower()#this makes the file revert all uppercase letters into lower

content_after_splitting_words_into_file=content_with_all_lower_case_letters_in_file.split() #splitting words into tokens

#getting rid of punctuation and words less than 2 alphabetic letters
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

new_list_of_bigrams=[] #empty list for bigrams

for current_word in range(len(tokens_of_file_after_removing_less_than_2)-1):
    first_word_in_tokens=tokens_of_file_after_removing_less_than_2[current_word]
    second_word_in_tokens=tokens_of_file_after_removing_less_than_2[current_word+1]

    new_bigram=first_word_in_tokens+ " " + second_word_in_tokens
    new_list_of_bigrams.append(new_bigram)
    #current word is combined with the next word (with a space in between) with this loop
    #storing final result


#note, since we did the frequency for question 1, I have used the same format of the code- just with adjustments for this question

frequency_of_final_list_of_bigrams={} #making empty dictionary for frequencies

for words in new_list_of_bigrams:
    if words in frequency_of_final_list_of_bigrams:
        frequency_of_final_list_of_bigrams[words]+=1
    else:
        frequency_of_final_list_of_bigrams[words]=1
#going through my list of the tokens one word at a time. if I have seen the word in the empty frequency list, i add a count. if not, its only 1

items=list(frequency_of_final_list_of_bigrams.items())
items.sort(key=lambda x:x[1], reverse=True)

for words, count in items[:5]:
    print(words, "->", count)

#code sorts items, and then prints out the top five highest in the format words -> counts