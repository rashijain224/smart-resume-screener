# Smart Resume Screener

A lightweight, blind resume screening and candidate ranking web app built with Python, scikit-learn, and Streamlit. It ranks candidates against any pasted job description using TF-IDF vectorization and cosine similarity—while excluding demographic and identifying fields from the scoring process.

## Features
- **Blind Screening:** Excludes `Name`, `Age`, `Gender`, `Institute_Name`, and `Graduation_Year` from matching to reduce bias.
- **TF-IDF + Cosine Similarity Engine:** Scores and ranks 1,200 resumes in milliseconds.
- **Explainable Matches:** Displays match percentages alongside overlapping keywords between the job description and each candidate profile.
- **Interactive Dashboard:** Filter by minimum years of experience, switch between preset roles, and export shortlists as CSV.

## Project Structure
smart-resume-screener/
├── app.py                  # Streamlit web application
├── src/
│   └── matcher.py          # Blind text builder & TF-IDF ranking engine
├── data/
│   └── resume_dataset_1200.csv
├── notebooks/
│   └── explore.ipynb       # Exploratory analysis & prototyping
├── requirements.txt
└── README.md

## Quick Start
```bash
git clone <your-repo-url>
cd smart-resume-screener
python -m venv venv
venv\Scripts\activate      # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py

Tech Stack

Data Processing: pandas
NLP / Ranking: scikit-learn (TfidfVectorizer, cosine_similarity)
UI: Streamlit

