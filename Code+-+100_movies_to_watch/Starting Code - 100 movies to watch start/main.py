import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

response = requests.get(URL)

soup= BeautifulSoup(response.text, "html.parser")

top100_movies= soup.find_all("h3", class_="title")

top100_movies_list=[movie.getText() for movie in top100_movies]

top100_movies_list.reverse()

print(top100_movies_list)

with open("movies.txt", mode="w", encoding="UTF-8") as file:
    for movie in top100_movies_list:
        file.write(f"{movie}\n")



