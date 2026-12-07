# Reddit Data Cleaning and OOP Project

## Project Overview

In this project, you will build a small Python system for cleaning and analyzing two Reddit text datasets:

- `dp_posts.tsv`: posts from a depression-related forum
- `nondp_posts.tsv`: posts from non-depression-related forums

**Each non-empty line represents one post.** The goal is to practice data cleaning, Python classes and objects, methods, object interaction, and basic descriptive text analysis.

This is a descriptive comparison of two collections—not a diagnostic or clinical study. Forum membership is not a verified diagnosis. Do not attempt to identify, diagnose, or make claims about individual authors. Do not reproduce identifiable or sensitive post quotations in your report.

## Files

Place the following files in the same directory:

- `dp_posts.tsv`
- `nondp_posts.tsv`
- `starter_code.py`

You will submit your completed Python file(s) and a brief written report.

## Part 1 — Inspect and clean the data

Before building your classes, inspect both raw files.

1. Read the files using Python.
2. Inspect several lines from each file.
3. Identify blank lines, duplicate posts, leading/trailing whitespace, URLs, and other cleaning issues.
4. Implement a cleaning function that:
   - strips leading and trailing whitespace;
   - replaces internal runs of whitespace with a single space;
   - removes URLs;
   - removes blank posts;
   - removes duplicate posts (case-insensitive comparison is recommended).
5. Preserve the original text in the raw files. Your program should work on a cleaned copy in memory.

You may use the `re` module and standard Python file operations. Do not modify the raw data files.

## Part 2 — Create a `RedditPost` class

Complete the `RedditPost` class.

Each object represents one post and should store:

- `text`: the post text
- `source`: a label identifying the dataset (e.g., `"depression"` or `"non_depression"`)
- `cleaned`: a Boolean indicating whether the post has been cleaned

Implement these methods:

- `clean_text()`: clean the post text and update `cleaned`.
- `word_count()`: return the number of whitespace-separated words.
- `character_count()`: return the number of characters.
- `display()`: display a short summary of the post (do not print full sensitive post text in your report).

## Part 3 — Create a `RedditDataset` class

This class should contain a list of `RedditPost` objects.

Attributes:

- `source`
- `posts`

Implement:

- `load_from_file(filename)`: read each non-empty line as one post and create a `RedditPost` object.
- `clean_posts()`: clean posts, remove empty posts and duplicates.
- `post_count()`: return the number of posts.
- `average_word_count()`: return the average word count.
- `average_character_count()`: return the average character count.
- `longest_post()`: return the post with the greatest character count (or `None` if there are no posts).
- `shortest_post()`: return the post with the smallest character count (or `None` if there are no posts).

## Part 4 — Create a `RedditAnalyzer` class

This class compares two `RedditDataset` objects.

Implement:

- `compare_post_counts()`
- `compare_average_word_count()`
- `compare_average_character_count()`
- `print_summary()`

The analyzer should report descriptive statistics for both datasets.

## Part 5 - Create a 'WordFrequencyAnalyzer' class

- Add a `WordFrequencyAnalyzer` class using `collections.Counter`.
- Compare the most frequent words after removing stopwords.
- Export a summary table to a CSV file.

## Part 6 — Analysis and reflection

Run your program on both files and write a brief report (approximately 50 words) addressing:

1. What differences do you observe in the number of posts after cleaning?
2. How do average word count and character count compare?
3. What cleaning decisions did you make, and how might they affect the results?

## Submission

Submit a link to your repository on Brightspace. Include the following in your repository:

1. Your completed `.py` file(s).
2. Your report (as a .txt file).
3. A brief demonstration of program output.
