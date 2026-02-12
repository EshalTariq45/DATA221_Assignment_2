#Question 7

import requests
from bs4 import BeautifulSoup

url_of_wikipedia_page="https://en.wikipedia.org/wiki/Data_science"

headers = {
    "User-Agent": "Mozilla/5.0"
}
#had to add a header because wikipedia wouldn't let me scrap it originally

request_to_fetch_content= requests.get(url_of_wikipedia_page, headers=headers)
#fetching content in wikipedia page using requests

parsing_html_content= BeautifulSoup(request_to_fetch_content.text, "html.parser")
#parsing content in whatever content i grabbed from the page

titles_of_the_page= parsing_html_content.find_all("title")
#storing all titles in the content i gathered


print(titles_of_the_page[0].text) #printing the first title using 0 index
print("") #printing empty space so theres a space between the title and the next paragraph

main_content_div=parsing_html_content.find("div", id="mw-content-text")
#finding main content_div like assignment said so

paragraphs= main_content_div.find_all("p")
#storing all paragraphs

for paragraph in paragraphs:
    text= paragraph.get_text().strip()
    if len(text)>=50:
        print("first valid paragraph:\n")
        print(text)
        break

#using a for loop to find a paragraph when it has at least 50 or more characters
#   after stripping whitespace, then using break to get out of the loop once condition is satisfied
