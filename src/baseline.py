from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from parser import extract_text

def rank_resumes_tfidf(jd_text: str, resume_dir: str):
    files = [p for p in Path(resume_dir).iterdir() if p.suffix.lower() in {".pdf", ".docx"}]
    texts = [extract_text(str(p)) for p in files]

    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([jd_text] + texts)
    scores = cosine_similarity(matrix[0:1], matrix[1:]).flatten()

    results = sorted(zip([f.name for f in files], [round(s * 100, 2) for s in scores]), key=lambda x: x[1], reverse=True,)
    return results

if __name__ == "__main__":
    jd = Path("data/sample_jd.txt").read_text(encoding="utf-8")
    for rank, (name, score) in enumerate(rank_resumes_tfidf(jd, "data/resumes"), start=1):
        print(f"{rank}. {name}: {score}%")