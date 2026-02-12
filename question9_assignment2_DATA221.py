#question 9
import requests
from bs4 import BeautifulSoup
import pandas as pd

url_link_to_website= "https://en.wikipedia.org/wiki/Machine_learning"

headers= {"User-Agent": "Mozilla/5.0"}
request_to_fetch_content= requests.get(url_link_to_website, headers=headers)
#fetching content from wikipedia page

parsing_html_content= BeautifulSoup(request_to_fetch_content.text, "html.parser")
#parsing content from whatever i fetched

content_div= parsing_html_content.find("div", class_="mw-parser-output")
#getting the main content div

all_tables_within_content= content_div.find_all("table")
#finding all the tables within content

def has_at_least_3_data_rows(table,number_of_rows=3):
    data_rows= [row for row in table.find_all("tr") if row.find_all("td")]
    return len(data_rows) >=number_of_rows
#using a function, im checking if the table has at least 3 data rows (th- header rows td- data rows)

target_table= None
for table in all_tables_within_content:
    if has_at_least_3_data_rows(table, 3):
        target_table=table
        break
#using a loop, im going through each table to find the first one with the number of 3 rows

extract_table_headers= []
header_row=target_table.find("tr")
for th in header_row.find_all("th"):
    extract_table_headers.append(th.get_text(strip=True))
#extracting the column names from the table header row

extract_data_rows=[]
for row in target_table.find_all("tr"):
    cols=row.find_all("td")
    if not cols:
        continue
    row_data= [col.get_text(strip=True) for col in cols]
    extract_data_rows.append(row_data)
#extracting the actual data rows from the table, not the headers

max_columns=max(len(row) for row in extract_data_rows)
#finding the largest number of columns in any row of the table

for row in extract_data_rows:
    while len(row)< max_columns:
        row.append("")
#making all the rows the same length by adding empty strings to any of the shorter rows

if extract_table_headers:
    while len(extract_table_headers) < max_columns:
        extract_table_headers.append("")
else:
    extract_table_headers= [f"col{i+1}" for i in range(max_columns)]
#making sure that my table always has the right number of headers and im making sure it matches the number of columns in my data

dataframe=pd.DataFrame(extract_data_rows, columns=extract_table_headers)

dataframe.to_csv("wiki_table.csv", index=False)
#converting my list of lists into a pandas dataframe, and assigning column names to the dataframe. and then i save the data frame
    #into a csv file called wiki_table.csv
