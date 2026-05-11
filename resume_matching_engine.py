import math

# ─────────────────────────────────────────────
# SKILL ALIASES  (exactly as provided)
# ─────────────────────────────────────────────
SKILL_ALIASES = {
    # Languages
    "python": "python",
    "pyhton": "python",
    "java": "java",
    "javascript": "javascript",
    "javascrpit": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "typescrpit": "typescript",
    "c++": "cpp",
    "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",
    # ML / Data
    "machinelearning": "machine_learning",
    "machine learning": "machine_learning",
    "ml": "machine_learning",
    "sklearn": "machine_learning",
    "deeplearning": "deep_learning",
    "deep learning": "deep_learning",
    "deep-learning": "deep_learning",
    "tensorflow": "tensorflow",
    "pytorch": "pytorch",
    "keras": "keras",
    "nlp": "nlp",
    "bert": "bert",
    "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics",
    "stats": "statistics",
    "regression": "regression",
    "clustering": "clustering",
    "data-viz": "data_visualization",
    "data visualization": "data_visualization",
    "data viz": "data_visualization",
    "matplotlib": "data_visualization",
    "tableau": "data_visualization",
    "power-bi": "data_visualization",
    "power bi": "data_visualization",
    "powerbi": "data_visualization",
    "pandas": "pandas",
    "numpy": "numpy",
    # Web — Frontend
    "react": "react",
    "reacts": "react",
    "reactjs": "react",
    "vue": "vue",
    "vue.js": "vue",
    "vuejs": "vue",
    "redux": "redux",
    "tailwind": "tailwind",
    "html/css": "html_css",
    "html css": "html_css",
    "html": "html_css",
    "css": "html_css",
    "jest": "jest",
    "graphql": "graphql",
    # Web — Backend
    "node.js": "nodejs",
    "nodejs": "nodejs",
    "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot",
    "springboot": "spring_boot",
    "rest api": "rest_api",
    "rest": "rest_api",
    "restapi": "rest_api",
    "microservices": "microservices",
    # Databases
    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",
    "postgresql": "postgresql",
    "postgres": "postgresql",
    "mongodb": "mongodb",
    "redis": "redis",
    # DevOps / Cloud
    "docker": "docker",
    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",
    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",
    "aws": "aws",
    # Mobile
    "android": "android",
    "firebase": "firebase",
    # CS Fundamentals
    "algorithms": "algorithms",
    "algoritms": "algorithms",
    "data structure": "data_structures",
    "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    # Design
    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",
    "figma": "figma",
}

