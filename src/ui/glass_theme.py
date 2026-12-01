
GLASS_CSS = r"""
/* ==========================================================
   CYBERSAATHI — PREMIUM GLASS DESIGN SYSTEM
   ========================================================== */

:root {
    --bg: #07111f;
    --surface: rgba(16, 31, 51, 0.68);
    --surface-strong: rgba(18, 35, 57, 0.92);
    --line: rgba(148, 190, 225, 0.16);
    --text: #eaf4ff;
    --muted: #98abc1;

    --cyan: #68d5ff;
    --blue: #78a8ff;
    --mint: #69e0b6;
    --amber: #ffd27a;
    --rose: #ff8f9f;

    --radius-sm: 12px;
    --radius-md: 18px;
    --radius-lg: 24px;
    --radius-xl: 30px;
}


/* ==========================================================
   GLOBAL APPLICATION
   ========================================================== */

.stApp {
    background:
        radial-gradient(
            ellipse at 12% 8%,
            rgba(42, 116, 170, 0.25),
            transparent 32%
        ),
        radial-gradient(
            ellipse at 88% 15%,
            rgba(83, 74, 175, 0.20),
            transparent 28%
        ),
        linear-gradient(
            145deg,
            #07111f 0%,
            #091827 52%,
            #0b1325 100%
        );

    color: var(--text);
}

[data-testid="stHeader"],
[data-testid="stToolbar"] {
    background: transparent;
}

.block-container {
    max-width: 1380px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4 {
    color: var(--text) !important;
    letter-spacing: -0.035em;
}

p, li, label {
    color: var(--text);
}

small, .muted {
    color: var(--muted) !important;
}

.stMarkdown {
    color: var(--text);
}


/* ==========================================================
   SIDEBAR
   ========================================================== */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        rgba(9, 21, 37, 0.97),
        rgba(8, 17, 30, 0.94)
    );

    border-right: 1px solid var(--line);
}

[data-testid="stSidebar"] * {
    color: var(--text);
}

[data-testid="stSidebar"] .stRadio {
    margin-top: 0.5rem;
}

[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 0.25rem;
}

[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 0.55rem 0.65rem;
    border-radius: 12px;
    transition: background 0.2s ease;
}

[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(104, 213, 255, 0.08);
}

[data-testid="stSidebar"] hr {
    border-color: rgba(148, 190, 225, 0.13) !important;
}


/* ==========================================================
   GLASS CARDS
   ========================================================== */

.glass-card {
    background: linear-gradient(
        145deg,
        rgba(255, 255, 255, 0.075),
        rgba(255, 255, 255, 0.025)
    );

    border: 1px solid var(--line);
    border-radius: var(--radius-lg);
    padding: 1.2rem 1.3rem;

    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);

    box-shadow:
        0 16px 42px rgba(0, 0, 0, 0.18),
        inset 0 1px 0 rgba(255, 255, 255, 0.07);

    transition:
        border-color 0.2s ease,
        transform 0.2s ease,
        background 0.2s ease;
}

.glass-card:hover {
    border-color: rgba(104, 213, 255, 0.24);
}

.card-title {
    font-weight: 750;
    font-size: 1.05rem;
    color: #f2f8ff;
    margin: 0.4rem 0;
}

.card-copy {
    color: #a8bbd1;
    line-height: 1.65;
    font-size: 0.9rem;
}

.feature-icon {
    font-size: 1.45rem;
}


/* ==========================================================
   GENERAL HERO AND EYEBROWS
   ========================================================== */

.hero {
    position: relative;
    overflow: hidden;

    background: linear-gradient(
        120deg,
        rgba(22, 75, 111, 0.58),
        rgba(29, 39, 80, 0.46)
    );

    border: 1px solid rgba(115, 205, 255, 0.23);
    border-radius: var(--radius-xl);
    padding: 2rem;

    box-shadow: 0 18px 60px rgba(0, 0, 0, 0.2);
}

.hero::after {
    content: "";
    position: absolute;
    width: 260px;
    height: 260px;
    right: -80px;
    top: -110px;
    border-radius: 50%;

    background: radial-gradient(
        circle,
        rgba(104, 213, 255, 0.25),
        transparent 70%
    );

    pointer-events: none;
}

.hero-title {
    font-size: clamp(1.8rem, 4vw, 3.15rem);
    font-weight: 800;
    letter-spacing: -0.055em;
    line-height: 1.05;
    margin: 0.45rem 0 0.7rem;
    color: #f4f9ff;
}

.hero-copy {
    max-width: 680px;
    color: #c0d1e4;
    font-size: 1.02rem;
    line-height: 1.7;
}

.eyebrow {
    text-transform: uppercase;
    letter-spacing: 0.16em;
    font-size: 0.72rem;
    font-weight: 800;
    color: var(--cyan);
}

.pill {
    display: inline-block;
    border: 1px solid rgba(104, 213, 255, 0.25);
    background: rgba(104, 213, 255, 0.09);
    border-radius: 999px;
    padding: 0.35rem 0.75rem;
    color: #bfeeff;
    font-size: 0.75rem;
    font-weight: 700;
}


/* ==========================================================
   METRICS
   ========================================================== */

.metric-card {
    min-height: 130px;
}

.metric-label {
    color: var(--muted);
    font-size: 0.82rem;
    font-weight: 600;
}

.metric-value {
    font-size: 1.8rem;
    font-weight: 800;
    letter-spacing: -0.05em;
    margin: 0.3rem 0;
    color: #f3f8ff;
}

.metric-note {
    color: #9db1c8;
    font-size: 0.8rem;
}

div[data-testid="stMetric"] {
    background: var(--surface);
    border: 1px solid var(--line);
    padding: 1rem;
    border-radius: var(--radius-md);
    backdrop-filter: blur(14px);
}

div[data-testid="stMetric"] label {
    color: var(--muted) !important;
}


/* ==========================================================
   BUTTONS
   ========================================================== */

.stButton > button {
    width: 100%;
    min-height: 2.85rem;

    border-radius: 14px;
    border: 1px solid rgba(104, 213, 255, 0.26);

    background: linear-gradient(
        135deg,
        rgba(53, 131, 180, 0.42),
        rgba(57, 74, 138, 0.42)
    );

    color: #eff9ff !important;
    font-weight: 750;

    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06);

    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: rgba(104, 213, 255, 0.55);

    background: linear-gradient(
        135deg,
        rgba(53, 131, 180, 0.62),
        rgba(57, 74, 138, 0.60)
    );

    transform: translateY(-2px);

    box-shadow: 0 8px 22px rgba(30, 100, 170, 0.18);
}

.stButton > button:active {
    transform: translateY(0);
}

.stButton > button:focus-visible {
    outline: 2px solid var(--cyan);
    outline-offset: 3px;
}


/* ==========================================================
   TEXT INPUTS AND TEXT AREAS
   ========================================================== */

/* Style the actual Streamlit textarea container. */
div[data-testid="stTextArea"] {
    width: 100%;
}

div[data-testid="stTextArea"] [data-baseweb="textarea"] {
    background: rgba(6, 16, 29, 0.78) !important;

    border: 1px solid rgba(148, 190, 225, 0.20) !important;
    border-radius: 16px !important;

    box-shadow: none !important;
    overflow: hidden;

    transition:
        border-color 0.2s ease,
        box-shadow 0.2s ease;
}

/* Remove the default red-looking focus outline. */
div[data-testid="stTextArea"]:focus-within [data-baseweb="textarea"] {
    border: 1px solid rgba(104, 213, 255, 0.58) !important;

    box-shadow:
        0 0 0 3px rgba(104, 213, 255, 0.09) !important;
}

div[data-testid="stTextArea"] textarea {
    background: transparent !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;

    color: var(--text) !important;

    min-height: 180px;
    padding: 1rem 1.1rem !important;

    font-size: 0.95rem;
    line-height: 1.7;
}

div[data-testid="stTextArea"] textarea::placeholder {
    color: #71879e !important;
    opacity: 1;
}

.stTextInput input {
    background: rgba(6, 16, 29, 0.72) !important;
    border: 1px solid rgba(148, 190, 225, 0.18) !important;
    border-radius: 14px !important;
    color: var(--text) !important;
}

.stTextInput input:focus {
    border-color: rgba(104, 213, 255, 0.45) !important;
    box-shadow: 0 0 0 3px rgba(104, 213, 255, 0.08) !important;
}


/* ==========================================================
   SELECT BOXES
   ========================================================== */

div[data-baseweb="select"] > div {
    background: rgba(6, 16, 29, 0.72);
    border-radius: 12px;
    border-color: var(--line);
}


/* ==========================================================
   TABS
   ========================================================== */

div[data-baseweb="tab-list"] {
    gap: 0.45rem;
}

button[data-baseweb="tab"] {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid var(--line);
    border-radius: 12px;
    color: var(--muted);
    padding: 0.6rem 1rem;
    transition: all 0.2s ease;
}

button[data-baseweb="tab"]:hover {
    background: rgba(104, 213, 255, 0.08);
}

button[data-baseweb="tab"][aria-selected="true"] {
    background: rgba(104, 213, 255, 0.12);
    border-color: rgba(104, 213, 255, 0.32);
    color: #eaf8ff;
}


/* ==========================================================
   ALERTS, EXPANDERS AND TABLES
   ========================================================== */

div[data-testid="stAlert"] {
    border-radius: 16px;
    border: 1px solid var(--line);
}

[data-testid="stExpander"] {
    border: 1px solid var(--line);
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.025);
}

[data-testid="stDataFrame"],
[data-testid="stTable"] {
    border: 1px solid var(--line);
    border-radius: 14px;
    overflow: hidden;
}

hr {
    border-color: rgba(148, 190, 225, 0.14) !important;
}

[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(
        90deg,
        var(--cyan),
        var(--mint)
    );
}

footer {
    visibility: hidden;
}


/* ==========================================================
   D2 — PREMIUM DASHBOARD
   ========================================================== */

.dashboard-hero {
    position: relative;
    overflow: hidden;

    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 2rem;

    min-height: 330px;
    padding: 2.6rem 3rem;

    border-radius: var(--radius-xl);
    border: 1px solid rgba(115, 205, 255, 0.20);

    background:
        radial-gradient(
            circle at 80% 50%,
            rgba(80, 145, 255, 0.18),
            transparent 35%
        ),
        linear-gradient(
            125deg,
            rgba(18, 62, 94, 0.65),
            rgba(20, 31, 65, 0.72)
        );

    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);

    box-shadow:
        0 25px 70px rgba(0, 0, 0, 0.25),
        inset 0 1px 0 rgba(255, 255, 255, 0.08);
}

.dashboard-hero::before {
    content: "";
    position: absolute;

    width: 400px;
    height: 400px;

    top: -240px;
    left: -150px;

    border-radius: 50%;

    background: radial-gradient(
        circle,
        rgba(83, 202, 255, 0.12),
        transparent 70%
    );

    pointer-events: none;
}

.hero-left {
    position: relative;
    z-index: 2;
    flex: 1;
    max-width: 700px;
}

.dashboard-heading {
    margin-top: 1rem !important;
    margin-bottom: 1rem !important;

    font-size: clamp(2.2rem, 4.3vw, 3.7rem) !important;
    line-height: 1.08 !important;
    font-weight: 850 !important;
    letter-spacing: -0.065em !important;
}

.dashboard-heading span {
    background: linear-gradient(
        90deg,
        #78ddff,
        #a4bfff,
        #c6b4ff
    );

    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
}

.dashboard-description {
    max-width: 600px;
    color: #b9cce0 !important;
    font-size: 1.04rem;
    line-height: 1.8;
}

.hero-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.6rem;
    margin-top: 1.5rem;
}

.hero-tags span {
    padding: 0.5rem 0.8rem;

    border: 1px solid rgba(130, 200, 255, 0.18);
    border-radius: 999px;

    background: rgba(100, 190, 255, 0.07);

    color: #cceeff;
    font-size: 0.75rem;
    font-weight: 650;

    transition: all 0.2s ease;
}

.hero-tags span:hover {
    background: rgba(100, 190, 255, 0.12);
    border-color: rgba(130, 200, 255, 0.3);
}


/* Dashboard shield */

.hero-visual {
    position: relative;
    width: 280px;
    height: 280px;

    display: flex;
    align-items: center;
    justify-content: center;

    flex-shrink: 0;
}

.shield-glow {
    position: absolute;
    width: 190px;
    height: 190px;
    border-radius: 50%;

    background: radial-gradient(
        circle,
        rgba(90, 200, 255, 0.25),
        rgba(90, 120, 255, 0.10),
        transparent 70%
    );

    filter: blur(15px);
}

.shield-orbit {
    position: absolute;
    border: 1px solid rgba(125, 210, 255, 0.18);
    border-radius: 50%;
}

.orbit-one {
    width: 230px;
    height: 230px;
    transform: rotate(-25deg);
}

.orbit-two {
    width: 185px;
    height: 250px;
    transform: rotate(35deg);
}

.shield-core {
    position: relative;
    z-index: 2;

    width: 145px;
    height: 165px;

    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;

    border-radius: 30px;

    background: linear-gradient(
        145deg,
        rgba(116, 205, 255, 0.19),
        rgba(100, 125, 255, 0.10)
    );

    border: 1px solid rgba(160, 220, 255, 0.28);
    backdrop-filter: blur(20px);

    box-shadow:
        0 0 45px rgba(88, 190, 255, 0.12),
        inset 0 1px 0 rgba(255, 255, 255, 0.12);
}

.shield-icon {
    font-size: 3.5rem;
    margin-bottom: 0.4rem;
}

.shield-status {
    color: #a7c7e5;
    font-size: 0.65rem;
    font-weight: 800;
    letter-spacing: 0.15em;
}

.shield-status-value {
    color: #77e6c2;
    font-size: 0.9rem;
    font-weight: 800;
    letter-spacing: 0.08em;
    margin-top: 0.25rem;
}


/* Dashboard section heading */

.section-heading {
    margin: 1.8rem 0 1rem;
}

.section-heading h2 {
    font-size: 1.65rem !important;
    font-weight: 780 !important;
    letter-spacing: -0.045em !important;
    margin-top: 0.45rem !important;
}


/* Dashboard feature cards */

.dashboard-feature {
    min-height: 230px;
    padding: 1.4rem;

    border-radius: 23px;

    background: linear-gradient(
        145deg,
        rgba(255, 255, 255, 0.065),
        rgba(255, 255, 255, 0.018)
    );

    border: 1px solid rgba(148, 190, 225, 0.13);

    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);

    box-shadow:
        0 15px 35px rgba(0, 0, 0, 0.14),
        inset 0 1px 0 rgba(255, 255, 255, 0.04);

    transition:
        transform 0.22s ease,
        border-color 0.22s ease,
        background 0.22s ease,
        box-shadow 0.22s ease;
}

.dashboard-feature:hover {
    transform: translateY(-4px);
    border-color: rgba(104, 213, 255, 0.30);

    background: linear-gradient(
        145deg,
        rgba(255, 255, 255, 0.09),
        rgba(255, 255, 255, 0.03)
    );

    box-shadow:
        0 20px 45px rgba(0, 0, 0, 0.20),
        0 0 20px rgba(104, 213, 255, 0.035);
}

.feature-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 1.1rem;
}

.feature-symbol {
    width: 45px;
    height: 45px;

    display: flex;
    align-items: center;
    justify-content: center;

    border-radius: 14px;
    font-size: 1.5rem;
    font-weight: 800;
}

.feature-symbol.blue {
    color: #82ddff;
    background: rgba(70, 175, 255, 0.12);
    border: 1px solid rgba(70, 175, 255, 0.20);
}

.feature-symbol.purple {
    color: #c3a8ff;
    background: rgba(145, 110, 255, 0.12);
    border: 1px solid rgba(145, 110, 255, 0.20);
}

.feature-symbol.green {
    color: #83e8bd;
    background: rgba(70, 220, 160, 0.12);
    border: 1px solid rgba(70, 220, 160, 0.20);
}

.feature-label {
    color: #8099b4;
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.13em;
}

.dashboard-feature h3 {
    font-size: 1.18rem !important;
    font-weight: 750 !important;
    margin-bottom: 0.6rem !important;
}

.dashboard-feature p {
    color: #a9bdd3 !important;
    font-size: 0.88rem;
    line-height: 1.65;
    min-height: 65px;
}

.feature-bottom {
    margin-top: 0.9rem;
    padding-top: 0.75rem;
    border-top: 1px solid rgba(148, 190, 225, 0.09);
    color: #8da7c2;
    font-size: 0.75rem;
}

div[data-testid="stVerticalBlock"] div[data-testid="stButton"] {
    margin-top: -0.25rem;
}


/* Dashboard trust message */

.dashboard-trust {
    display: flex;
    align-items: center;
    gap: 1rem;

    padding: 1.2rem 1.4rem;

    border: 1px solid rgba(104, 213, 255, 0.13);
    border-radius: 20px;

    background: linear-gradient(
        110deg,
        rgba(104, 213, 255, 0.055),
        rgba(130, 130, 255, 0.035)
    );
}

.trust-icon {
    width: 43px;
    height: 43px;

    display: flex;
    align-items: center;
    justify-content: center;

    flex-shrink: 0;

    border-radius: 13px;
    background: rgba(104, 213, 255, 0.10);
    border: 1px solid rgba(104, 213, 255, 0.16);

    color: #82ddff;
    font-size: 1.4rem;
}

.trust-title {
    color: #eaf4ff;
    font-weight: 750;
    font-size: 0.95rem;
}

.trust-description {
    color: #a2b7cc;
    font-size: 0.82rem;
    line-height: 1.6;
    margin-top: 0.25rem;
}

.dashboard-footer {
    display: flex;
    justify-content: space-between;

    padding-top: 1rem;

    border-top: 1px solid rgba(148, 190, 225, 0.10);

    color: #718ba6;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.08em;
}


/* ==========================================================
   D3 — AI SCAM SCANNER
   ========================================================== */

/* Scanner heading */

.scanner-heading {
    margin-bottom: 1.5rem;
}

.scanner-heading h1 {
    font-size: clamp(2.2rem, 4vw, 3.1rem) !important;
    font-weight: 850 !important;
    letter-spacing: -0.055em !important;

    background: linear-gradient(
        110deg,
        #7dd3fc,
        #a5b4fc,
        #c4b5fd
    );

    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
}

.scanner-heading p {
    color: #9fb5ce;
    font-size: 1rem;
    line-height: 1.6;
}

.scanner-section-label {
    font-size: 0.72rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    font-weight: 800;
    color: var(--cyan);
    margin-bottom: 0.65rem;
}


/* Scanner panel header */

.scanner-panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;

    margin: 0.8rem 0 0.6rem;
    padding: 1.15rem 1.3rem;

    background: linear-gradient(
        145deg,
        rgba(255, 255, 255, 0.065),
        rgba(255, 255, 255, 0.025)
    );

    border: 1px solid var(--line);
    border-radius: 18px 18px 0 0;
}

.scanner-panel-title {
    color: #f0f6ff;
    font-size: 1.15rem;
    font-weight: 800;
}

.scanner-panel-subtitle {
    color: #93aac3;
    font-size: 0.86rem;
    margin-top: 0.25rem;
}

.scanner-badge {
    padding: 0.45rem 0.8rem;

    border: 1px solid rgba(91, 205, 255, 0.25);
    border-radius: 50px;

    background: rgba(50, 160, 220, 0.10);
    color: #78d8ff;

    font-size: 0.75rem;
    font-weight: 750;
    white-space: nowrap;
}


/* Privacy message */

.scanner-safety-note {
    padding: 0.85rem 1rem;

    border: 1px solid rgba(255, 190, 90, 0.15);
    background: rgba(255, 190, 90, 0.05);
    border-radius: 12px;

    color: #c7d5e7;
    font-size: 0.84rem;
    line-height: 1.6;

    margin-top: 0.65rem;
}


/* Risk assessment */

.risk-result-panel {
    background: linear-gradient(
        135deg,
        rgba(22, 49, 76, 0.88),
        rgba(28, 35, 67, 0.90)
    );

    border: 1px solid rgba(125, 180, 255, 0.20);
    border-radius: 22px;

    padding: 1.6rem;

    backdrop-filter: blur(18px);

    box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15);

    margin-bottom: 1rem;
}

.risk-result-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
    flex-wrap: wrap;
}

.risk-label {
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 0.15em;
    color: #93aac3;
}

.risk-level {
    font-size: clamp(1.8rem, 4vw, 2.5rem);
    font-weight: 900;
    letter-spacing: -0.04em;
    margin-top: 0.3rem;
}

.risk-score {
    font-size: 2.3rem;
    font-weight: 850;
    color: #f2f7ff;
}

.risk-score span {
    color: #8ca6c1;
    font-size: 1rem;
}

.risk-score-label {
    font-size: 0.68rem;
    color: #93aac3;
    letter-spacing: 0.12em;
    font-weight: 800;
}

.risk-summary {
    color: #d3e1f1;
    font-size: 1rem;
    line-height: 1.7;

    margin-top: 1.1rem;
    padding-top: 1rem;

    border-top: 1px solid rgba(255, 255, 255, 0.08);
}


/* Explainable indicators */

.indicator-card {
    background: rgba(19, 35, 54, 0.72);
    border: 1px solid rgba(128, 175, 220, 0.14);
    border-radius: 16px;

    padding: 1.2rem;

    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.10);

    transition:
        transform 0.2s ease,
        border-color 0.2s ease;
}

.indicator-card:hover {
    transform: translateY(-2px);
    border-color: rgba(94, 205, 255, 0.30);
}

.indicator-header {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 1rem;
}

.indicator-number {
    width: 36px;
    height: 36px;
    flex-shrink: 0;

    display: flex;
    align-items: center;
    justify-content: center;

    border-radius: 10px;

    color: #7dd3fc;
    background: rgba(56, 189, 248, 0.12);

    font-weight: 800;
    font-size: 0.8rem;
}

.indicator-title {
    color: #f0f6ff;
    font-weight: 800;
    font-size: 1.05rem;
}

.indicator-evidence,
.indicator-explanation {
    color: #b6c9df;
    line-height: 1.65;
    font-size: 0.9rem;
    overflow-wrap: anywhere;
}

.indicator-explanation {
    margin-top: 0.9rem;
    padding-top: 0.8rem;
    border-top: 1px solid rgba(255, 255, 255, 0.07);
}

.indicator-label {
    display: block;
    color: #75cfff;
    font-size: 0.67rem;
    letter-spacing: 0.13em;
    font-weight: 800;
    margin-bottom: 0.35rem;
}


/* Link findings */

.link-result-card {
    background: rgba(20, 36, 57, 0.75);
    border: 1px solid rgba(128, 175, 220, 0.15);
    border-radius: 15px;
    padding: 1.15rem;
    overflow-wrap: anywhere;
}

.link-domain {
    color: #f0f6ff;
    font-weight: 800;
    font-size: 1.05rem;
    margin-bottom: 0.5rem;
}


/* Recommendations */

.recommendation-card {
    display: flex;
    align-items: flex-start;
    gap: 0.7rem;

    background: rgba(37, 100, 90, 0.12);
    border: 1px solid rgba(94, 234, 212, 0.12);
    border-radius: 12px;

    padding: 0.9rem 1rem;
    margin-bottom: 0.6rem;

    color: #d2e9e5;
    line-height: 1.6;
}

.recommendation-icon {
    color: #65e6b4;
    font-weight: 900;
    flex-shrink: 0;
}


/* Disclaimer */

.scanner-disclaimer {
    padding: 1rem;

    background: rgba(100, 120, 160, 0.07);
    border: 1px solid rgba(140, 170, 220, 0.12);
    border-radius: 12px;

    color: #9fb5ce;
    font-size: 0.84rem;
    line-height: 1.6;
}


/* ==========================================================
   RESPONSIVE — TABLETS
   ========================================================== */

@media (max-width: 900px) {

    .block-container {
        padding-top: 1.5rem;
    }

    .dashboard-hero {
        padding: 2rem;
    }

    .hero-visual {
        width: 220px;
        height: 220px;
    }

    .orbit-one {
        width: 190px;
        height: 190px;
    }

    .orbit-two {
        width: 160px;
        height: 210px;
    }

    .shield-core {
        width: 125px;
        height: 145px;
    }

    .dashboard-feature {
        padding: 1.2rem;
    }
}


/* ==========================================================
   RESPONSIVE — MOBILE
   ========================================================== */

@media (max-width: 650px) {

    .block-container {
        padding: 1rem 0.8rem 2rem;
    }

    .dashboard-hero {
        flex-direction: column;
        align-items: flex-start;
        padding: 1.5rem;
        min-height: auto;
        border-radius: 23px;
    }

    .hero-left {
        width: 100%;
    }

    .hero-visual {
        align-self: center;
        width: 200px;
        height: 200px;
    }

    .dashboard-heading {
        font-size: 2.25rem !important;
        line-height: 1.12 !important;
    }

    .dashboard-description {
        font-size: 0.95rem;
        line-height: 1.7;
    }

    .hero-tags {
        gap: 0.4rem;
        margin-top: 1.1rem;
    }

    .hero-tags span {
        font-size: 0.68rem;
        padding: 0.4rem 0.65rem;
    }

    .section-heading {
        margin-top: 1.4rem;
    }

    .section-heading h2 {
        font-size: 1.4rem !important;
    }

    .dashboard-feature {
        min-height: auto;
        padding: 1.2rem;
        border-radius: 19px;
    }

    .dashboard-feature p {
        min-height: auto;
    }

    .dashboard-trust {
        padding: 1rem;
        align-items: flex-start;
    }

    .trust-description {
        font-size: 0.78rem;
    }

    .dashboard-footer {
        flex-direction: column;
        gap: 0.5rem;
    }

    .glass-card {
        padding: 1rem;
        border-radius: 18px;
    }

    .stButton > button {
        min-height: 2.7rem;
    }

    .scanner-panel-header {
        align-items: flex-start;
        flex-direction: column;
    }

    .risk-result-panel {
        padding: 1.2rem;
    }

    .risk-score {
        font-size: 2rem;
    }

    .indicator-card {
        padding: 1rem;
    }
}


/* ==========================================================
   ACCESSIBILITY — REDUCED MOTION
   ========================================================== */

@media (prefers-reduced-motion: reduce) {

    *,
    *::before,
    *::after {
        transition: none !important;
        animation: none !important;
        scroll-behavior: auto !important;
    }

}


/* ==========================================================
   FINAL POLISH
   ========================================================== */

::selection {
    background: rgba(104, 213, 255, 0.25);
    color: #ffffff;
}

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: rgba(7, 17, 31, 0.5);
}

::-webkit-scrollbar-thumb {
    background: rgba(104, 213, 255, 0.20);
    border-radius: 999px;
}

::-webkit-scrollbar-thumb:hover {
    background: rgba(104, 213, 255, 0.35);
}
"""


def inject_glass_theme():
    import streamlit as st

    st.markdown(
        f"<style>{GLASS_CSS}</style>",
        unsafe_allow_html=True
    )
