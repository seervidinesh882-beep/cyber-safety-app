GLASS_CSS = r"""/* CyberSaathi — glass design system */
:root {
  --bg: #07111f; --surface: rgba(16, 31, 51, .62); --surface-strong: rgba(18, 35, 57, .84);
  --line: rgba(148, 190, 225, .16); --text: #eaf4ff; --muted: #98abc1;
  --cyan: #68d5ff; --blue: #78a8ff; --mint: #69e0b6; --amber: #ffd27a; --rose: #ff8f9f;
}
.stApp { background: radial-gradient(ellipse at 12% 8%, rgba(42,116,170,.25), transparent 32%), radial-gradient(ellipse at 88% 15%, rgba(83,74,175,.20), transparent 28%), linear-gradient(145deg,#07111f 0%,#091827 52%,#0b1325 100%); color:var(--text); }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] { background: linear-gradient(180deg,rgba(9,21,37,.92),rgba(8,17,30,.82)); border-right:1px solid var(--line); }
[data-testid="stSidebar"] * { color:var(--text); }
.block-container { max-width: 1380px; padding-top: 2rem; padding-bottom: 3rem; }
h1,h2,h3 { color:var(--text)!important; letter-spacing:-.035em; }
p,li,label,.stMarkdown { color:var(--text); }
small,.muted { color:var(--muted)!important; }
.glass-card { background:linear-gradient(145deg,rgba(255,255,255,.075),rgba(255,255,255,.025)); border:1px solid var(--line); border-radius:22px; padding:1.15rem 1.25rem; backdrop-filter:blur(18px); -webkit-backdrop-filter:blur(18px); box-shadow:0 16px 42px rgba(0,0,0,.18), inset 0 1px 0 rgba(255,255,255,.07); }
.hero { position:relative; overflow:hidden; background:linear-gradient(120deg,rgba(22,75,111,.58),rgba(29,39,80,.46)); border:1px solid rgba(115,205,255,.23); border-radius:28px; padding:2rem; box-shadow:0 18px 60px rgba(0,0,0,.2); }
.hero:after { content:""; position:absolute; width:260px;height:260px;right:-80px;top:-110px;border-radius:50%;background:radial-gradient(circle,rgba(104,213,255,.25),transparent 70%);pointer-events:none; }
.eyebrow { text-transform:uppercase;letter-spacing:.16em;font-size:.72rem;font-weight:700;color:var(--cyan); }
.hero-title { font-size:clamp(1.8rem,4vw,3.15rem);font-weight:800;letter-spacing:-.055em;line-height:1.05;margin:.45rem 0 .7rem;color:#f4f9ff; }
.hero-copy { max-width:680px;color:#c0d1e4;font-size:1.02rem;line-height:1.6; }
.metric-card { min-height:130px; }
.metric-label { color:var(--muted);font-size:.82rem;font-weight:600; }
.metric-value { font-size:1.8rem;font-weight:800;letter-spacing:-.05em;margin:.3rem 0;color:#f3f8ff; }
.metric-note { color:#9db1c8;font-size:.8rem; }
.feature-icon { font-size:1.45rem; }
.card-title { font-weight:700;font-size:1.05rem;color:#f2f8ff;margin:.4rem 0; }
.card-copy { color:#a8bbd1;line-height:1.5;font-size:.9rem; }
.pill { display:inline-block;border:1px solid rgba(104,213,255,.25);background:rgba(104,213,255,.09);border-radius:999px;padding:.25rem .65rem;color:#bfeeff;font-size:.75rem;font-weight:650; }
div[data-testid="stMetric"] { background:var(--surface);border:1px solid var(--line);padding:1rem;border-radius:18px;backdrop-filter:blur(14px); }
div[data-testid="stMetric"] label { color:var(--muted)!important; }
.stButton>button { border-radius:13px;border:1px solid rgba(104,213,255,.26);background:linear-gradient(135deg,rgba(53,131,180,.42),rgba(57,74,138,.42));color:#eff9ff;font-weight:700;min-height:2.8rem;transition:all .18s ease; }
.stButton>button:hover { border-color:rgba(104,213,255,.55);background:linear-gradient(135deg,rgba(53,131,180,.62),rgba(57,74,138,.6));transform:translateY(-1px); }
.stTextArea textarea,.stTextInput input { background:rgba(6,16,29,.65)!important;border:1px solid var(--line)!important;border-radius:14px!important;color:var(--text)!important; }
div[data-baseweb="tab-list"] { gap:.4rem; }
button[data-baseweb="tab"] { background:rgba(255,255,255,.04);border:1px solid var(--line);border-radius:12px;color:var(--muted);padding:.6rem 1rem; }
button[data-baseweb="tab"][aria-selected="true"] { background:rgba(104,213,255,.12);border-color:rgba(104,213,255,.32);color:#eaf8ff; }
div[data-testid="stAlert"] { border-radius:16px;border:1px solid var(--line); }
hr { border-color:rgba(148,190,225,.14)!important; }
[data-testid="stProgressBar"] > div > div { background:linear-gradient(90deg,var(--cyan),var(--mint)); }
footer { visibility:hidden; }
@media (max-width:768px) { .block-container {padding:1rem .8rem 2rem;} .hero {padding:1.35rem;border-radius:22px;} .glass-card {padding:1rem;border-radius:18px;} }
/* ==========================================
   D2 — PREMIUM DASHBOARD
   ========================================== */

.dashboard-hero {
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 2rem;

    min-height: 330px;
    padding: 2.6rem 3rem;

    border-radius: 30px;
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
    gap: .6rem;

    margin-top: 1.5rem;
}

.hero-tags span {
    padding: .45rem .75rem;

    border: 1px solid rgba(130, 200, 255, .18);
    border-radius: 999px;

    background: rgba(100, 190, 255, .07);

    color: #cceeff;
    font-size: .75rem;
    font-weight: 600;
}

/* Hero visual */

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
        rgba(90, 200, 255, .25),
        rgba(90, 120, 255, .10),
        transparent 70%
    );

    filter: blur(15px);
}

.shield-orbit {
    position: absolute;

    border: 1px solid rgba(125, 210, 255, .18);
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
        rgba(116, 205, 255, .19),
        rgba(100, 125, 255, .10)
    );

    border: 1px solid rgba(160, 220, 255, .28);

    backdrop-filter: blur(20px);

    box-shadow:
        0 0 45px rgba(88, 190, 255, .12),
        inset 0 1px 0 rgba(255, 255, 255, .12);
}

.shield-icon {
    font-size: 3.5rem;
    margin-bottom: .4rem;
}

.shield-status {
    color: #a7c7e5;

    font-size: .65rem;
    font-weight: 800;

    letter-spacing: .15em;
}

.shield-status-value {
    color: #77e6c2;

    font-size: .9rem;
    font-weight: 800;

    letter-spacing: .08em;
    margin-top: .25rem;
}

/* Section heading */

.section-heading {
    margin: 1.6rem 0 1rem;
}

.section-heading h2 {
    font-size: 1.65rem !important;
    font-weight: 780 !important;
    letter-spacing: -.045em !important;

    margin-top: .45rem !important;
}

/* Feature cards */

.dashboard-feature {
    min-height: 220px;

    padding: 1.35rem;

    border-radius: 23px;

    background: linear-gradient(
        145deg,
        rgba(255, 255, 255, .065),
        rgba(255, 255, 255, .018)
    );

    border: 1px solid rgba(148, 190, 225, .13);

    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);

    box-shadow:
        0 15px 35px rgba(0, 0, 0, .14),
        inset 0 1px 0 rgba(255, 255, 255, .04);

    transition:
        transform .22s ease,
        border-color .22s ease,
        background .22s ease;
}

.dashboard-feature:hover {
    transform: translateY(-4px);

    border-color: rgba(104, 213, 255, .3);

    background: linear-gradient(
        145deg,
        rgba(255, 255, 255, .09),
        rgba(255, 255, 255, .03)
    );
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
    background: rgba(70, 175, 255, .12);
    border: 1px solid rgba(70, 175, 255, .2);
}

.feature-symbol.purple {
    color: #c3a8ff;
    background: rgba(145, 110, 255, .12);
    border: 1px solid rgba(145, 110, 255, .2);
}

.feature-symbol.green {
    color: #83e8bd;
    background: rgba(70, 220, 160, .12);
    border: 1px solid rgba(70, 220, 160, .2);
}

.feature-label {
    color: #8099b4;

    font-size: .68rem;
    font-weight: 800;

    letter-spacing: .13em;
}

.dashboard-feature h3 {
    font-size: 1.18rem !important;
    font-weight: 750 !important;

    margin-bottom: .6rem !important;
}

.dashboard-feature p {
    color: #a9bdd3 !important;

    font-size: .88rem;
    line-height: 1.65;

    min-height: 65px;
}

.feature-bottom {
    margin-top: .9rem;
    padding-top: .75rem;

    border-top: 1px solid rgba(148, 190, 225, .09);

    color: #8da7c2;
    font-size: .75rem;
}

/* Dashboard action buttons */

div[data-testid="stVerticalBlock"] div[data-testid="stButton"] {
    margin-top: -.25rem;
}

.dashboard-trust {
    display: flex;
    align-items: center;
    gap: 1rem;

    padding: 1.2rem 1.4rem;

    border: 1px solid rgba(104, 213, 255, .13);
    border-radius: 20px;

    background: linear-gradient(
        110deg,
        rgba(104, 213, 255, .055),
        rgba(130, 130, 255, .035)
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

    background: rgba(104, 213, 255, .10);
    border: 1px solid rgba(104, 213, 255, .16);

    color: #82ddff;
    font-size: 1.4rem;
}

.trust-title {
    color: #eaf4ff;
    font-weight: 750;
    font-size: .95rem;
}

.trust-description {
    color: #a2b7cc;

    font-size: .82rem;
    line-height: 1.5;

    margin-top: .25rem;
}

.dashboard-footer {
    display: flex;
    justify-content: space-between;

    padding-top: 1rem;

    border-top: 1px solid rgba(148, 190, 225, .1);

    color: #718ba6;

    font-size: .72rem;
    font-weight: 700;

    letter-spacing: .08em;
}

/* Responsive dashboard */

@media(max-width: 900px) {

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
}

@media(max-width: 650px) {

    .dashboard-hero {
        flex-direction: column;
        align-items: flex-start;

        padding: 1.5rem;

        min-height: auto;
    }

    .hero-visual {
        align-self: center;

        width: 200px;
        height: 200px;
    }

    .dashboard-heading {
        font-size: 2.25rem !important;
    }

    .hero-tags {
        gap: .4rem;
    }

    .hero-tags span {
        font-size: .68rem;
    }

    .dashboard-feature {
        min-height: auto;
    }

    .dashboard-feature p {
        min-height: auto;
    }

    .dashboard-footer {
        flex-direction: column;
        gap: .5rem;
    }
}"""

def inject_glass_theme():
    import streamlit as st
    st.markdown(f"<style>{GLASS_CSS}</style>", unsafe_allow_html=True)