# ─────────────────────────────────────────────
# DEFAULT DATASETS (used if user skips input)
# ─────────────────────────────────────────────
DEFAULT_RESUMES = [
    {"id": "01", "name": "Arjun Sharma",    "raw": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    {"id": "02", "name": "Priya Nair",      "raw": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    {"id": "03", "name": "Rahul Gupta",     "raw": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    {"id": "04", "name": "Sneha Patel",     "raw": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    {"id": "05", "name": "Vikram Singh",    "raw": "C++, Algoritms, Data Structure, competitive programming, python"},
    {"id": "06", "name": "Ananya Krishnan", "raw": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    {"id": "07", "name": "Karan Mehta",     "raw": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    {"id": "08", "name": "Deepika Rao",     "raw": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    {"id": "09", "name": "Aditya Kumar",    "raw": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    {"id": "10", "name": "Meera Iyer",      "raw": "python, R, statistics, ML, regression, clustering, Power-BI"},
]

DEFAULT_JDS = [
    {
        "id": "JD-1",
        "company": "Kakao (ML Engineer)",
        "required": ["python", "machine_learning", "deep_learning", "tensorflow", "pytorch", "sql", "data_visualization"],
        "preferred": ["nlp", "bert", "feature_engineering", "statistics"],
    },
    {
        "id": "JD-2",
        "company": "Naver (Backend Engineer)",
        "required": ["java", "spring_boot", "mysql", "postgresql", "microservices", "docker", "kubernetes"],
        "preferred": ["rest_api", "ci_cd", "redis"],
    },
    {
        "id": "JD-3",
        "company": "Line (Frontend Engineer)",
        "required": ["javascript", "react", "vue", "typescript", "rest_api", "html_css"],
        "preferred": ["nodejs", "graphql", "redux", "jest", "aws"],
    },
]


# ─────────────────────────────────────────────
# USER INPUT — RESUMES
# ─────────────────────────────────────────────
def input_resumes():
    print("\n" + "=" * 60)
    print("RESUME INPUT")
    print("=" * 60)
    print("Enter resumes one by one.")
    print("Leave candidate name blank to stop adding resumes.")
    print("(Press Enter with no name to use the default 10-candidate dataset)\n")

    resumes = []
    idx = 1

    while True:
        name = input(f"Candidate #{idx} name (or Enter to finish): ").strip()
        if not name:
            break
        raw = input(f"  Skills for {name} (comma-separated): ").strip()
        if not raw:
            print("  No skills entered, skipping this candidate.")
            continue
        resumes.append({"id": str(idx).zfill(2), "name": name, "raw": raw})
        idx += 1

    if not resumes:
        print("\n[No input given — loading default dataset.]\n")
        return DEFAULT_RESUMES

    print(f"\n[{len(resumes)} resume(s) loaded.]\n")
    return resumes


# ─────────────────────────────────────────────
# USER INPUT — JOB DESCRIPTIONS
# ─────────────────────────────────────────────
def input_jds():
    print("\n" + "=" * 60)
    print("JOB DESCRIPTION INPUT")
    print("=" * 60)
    print("Enter JDs one by one.")
    print("Leave company name blank to stop adding JDs.")
    print("(Press Enter with no name to use the default 3-JD dataset)\n")
    print("NOTE: JD skills must be canonical skill names from SKILL_ALIASES")
    print("      e.g. python, machine_learning, react, spring_boot, etc.\n")

    jds = []
    idx = 1

    while True:
        company = input(f"JD #{idx} — Company & Role (or Enter to finish): ").strip()
        if not company:
            break

        required_raw = input(f"  Required skills (comma-separated canonical names): ").strip()
        preferred_raw = input(f"  Preferred skills (comma-separated canonical names, or Enter to skip): ").strip()

        required = [s.strip().lower() for s in required_raw.split(",") if s.strip()]
        preferred = [s.strip().lower() for s in preferred_raw.split(",") if s.strip()]

        if not required:
            print("  No required skills entered, skipping this JD.")
            continue

        jds.append({
            "id": f"JD-{idx}",
            "company": company,
            "required": required,
            "preferred": preferred,
        })
        idx += 1

    if not jds:
        print("\n[No input given — loading default JD dataset.]\n")
        return DEFAULT_JDS

    print(f"\n[{len(jds)} JD(s) loaded.]\n")
    return jds


# ─────────────────────────────────────────────
# STEP 1 & 2 — NORMALIZE + DEDUPLICATE
# ─────────────────────────────────────────────
def normalize_skills(raw_string):
    """
    Normalize a raw skill string:
    1. Split on commas
    2. Lowercase + strip each token
    3. Try multi-word alias matches first, then single-token
    4. Discard tokens not in SKILL_ALIASES
    5. Deduplicate (preserve order for transparency)
    """
    tokens = [t.strip().lower() for t in raw_string.split(",")]

    # Sort alias keys by length desc so multi-word phrases match first
    sorted_aliases = sorted(SKILL_ALIASES.keys(), key=lambda k: -len(k))

    canonical_skills = []
    seen = set()

    for token in tokens:
        matched = None
        for alias_key in sorted_aliases:
            if token == alias_key:
                matched = SKILL_ALIASES[alias_key]
                break
        if matched and matched not in seen:
            canonical_skills.append(matched)
            seen.add(matched)
        # tokens with no match are discarded

    return canonical_skills


# ─────────────────────────────────────────────
# STEP 3 — BUILD VOCABULARY
# ─────────────────────────────────────────────
def build_vocabulary(normalized_resumes):
    vocab = set()
    for skills in normalized_resumes:
        vocab.update(skills)
    return sorted(vocab)  # alphabetical


# ─────────────────────────────────────────────
# STEP 4 — TF-IDF
# ─────────────────────────────────────────────
def compute_tf_idf(normalized_resumes, vocab, N=None):
    if N is None:
        N = len(normalized_resumes)

    # Document frequency: how many resumes contain each skill
    df = {skill: 0 for skill in vocab}
    for skills in normalized_resumes:
        for skill in skills:
            df[skill] += 1

    # IDF: ln(N / df(skill))  — no smoothing
    idf = {skill: math.log(N / df[skill]) for skill in vocab}

    # TF-IDF vectors
    tfidf_vectors = []
    for skills in normalized_resumes:
        n = len(skills)  # unique skills after dedup
        vec = []
        for skill in vocab:
            if skill in skills:
                tf = 1 / n
                vec.append(tf * idf[skill])
            else:
                vec.append(0.0)
        tfidf_vectors.append(vec)

    return tfidf_vectors, idf


# ─────────────────────────────────────────────
# STEP 5 — JD BINARY VECTORS
# ─────────────────────────────────────────────
def build_jd_vector(jd, vocab):
    """
    Weighted JD vector:
      Required skills  -> 1.0
      Preferred skills -> 0.5
      Absent skills    -> 0.0
    """
    required_set  = set(jd["required"])
    preferred_set = set(jd["preferred"])
    vec = []
    for skill in vocab:
        if skill in required_set:
            vec.append(1.0)
        elif skill in preferred_set:
            vec.append(0.5)
        else:
            vec.append(0.0)
    return vec


# ─────────────────────────────────────────────
# STEP 6 — COSINE SIMILARITY
# ─────────────────────────────────────────────
def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
def main():
    # --- Collect datasets from user ---
    RESUMES = input_resumes()
    JDS     = input_jds()

    N = len(RESUMES)  # corpus size (dynamic)

    # --- Normalize all resumes ---
    normalized = []
    print("=" * 60)
    print("STEP 1+2: NORMALIZED & DEDUPLICATED SKILLS")
    print("=" * 60)
    for resume in RESUMES:
        skills = normalize_skills(resume["raw"])
        normalized.append(skills)
        print(f"{resume['name']:20s} -> {skills}")

    # --- Build vocabulary ---
    vocab = build_vocabulary(normalized)
    print(f"\nSTEP 3: VOCABULARY ({len(vocab)} terms)")
    print(vocab)

    # --- TF-IDF ---
    tfidf_vectors, idf = compute_tf_idf(normalized, vocab, N)
    print(f"\nSTEP 4: IDF VALUES (corpus = {N} resumes, showing first 8 terms)")
    for skill in list(vocab)[:8]:
        df_count = sum(1 for skills in normalized if skill in skills)
        print(f"  IDF({skill}) = ln({N}/{df_count}) = {idf[skill]:.4f}")

    print("\nTF-IDF VECTORS (non-zero entries per resume):")
    for i, resume in enumerate(RESUMES):
        non_zero = {vocab[j]: round(tfidf_vectors[i][j], 4)
                    for j in range(len(vocab)) if tfidf_vectors[i][j] > 0}
        print(f"  {resume['name']:20s}: {non_zero}")

    # --- JD binary vectors + ranking ---
    print("\n" + "=" * 60)
    print("STEP 5+6: COSINE SIMILARITY RANKINGS")
    print("=" * 60)

    top_n = min(3, len(RESUMES))   # top-3 or fewer if corpus is small

    print("\n--- FINAL RESULTS ---")
    for jd in JDS:
        jd_vec = build_jd_vector(jd, vocab)
        scores = []
        for i, resume in enumerate(RESUMES):
            sim = cosine_similarity(tfidf_vectors[i], jd_vec)
            scores.append((resume["name"], sim))

        # Sort: descending score, then alphabetical name for ties
        scores.sort(key=lambda x: (-round(x[1], 2), x[0]))
        top = scores[:top_n]

        print(f"\n{jd['id']} — {jd['company']}")
        result_parts = [f"{name}({score:.2f})" for name, score in top]
        print(", ".join(result_parts))

        # Full ranking for transparency
        print("  Full ranking:")
        for name, score in scores:
            print(f"    {name:20s}  {score:.4f}")


if __name__ == "__main__":
    main()
