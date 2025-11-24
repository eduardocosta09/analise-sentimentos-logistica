import matplotlib.pyplot as plt
from wordcloud import WordCloud
from collections import Counter
import os

def plot_wordcloud(text_series, output_path='images/wordcloud.png'):
    text = ' '.join(text_series.dropna().astype(str).tolist())
    if not text:
        print('Sem texto para gerar wordcloud.')
        return
    wc = WordCloud(width=800, height=400).generate(text)
    plt.figure(figsize=(10,5))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    plt.close()

def top_n_words(text_series, n=20):
    words = ' '.join(text_series.dropna().astype(str).tolist()).split()
    c = Counter(words)
    return c.most_common(n)
