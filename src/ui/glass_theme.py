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
"""

def inject_glass_theme():
    import streamlit as st
    st.markdown(f"<style>{GLASS_CSS}</style>", unsafe_allow_html=True)
