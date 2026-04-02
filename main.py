from os import write

import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

response = requests.get(URL)

website_html = response.text

soup = BeautifulSoup(website_html, "html.parser")

titles_films = soup.find_all(name="h3", class_="title")

# films_name = []
#
# for title in titles_films:
#     film = title.getText()
#     films_name.append(film)
films_titles = [movie.getText() for movie in titles_films]


movies = films_titles[::-1]

with open("movies.txt", mode="w", encoding="utf-8") as file:
    for movie in movies:
        file.write(f"{movie}\n")