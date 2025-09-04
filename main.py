from dotenv import load_dotenv
import argparse
import os
import requests
from rich.console import Console

load_dotenv()

key = os.getenv("TMDB_API")


def fetch_movies(type):
    console = Console()
    try:
        url = f"https://api.themoviedb.org/3/movie/{type}?api_key={key}&language=en-US&page=1"
        res = requests.get(url)
        json_res = res.json()
        print(f"{type} movies:")
        for movie in json_res["results"]:
            obj = {
                "adult": movie["adult"],
                "original_language": movie["original_language"],
                "title": movie["title"],
                "overview": movie["overview"],
                "release_date": movie["release_date"]
            }
            console.print_json(data=obj)
    except requests.exceptions.RequestException as e:
        console.print_exception(e)


def main():
    parser = argparse.ArgumentParser(description="TMDB cli tool")
    parser.add_argument("--type", type=str,
                        help="Enter the movies type you want to fetch.")
    args = parser.parse_args()
    choices = ["now_playing", "upcoming", "popular", "top_rated"]
    if args.type in choices:
        fetch_movies(args.type)
    else:
        print("Cannot fetch the movies of the given type.")


if __name__ == "__main__":
    main()
