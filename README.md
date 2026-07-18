# Overview
This analyzes a Spotify music dataset using Python and Pandas. The dataset contains information about 32,833 songs. It includes the song name, artist, playlist genre, popularity, danceability, release date, energy, tempo. My purpose for writing this  was to learn how to use Pandas to work with a large dataset. I wanted to become more comfortable loading a large CSV file and cleaning data.


[Link to TidyTuesday's dataset](https://github.com/rfordatascience/tidytuesday/tree/main/data/2020/2020-01-21)

# Data Analysis Results

Question 1: Which genre has the highest average popularity?

The program grouped the songs by playlist genre and calculated the average popularity for each group. Pop had the highest average popularity.

Question 2: Which genre has the highest average danceability?

The program grouped the songs by playlist genre and calculated the average danceability for each group. Rap had the highest average danceability.

Question 3: Which release year had the highest average popularity?

This question was included as my stretch challenge. The program converted the album release dates into years and calculated the average popularity for each year. I only included years that had at least 50 songs so that a year with very few songs would not unfairly have the highest result. The analysis found that 1979 had the highest average popularity.

# Development Environment

I used Visual Studio Code to write and organize the program. I used PowerShell to install Pandas and run the Python file. The program was written in Python. I used the Pandas library to load the CSV file, remove missing information. 
# Useful Websites

* [Pandas Documentation](https://pandas.pydata.org/docs/)
* [TidyTuesday Spotify Songs Dataset](https://github.com/rfordatascience/tidytuesday/tree/main/data/2020/2020-01-21)

# Future Work

* Create graphs to display the analysis results
* Allow the user to choose which genre or year to analyze
* Export the analysis results into a separate CSV file