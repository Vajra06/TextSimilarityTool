from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    common_words = []
    unique1 = []
    unique2 = []

    text1 = ""
    text2 = ""

    if request.method == "POST":

        text1 = request.form["text1"]
        text2 = request.form["text2"]

        if text1.strip() and text2.strip():

            # Calculate similarity using TF-IDF

            documents = [text1, text2]

            vectorizer = TfidfVectorizer()

            try:
                tfidf_matrix = vectorizer.fit_transform(documents)

                similarity = cosine_similarity(
                    tfidf_matrix[0:1],
                    tfidf_matrix[1:2]
                )

                result = round(similarity[0][0] * 100, 2)

            except ValueError:
                result = 0.0

            # Extract words from both texts

            words1 = set(re.findall(r'\b\w+\b', text1.lower()))
            words2 = set(re.findall(r'\b\w+\b', text2.lower()))

            # Find common and unique words

            common_words = sorted(words1.intersection(words2))

            unique1 = sorted(words1 - words2)

            unique2 = sorted(words2 - words1)

    return render_template(
        "index.html",
        result=result,
        common_words=common_words,
        unique1=unique1,
        unique2=unique2,
        text1=text1,
        text2=text2
    )


if __name__ == "__main__":
    app.run(debug=True)