#Question 8
import requests
from bs4 import BeautifulSoup

url_of_page= "https://en.wikipedia.org/wiki/Data_science"
headers= {"User-Agent": "Mozilla/5.0"}

request_to_fetch_content= requests.get(url_of_page, headers=headers)
#fetching content in wikipedia page using requests

parsing_html_content= BeautifulSoup(request_to_fetch_content.text, "html.parser")
#parsing content in whatever content i grabbed from the page

content_div= parsing_html_content.find("div", id="mw-content-text")
#getting the main content div

h2_tags= content_div.find_all("h2")
#finding all h2 headings

skipping_words= ["References", "External links", "See also", "Notes"]
headings= []
#filtering headings to not include any of the words in the 'skipping_words' list
#empty headings list

for tag in h2_tags:
    text= tag.get_text().replace("[edit", "").strip()
#removing any [edit] from the headings and replacing it with "" (basically nothing in a sense)
    if not any(word in text for word in skipping_words):
        headings.append(text)
        #skipping the unwanted headings

with open("headings.txt", "w", encoding="utf=8") as f:
    for heading in headings:
        f.write(heading+"\n")
        #saving to file

print("headings extracted and saved to headings.txt")
