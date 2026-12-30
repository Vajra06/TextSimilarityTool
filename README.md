# Text Similarity and Comparison Tool

## About the Project

The Text Similarity and Comparison Tool is a web-based application developed using Python and Flask. It allows users to compare two text passages and calculate their similarity percentage using TF-IDF (Term Frequency–Inverse Document Frequency) and Cosine Similarity.

The application also identifies common words and unique words present in each text.

## Features

- Compare two text passages.
- Calculate text similarity percentage.
- Identify common words between two texts.
- Display words unique to the first text.
- Display words unique to the second text.
- Simple and user-friendly interface.
- Responsive web design.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Scikit-learn
- TF-IDF
- Cosine Similarity

## Project Structure

```text
TextSimilarityTool/
│
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Navigate to the Project Folder
cd TextSimilarityTool

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Run the Application
python app.py

### 5. Open in Browser
Open the following address:
http://127.0.0.1:5000


## How It Works

1. The user enters two text passages.
2. Flask receives the submitted text.
3. TF-IDF converts the text into numerical vectors.
4. Cosine Similarity calculates the similarity between the vectors.
5. The application displays the similarity percentage and word comparison results.

## Future Enhancements

- Support document uploads.
- Add comparison history.
- Improve semantic text comparison.
- Add graphical representation of similarity results.

## Author

Developed as an MCA Micro Project.
