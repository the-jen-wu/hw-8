# Reddit Data Cleaning and OOP Project

Cleans two Reddit post collections and compares post counts, average lengths, and most frequent words. Original assignment: `ASSIGNMENT.md`.

## Run

Needs Python 3 and `nltk`.

```
./reddit_project.py
./reddit_project.py file_a.tsv file_b.tsv 20
```

The default uses `dp_posts.tsv`, `nondp_posts.tsv`, and the top 50 words. Output: a printed summary, plus `top_N_words.csv` with counts and rates per 1,000 non-stopword tokens.

## Decisions

- **Cleaning:** markdown links keep their text; URLs, `[deleted]`, and `[removed]` are removed; whitespace is collapsed; empty and duplicate posts (case-insensitive) are dropped.
- **Counts:** words split on whitespace; characters exclude spaces.
- **Tokens:** lowercase letters, apostrophes allowed inside words.
- **Stopwords:** NLTK's list, keeping first-person words (`i`, `me`, `my`...) and adding `like`, which is ambiguous and had the same rate in both sets.
