from bs4 import BeautifulSoup
import requests


response= requests.get("https://appbrewery.github.io/news.ycombinator.com/")
yc_web_page= response.text

soup=BeautifulSoup(yc_web_page,"html.parser")
articles= soup.find_all(name="a", class_="storylink")
article_texts= []
article_links= []
for article_tag in articles:
    text= article_tag.getText()
    article_texts.append(text)
    link= article_tag.get("href")
    article_links.append(link)
article_upvotes = [int(score.getText().split()[0]) for score in soup.find_all(name="span", class_="score")]
# print(article_texts)
# print(article_links)
max_upvotes= max(article_upvotes)
max_index= article_upvotes.index(max_upvotes)
print(max_index)
print(article_texts[max_index])
print(article_links[max_index])


# with open("website.html") as file:
#     contents = file.read()
#
# soup=BeautifulSoup(contents,"html.parser")
#
# #print(soup.title.string)
# #print(soup)
# #print(soup.prettify())
# #print(soup.title)
# #print(soup.a)
# #print(soup.p)
#
# all_anchor_tags = soup.find_all(name="a")
# # print(all_anchor_tags)
# #
# # for tag in all_anchor_tags:
# #     #print(tag.getText())
# #     print(tag.get("href"))
#
# heading = soup.find(name="h1", id="name")
# # print(heading)
#
# section_heading = soup.find(name="h3", class_="heading")
# # print(section_heading)
# # print(section_heading.get_text())
# # print(section_heading.name)
# # print(section_heading.get("class"))
#
# class_is_heading = soup.find_all(class_="heading")
# print(class_is_heading)
#
# h3_heading = soup.find_all(name="h3", class_="heading")
# print(h3_heading)
#
# company_url = soup.select_one(selector="p a")
# print(company_url)
#
# name= soup.select_one(selector="#name")
# print(name)
#
# headings = soup.select(".heading")
# print(headings)