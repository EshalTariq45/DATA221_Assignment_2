#Question 10

def find_lines_containing(filename, keyword_from_user):
    results=[]
#creating empty list to store results

    with open(filename, "r") as file:
        for line_number, line in enumerate(file, start=1):
            #opening file and going through lines starting at 1
            if keyword_from_user.lower() in line.lower():
                results.append((line_number, line.strip()))
            #if the keyword is found in the line, save that line number and text to results
    return results
#returning results

filename=input("enter the filename: ")
keyword_from_user= input("enter the keyword to search for: ")
#getting input from the user of the filename and the keyword they want to search for

matches= find_lines_containing(filename, keyword_from_user)
#running the function and stor whatever it find into matches


print("number of matching lines: ", len(matches))
#counts how many lines are in the matches list, displaying the number

print("\nFirst 3 matching lines:")
for line in matches[:3]:
    print(line)

#printing the first three lines that match with a loop
