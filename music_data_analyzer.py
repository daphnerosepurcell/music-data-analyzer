import pandas as pd


# loads csv file so py can use the music data
def load_data():
    try:
        data = pd.read_csv("music_data.csv")
        return data
    except FileNotFoundError:
        print("I could not find music_data.csv.")
        print("Make sure it is in the same folder as this file.")
        return None


# cleans the columns for the questions
def clean_data(data):
    music = data.copy()

    # Keep only the rows that have the information that is needed
    music = music.dropna(
        subset=[
            "track_name",
            "track_artist",
            "playlist_genre",
            "track_popularity",
            "danceability",
            "track_album_release_date"
        ]
    )

    # Make sure these columns are numbers
    music["track_popularity"] = pd.to_numeric(
        music["track_popularity"],
        errors="coerce"
    )

    music["danceability"] = pd.to_numeric(
        music["danceability"],
        errors="coerce"
    )

    # Change the release date into a real date
    music["release_date"] = pd.to_datetime(
        music["track_album_release_date"],
        errors="coerce"
    )

    # Make a new column with only the year
    music["release_year"] = music["release_date"].dt.year

    # Remove anything that didn't convert
    music = music.dropna(
        subset=[
            "track_popularity",
            "danceability",
            "release_year"
        ]
    )

    return music


def show_basic_info(music):
    print()
    print("MUSIC DATA ANALYZER")
    print("-------------------")
    print("Songs in the dataset:", len(music))

    print()
    print("Genres in the dataset:")

    genres = music["playlist_genre"].unique()
    genres = sorted(genres)

    for genre in genres:
        print("-", genre)


# "Which genre has the highest average popularity?""
def question_one(music):
    print()
    print("QUESTION 1")
    print("Which genre has the highest average popularity?")

    genre_groups = music.groupby("playlist_genre")
    average_popularity = genre_groups["track_popularity"].mean()
    average_popularity = average_popularity.sort_values(
        ascending=False
    )

    print()
    print("Average popularity by genre:")
    print(average_popularity.round(2))

    best_genre = average_popularity.index[0]
    best_score = average_popularity.iloc[0]

    print()
    print(
        best_genre,
        "had the highest average popularity with",
        round(best_score, 2)
    )

# "Which genre has the highest average danceability?
def question_two(music):
    print()
    print("QUESTION 2")
    print("Which genre has the highest average danceability?")

    genre_groups = music.groupby("playlist_genre")
    average_danceability = genre_groups["danceability"].mean()
    average_danceability = average_danceability.sort_values(
        ascending=False
    )

    print()
    print("Average danceability by genre:")
    print(average_danceability.round(3))

    best_genre = average_danceability.index[0]
    best_score = average_danceability.iloc[0]

    print()
    print(
        best_genre,
        "had the highest average danceability with",
        round(best_score, 3)
    )



# "Which release year had the highest average popularity?""
def question_three(music):
    print()
    print("QUESTION 3 - STRETCH CHALLENGE")
    print("Which release year had the highest average popularity?")

    year_groups = music.groupby("release_year")

    yearly_popularity = year_groups["track_popularity"].mean()
    songs_per_year = year_groups["track_name"].count()

    year_results = pd.DataFrame()

    year_results["average_popularity"] = yearly_popularity
    year_results["song_count"] = songs_per_year

    # only years with at least 50 songs
    year_results = year_results[
        year_results["song_count"] >= 50
    ]

    year_results = year_results.sort_values(
        by="average_popularity",
        ascending=False
    )

    print()
    print("Top 10 years:")
    print(year_results.head(10).round(2))

    best_year = int(year_results.index[0])
    best_score = year_results.iloc[0]["average_popularity"]
    number_of_songs = int(year_results.iloc[0]["song_count"])

    print()
    print(
        best_year,
        "had the highest average popularity with",
        round(best_score, 2),
        "from",
        number_of_songs,
        "songs."
    )


# Shows a few individual songs after the main questions
def show_top_songs(music):
    print()
    print("FIVE MOST POPULAR SONGS")

    columns_to_show = [
        "track_name",
        "track_artist",
        "playlist_genre",
        "track_popularity"
    ]

    top_songs = music[columns_to_show]

    top_songs = top_songs.sort_values(
        by="track_popularity",
        ascending=False
    )

    top_songs = top_songs.head(5)

    print()
    print(top_songs.to_string(index=False))


def show_conclusion():
    print()
    print("CONCLUSION")
    print(
        "I used Pandas to clean, group, sort, filter, "
        "and average the music data."
    )
    print(
        "The results helped compare popularity and "
        "danceability between music genres."
    )


def main():
    music_data = load_data()

    if music_data is None:
        return

    cleaned_music = clean_data(music_data)

    show_basic_info(cleaned_music)
    question_one(cleaned_music)
    question_two(cleaned_music)
    question_three(cleaned_music)
    show_top_songs(cleaned_music)
    show_conclusion()


main()