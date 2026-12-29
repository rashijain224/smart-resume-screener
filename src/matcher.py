import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

RESUME_COLS = ["Education_Level","Field_of_Study","Degrees","Experience_Years","Current_Job_Title","Previous_Job_Titles","Skills",
    "Certifications",]

def load_resumes(csv_path):
    df = pd.read_csv(csv_path)
    df["resume_text"] = (
        df[RESUME_COLS].fillna("").astype(str).agg(" ".join, axis=1))
    return df


def _extract_matched_terms(jd_text, resume_text, max_terms=6):
    jd_words = set(re.findall(r"[a-zA-Z0-9\+\#\.]{2,}", jd_text.lower()))
    stop = {
        "the", "and", "for", "with", "that", "this", "from", "are", "you",
        "your", "will", "have", "looking", "experience", "strong", "plus",
        "background", "role", "team", "work", "skills", "knowledge",
    }
    jd_words = jd_words - stop
    res_words = set(re.findall(r"[a-zA-Z0-9\+\#\.]{2,}", resume_text.lower()))
    matched = sorted(jd_words & res_words)
    return ", ".join(matched[:max_terms]) if matched else "—"


def rank_resumes(jd_text, df, top_n=10):
    docs = [jd_text] + df["resume_text"].tolist()
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(docs)
    scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

    results = df[
        ["Name", "Current_Job_Title", "Experience_Years", "Education_Level", "Skills"]
    ].copy()
    results["Match Score"] = (scores * 100).round(1)
    results["Matched Keywords"] = [
        _extract_matched_terms(jd_text, text) for text in df["resume_text"]
    ]
    return (
        results.sort_values("Match Score", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )