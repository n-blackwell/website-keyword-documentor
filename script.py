import requests
from bs4 import BeautifulSoup
import lxml
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import removexml as rxml
import csv

# Add any words to this list to check for their inclusion
key_words = [""]

# Link for sitemap
sitemap_link = "PLACEHOLDER"

# Sets request session settings
session = requests.Session()
retry = Retry(connect=3, backoff_factor=0.5)
adapter = HTTPAdapter(max_retries=retry)
session.mount('http://', adapter)
session.mount('https://', adapter)

# Scrapes link tree to get all links from XML
scrape_links = session.get(sitemap_link)

isLinkTreeXML = True
if(isLinkTreeXML):
    soup = BeautifulSoup(scrape_links.text, features='xml')
else:
    soup = BeautifulSoup(scrape_links.text)
links = soup.find_all("loc")

# Opens file and initiates headers
file = open("WEBSITE_KEYWORD_FINDER_RESULTS.csv", "w", newline='' ,encoding="utf-8-sig")
writer = csv.writer(file)
writer.writerow(["LINK", "HAS KEYWORD?", "PROBLEM TEXT"])

i = 1
# Loops through all available links
for link in links:
    total_pages = len(links)
    # Allows you to skip to a certain page number if the script fails part way through. Uncomment and change the value on line 34 to the desired page number
    # if i < 2204:
    #     print(f"Skipping Page {i}/{total_pages}")
    #     i+=1
    #     continue

    # Scrapes all text on the current page and sets it to lower case
    scrape_page = session.get(rxml.remove_xml_tags(str(link)))
    page_soup = BeautifulSoup(scrape_page.text, "html.parser")
    page_text = page_soup.find_all(string=True)
    page_text = [x.lower() for x in page_text]
    page_contains_keyword = False

    # Loops through the elements from the page
    for items in page_text:
        # Finds nono words in elements
        if any(item.lower() in items for item in key_words):
            # Writes link name, true, and the text to the csv
            page_contains_keyword = True
            writer.writerow([rxml.remove_xml_tags(str(link)), page_contains_keyword, items])

    # Writes the page link and false if the page did not have probem phrases
    if not page_contains_keyword:
        writer.writerow([rxml.remove_xml_tags(str(link)), page_contains_keyword])
        
    # Progress tracker
    print(f"Processed Page {i}/{total_pages}")
    i+=1

print("Done!")
file.close()