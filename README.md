question 1- reads a text file, converting it to lowercase, removing punctuation and any words that
            has fewer than two letters. It counts how often each remaining word will appear, also 
            sorting words by frequency and printing top 10 most common words
            
question 2- reads a text file, converting it to lowercase, removing punctuation and any words that
            has fewer than two letters. It then creates bigrams and counts how often each occur, 
            and sorts them by frequency and prints the top 5 most common ones
            
question 3- reads a text file line by line, converting each line to lowercase, removing whitespace and
            punctuation, skips any empty lines, and then compares every pair of cleaned lines that detect 
            and print almost dup[licate lines along with the original line numbers
            
question 4- loads a student dataset from csv, and then filters it to only include students who study for three 
            or more hours, have internet access, and have 5 or fewer absences. It then saves the filtered data into a 
            new csv file, and then prints the grades of the selected students
            
question 5- reads a student csv, then assigns each student to a low, medium, or high grade band depending on their grade
            it groups the students by the bands and calculates the number of student, average absences and internet access
            percentage. It also converts the internet proportion into a percentage,p irnts the summary table and saves it to a new csv
            
question 6- reads a crime dataset labeling each area as high crime or low crime based on whether violentcrimesperpop is at least 0.5, 
            then calculates the average unemployment rate for each group and prints the averages
            
question 7- fetches a wikipedia page on data science, and parses its html. prints the pages title and then finds and prints the first 
            title of the page and then finds and prints the first paragraph of the main content that has at least 50 characters
            
question 8- fetches a wikipedia page on data science, extracts all headings from the main content. skips sections and cleans them, and saves
            the filtered headings to a text file called headings.txt
            
question 9- fetches a wikipedia page on machine learning, and finds the first table with at least three data rows, extracting headers and data
            and also ensuring all rows have the same number of columns. and it converts it into a pandas dataframe and saves it as wiki_table.csv
            
question 10- defines a function that searches a text file for lines that contains a keyword, inputted from the user, and stores the matching lines and numbers
              and text, and then it prints out the total number of matches along the first three matching lines
