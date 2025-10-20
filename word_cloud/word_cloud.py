"""
AutoPy - Word Cloud Generator
Author: Mohamed Solaiman
Description: Generates a visual word cloud from a text file.
Uses the wordcloud and matplotlib libraries for visualization.
Built while learning data visualization with Python.
"""


from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt
import sys


DEFAULT_STOPWORDS = set(STOPWORDS)


def generate_word_cloud(text_path, chart_title=None):
    """
    Read a text file and produce a word cloud visualization.

    Args:
        text_path: Path to the source text file.
        chart_title: Optional title for the chart.
    """
    with open(text_path, 'r') as f:
        raw_text = f.read().lower()

    cloud = WordCloud(
        background_color='white',
        stopwords=DEFAULT_STOPWORDS,
        max_words=200,
        max_font_size=40,
        scale=3,
        random_state=1
    ).generate(raw_text)

    fig = plt.figure(1, figsize=(12, 12))
    plt.axis('off')

    if chart_title:
        fig.suptitle(chart_title, fontsize=20)
        fig.subplots_adjust(top=2.3)

    plt.imshow(cloud)
    plt.show()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("[AutoPy] Usage: python word_cloud.py <text_file> [title]")
        sys.exit(1)

    file_path = sys.argv[1]
    title = sys.argv[2] if len(sys.argv) > 2 else None
    generate_word_cloud(file_path, chart_title=title)
