import streamlit as st
from src.matcher import load_resumes, rank_resumes

st.set_page_config(
    page_title="Smart Resume Screener",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        /* Hide default Streamlit chrome */
        #MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0; }
        .block-container { padding-top: 1.5rem; padding-bottom: 2.5rem; max-width: 1180px; }

        /* Hero Header */
        .hero-wrap {
            display: flex; align-items: center; justify-content: space-between;
            padding-bottom: 1rem; margin-bottom: 1.25rem;
            border-bottom: 1px solid rgba(148, 163, 184, 0.14);
        }
        .hero-title { font-size: 2rem; font-weight: 700; letter-spacing: -0.02em; color: #F8FAFC; margin: 0; }
        .hero-sub { font-size: 0.95rem; color: #94A3B8; margin: 0.25rem 0 0 0; }
        .status-pill {
            display: inline-flex; align-items: center; gap: 0.4rem;
            background: rgba(16, 185, 129, 0.12); color: #34D399;
            border: 1px solid rgba(16, 185, 129, 0.28);
            padding: 0.35rem 0.75rem; border-radius: 999px;
            font-size: 0.78rem; font-weight: 600; white-space: nowrap;
        }
        .status-dot { width: 7px; height: 7px; border-radius: 50%; background: #34D399; }

        /* Metric cards */
        div[data-testid="stMetric"] {
            background: #111827;
            border: 1px solid rgba(148, 163, 184, 0.14);
            border-radius: 12px;
            padding: 0.9rem 1.15rem;
        }
        div[data-testid="stMetric"] label { color: #94A3B8 !important; font-size: 0.8rem !important; }

        /* Candidate card */
        .cand-card {
            background: #111827;
            border: 1px solid rgba(148, 163, 184, 0.14);
            border-radius: 14px;
            padding: 1.15rem 1.35rem;
            margin-bottom: 0.85rem;
            transition: border-color 0.15s ease;
        }
        .cand-card:hover { border-color: rgba(99, 102, 241, 0.55); }
        .cand-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 1rem; }
        .cand-rank {
            display: inline-flex; align-items: center; justify-content: center;
            width: 28px; height: 28px; border-radius: 8px;
            background: rgba(99, 102, 241, 0.16); color: #A5B4FC;
            font-size: 0.8rem; font-weight: 700; margin-right: 0.65rem; flex-shrink: 0;
        }
        .cand-name { font-size: 1.05rem; font-weight: 600; color: #F8FAFC; }
        .cand-meta { font-size: 0.84rem; color: #94A3B8; margin-top: 0.15rem; }
        .cand-score { font-size: 1.25rem; font-weight: 700; color: #A5B4FC; text-align: right; line-height: 1.1; }
        .cand-score-label { font-size: 0.7rem; color: #64748B; text-transform: uppercase; letter-spacing: 0.04em; }

        .bar-track {
            width: 100%; height: 6px; border-radius: 999px;
            background: rgba(148, 163, 184, 0.12); margin: 0.8rem 0 0.7rem 0; overflow: hidden;
        }
        .bar-fill {
            height: 100%; border-radius: 999px;
            background: linear-gradient(90deg, #6366F1, #38BDF8);
        }

        .chip-row { display: flex; flex-wrap: wrap; gap: 0.4rem; margin-top: 0.45rem; }
        .chip {
            font-size: 0.74rem; padding: 0.2rem 0.58rem; border-radius: 6px;
            background: rgba(99, 102, 241, 0.12); color: #C7D2FE;
            border: 1px solid rgba(99, 102, 241, 0.25);
        }
        .chip-muted {
            font-size: 0.74rem; padding: 0.2rem 0.58rem; border-radius: 6px;
            background: rgba(148, 163, 184, 0.08); color: #94A3B8;
            border: 1px solid rgba(148, 163, 184, 0.15);
        }

        /* Sidebar polish */
        section[data-testid="stSidebar"] {
            border-right: 1px solid rgba(148, 163, 184, 0.12);
        }
        .privacy-box {
            background: rgba(16, 185, 129, 0.07);
            border: 1px solid rgba(16, 185, 129, 0.2);
            border-radius: 10px; padding: 0.75rem 0.9rem;
            font-size: 0.8rem; color: #CBD5E1; line-height: 1.45;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

SAMPLE_JDS = {
    "Data Scientist / AI Engineer": (
        "Looking for a Data Scientist or AI Engineer with experience in Deep Learning, "
        "Machine Learning, Spark, Docker, and Kubernetes. Strong background in Statistics "
        "and cloud platforms is a plus."
    ),
    "Cybersecurity Engineer": (
        "Hiring a Cybersecurity Engineer skilled in network security, penetration testing, "
        "SIEM, cloud security, Kubernetes, Terraform, and incident response."
    ),
    "Full-Stack Developer": (
        "Seeking a Full-Stack Developer proficient in Python, React, SQL, REST APIs, "
        "Docker, MongoDB, and Agile software development."
    ),
    "Custom": "",
}


@st.cache_data
def get_data():
    return load_resumes("data/resume_dataset_1200.csv")


df = get_data()

# Sidebar
with st.sidebar:
    st.markdown("### Screening Controls")
    preset = st.selectbox("Sample role preset",
                          list(SAMPLE_JDS.keys()), index=0)
    top_n = st.slider("Candidates to display",
                      min_value=5, max_value=25, value=10)
    min_exp = st.slider("Minimum experience (years)",
                        min_value=0, max_value=20, value=0)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="privacy-box">
            <strong style="color:#34D399;">Blind Screening Enabled</strong><br>
            Scoring excludes name, age, gender, institute, and graduation year.
            <div style="margin-top:0.5rem; color:#94A3B8; font-size:0.75rem;">
                Dataset loaded: <strong>{len(df):,}</strong> resumes
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Hero Header
st.markdown(
    """
    <div class="hero-wrap">
        <div>
            <h1 class="hero-title">Smart Resume Screener</h1>
            <p class="hero-sub">Objective candidate ranking powered by blind TF-IDF similarity and keyword overlap.</p>
        </div>
        <div class="status-pill"><span class="status-dot"></span> Blind Mode Active</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Job Description Input
jd_text = st.text_area(
    "Job Description",
    value=SAMPLE_JDS[preset],
    height=120,
    placeholder="Paste a job description here or pick a role preset from the sidebar...",
    label_visibility="collapsed",
)

if not jd_text.strip():
    st.info("Paste a job description above or pick a preset from the sidebar to see ranked candidates.")
    st.stop()

filtered_df = df[df["Experience_Years"].fillna(0) >= min_exp]
if filtered_df.empty:
    st.warning("No candidates match that minimum experience filter.")
    st.stop()

results = rank_resumes(jd_text, filtered_df, top_n=top_n)

# KPI Metrics Row
m1, m2, m3, m4 = st.columns(4)
m1.metric("Resumes Screened", f"{len(filtered_df):,}")
m2.metric("Top Match", f"{results['Match Score'].max():.1f}%")
m3.metric("Avg (Top N)", f"{results['Match Score'].mean():.1f}%")
m4.metric("Shortlisted", f"{len(results)}")

st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)

# View Switcher + Export
head_col, exp_col = st.columns([3, 1])
with head_col:
    tab_cards, tab_table = st.tabs(["Card View", "Table View"])
with exp_col:
    csv = results.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Export Shortlist (CSV)",
        data=csv,
        file_name="ranked_candidates.csv",
        mime="text/csv",
        use_container_width=True,
    )

# Card View
with tab_cards:
    for idx, row in results.iterrows():
        score = float(row["Match Score"])
        # scaled visually since TF-IDF maxes ~30-50%
        bar_width = min(max(score * 2.2, 4), 100)
        role = row["Current_Job_Title"] if str(
            row["Current_Job_Title"]) != "nan" else "Not specified"
        exp = int(row["Experience_Years"]) if str(
            row["Experience_Years"]) != "nan" else 0
        edu = row["Education_Level"] if str(
            row["Education_Level"]) != "nan" else "—"

        matched_raw = str(row["Matched Keywords"])
        matched_chips = "".join(
            f'<span class="chip">{kw.strip()}</span>'
            for kw in matched_raw.split(",")
            if kw.strip() and kw.strip() != "—"
        )
        skills_list = [s.strip()
                       for s in str(row["Skills"]).split(",") if s.strip()][:5]
        skill_chips = "".join(
            f'<span class="chip-muted">{s}</span>' for s in skills_list)

        st.markdown(
            f"""
            <div class="cand-card">
                <div class="cand-top">
                    <div style="display:flex; align-items:flex-start;">
                        <div class="cand-rank">#{idx + 1}</div>
                        <div>
                            <div class="cand-name">{row['Name']}</div>
                            <div class="cand-meta">{role} &nbsp;·&nbsp; {exp} yrs exp &nbsp;·&nbsp; {edu}</div>
                        </div>
                    </div>
                    <div>
                        <div class="cand-score">{score:.1f}%</div>
                        <div class="cand-score-label">Match Score</div>
                    </div>
                </div>
                <div class="bar-track"><div class="bar-fill" style="width:{bar_width:.1f}%;"></div></div>
                <div class="chip-row">{matched_chips}{skill_chips}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# Table View
with tab_table:
    st.dataframe(
        results,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Name": st.column_config.TextColumn("Candidate", width="medium"),
            "Current_Job_Title": st.column_config.TextColumn("Current Role", width="medium"),
            "Experience_Years": st.column_config.NumberColumn("Exp (Yrs)", format="%d"),
            "Education_Level": st.column_config.TextColumn("Education", width="small"),
            "Match Score": st.column_config.ProgressColumn(
                "Match Score", format="%.1f%%", min_value=0, max_value=100
            ),
            "Matched Keywords": st.column_config.TextColumn("Matched JD Keywords", width="medium"),
            "Skills": st.column_config.TextColumn("Skills", width="large"),
        },
    )
