#!/usr/bin/env python
import csv
import re
import sys
from collections import Counter
from pathlib import Path
from nltk import download
from nltk.corpus import stopwords


SELF_WORDS = {"i", "me", "my", "mine", "myself",
              "i'm", "im", "i've", "ive", "i'll", "i'd"}
FILLERS = {"like"}


def build_stopwords():
    """NLTK English stopwords, minus first-person words, plus fillers."""
    download("stopwords", quiet=True)
    stop = set(stopwords.words("english"))
    stop -= SELF_WORDS
    stop |= FILLERS
    return stop


def clean_text(text):
    """remove links, placeholders, extra whitespaces"""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"\[(deleted|removed)\]", "", text)
    text = " ".join(text.split())
    return text


class RedditPost:
    """Represent one Reddit post."""

    def __init__(self, text, source, line_number=None):
        self.text = text
        self.source = source
        self.line_number = line_number
        self.cleaned = False

    def clean_text(self):
        """Clean this post's text."""
        self.text = clean_text(self.text)
        self.cleaned = True

    def word_count(self):
        """split text to count words per post"""
        return len(self.text.split())

    def character_count(self):
        """get rid of spaces to count characters per post"""
        return len(self.text.replace(" ", ""))

    def display(self):
        """print post summary"""
        print(f"[{self.source} line {self.line_number}] "
      f"{self.word_count()} words, "
      f"{self.character_count()} characters, "
      f"cleaned = {self.cleaned}")
        

class RedditDataset:
    """Store and manage RedditPost objects from one source."""

    def __init__(self, source):
        self.source = source
        self.posts = []

    def load_from_file(self, filename):
        """read one post per line that isn't empty"""
        with open(filename, encoding="utf-8", newline="\n") as f:
            for line_number, line in enumerate(f, start=1):
                if not line.strip():
                    continue
                self.posts.append(RedditPost(line, self.source, line_number))

    def clean_posts(self):
        """clean post text, get rid of empties and dupes"""
        unique = {}
        for post in self.posts:
            post.clean_text()
            lowered_text = post.text.lower()
            if post.text and lowered_text not in unique:
                unique[lowered_text] = post
        self.posts = list(unique.values())
        return None

    def post_count(self):
        """counts number of posts in source"""
        return len(self.posts)

    def average_word_count(self):
        """calculates average number of words per post in source"""
        if not self.posts:
            return 0
        total = sum(post.word_count() for post in self.posts)
        return total / self.post_count()

    def average_character_count(self):
        """calculates average number of characters per post in source"""
        if not self.posts:
            return 0
        total = sum(post.character_count() for post in self.posts)
        return total / self.post_count()

    def longest_post(self):
        """return post in source with most characters, or None"""
        if self.post_count() == 0:
            return None
        return max(self.posts, key=lambda post: post.character_count())

    def shortest_post(self):
        """return post in source with fewest characters, or None"""
        if self.post_count() == 0:
            return None
        return min(self.posts, key=lambda post: post.character_count())


class RedditAnalyzer:
    """Compare two RedditDataset objects."""

    def __init__(self, dataset_a, dataset_b):
        self.dataset_a = dataset_a
        self.dataset_b = dataset_b

    def _compare(self, a, b):
        """return both values, then diff and ratio"""
        return {
            self.dataset_a.source: a,
            self.dataset_b.source: b,
            "diff (b - a)": b - a,
            "ratio (b / a)": b / a,
        }

    def compare_post_counts(self):
        """return both post counts, diff, ratio"""
        return self._compare(self.dataset_a.post_count(),
                         self.dataset_b.post_count())

    def compare_average_word_count(self):
        """return avg word count, diff, ratio"""
        return self._compare(self.dataset_a.average_word_count(),
                         self.dataset_b.average_word_count())

    def compare_average_character_count(self):
        """return average char count, diff, ratio"""
        return self._compare(self.dataset_a.average_character_count(),
                         self.dataset_b.average_character_count())

    def print_summary(self):
        """print all 3 comparisons"""
        sections = {
            "Post counts": self.compare_post_counts(),
            "Average word count": self.compare_average_word_count(),
            "Average character count": self.compare_average_character_count(),
        }
        for title, results in sections.items():
            print(f"\n{title}")
            for label, value in results.items():
                print(f"    {label}: {value:.3f}")


class WordFrequencyAnalyzer:
    """compare most frequent non-stopwords in two datasets"""

    def __init__(self, dataset_a, dataset_b, stopwords):
        self.dataset_a = dataset_a
        self.dataset_b = dataset_b
        self.stopwords = stopwords

    def tokenize(self, text):
        """return lowercased words, apostrophes within words allowed"""
        text = text.lower()
        text = text.replace("’", "'")
        words = re.findall(r"[a-z]+(?:'[a-z]+)*", text)
        return words

    def count_words(self, dataset):
        """remove stopwords from dataset, return Counter"""
        counts = Counter()
        for post in dataset.posts:
            for word in self.tokenize(post.text):
                if word not in self.stopwords:
                    counts[word] += 1
        return counts

    def top_words(self, dataset, n):
        """return n most common non-stopwords in dataset"""
        return self.count_words(dataset).most_common(n)

    def export_csv(self, filename, n):
        """Write top n words, counts, and per-1000 rates to a CSV."""
        counts_a = self.count_words(self.dataset_a)
        counts_b = self.count_words(self.dataset_b)
        total_a = sum(counts_a.values())
        total_b = sum(counts_b.values())
        a_name = self.dataset_a.source
        b_name = self.dataset_b.source
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["rank",
                            f"{a_name}_word", "count", "per_1000",
                            f"{b_name}_word", "count", "per_1000"])
            rows = zip(counts_a.most_common(n), counts_b.most_common(n))
            for rank, (a, b) in enumerate(rows, start=1):
                writer.writerow([rank,
                                a[0], a[1], round(a[1] / total_a * 1000, 2),
                                b[0], b[1], round(b[1] / total_b * 1000, 2)])


def load_dataset(source, filename):
    """Load, clean, and report post counts for one dataset."""
    dataset = RedditDataset(source)
    dataset.load_from_file(filename)
    print(f"{source} before cleaning: {dataset.post_count()}")
    dataset.clean_posts()
    print(f"{source} after cleaning: {dataset.post_count()}")
    return dataset


if __name__ == "__main__":
    if len(sys.argv) == 4:
        file_a, file_b = sys.argv[1], sys.argv[2]
        n = int(sys.argv[3])
    else:
        file_a, file_b, n = "dp_posts.tsv", "nondp_posts.tsv", 50

    print("=== Reddit dataset comparison ===\n")
    data_a = load_dataset(Path(file_a).stem, file_a)
    data_b = load_dataset(Path(file_b).stem, file_b)
    analyzer = RedditAnalyzer(data_a, data_b)
    analyzer.print_summary()
    stop = build_stopwords()
    words = WordFrequencyAnalyzer(data_a, data_b, stop)
    csv_name = f"top_{n}_words.csv"
    words.export_csv(csv_name, n)
    print(f"\nYo, check out {csv_name}!")