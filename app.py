import html
import streamlit as st
from src.ui.glass_theme import inject_glass_theme
from src.modules.risk_analyzer import RiskAnalyzer
from src.modules.awareness import render_awareness_tab
from src.modules.incident_helper import render_incident_tab

st.set_page_config(page_title="CyberSaathi | Digital Safety", page_icon="🛡️", layout="wide")
inject_glass_theme()
PAGES=["Home","AI Scam Scanner","Cyber Academy","Emergency Help"]
if "navigation" not in st.session_state: st.session_state.navigation="Home"

with st.sidebar:
    st.markdown("""<div style="padding:1.1rem .35rem 1.3rem"><div style="font-size:2rem">🛡️</div><div style="font-size:1.35rem;font-weight:800">CyberSaathi</div><div style="font-size:.78rem;color:#93aac3">Digital safety companion</div></div>""",unsafe_allow_html=True)
    selected=st.radio("NAVIGATION",PAGES,key="navigation",label_visibility="collapsed")
    st.markdown("---")
    st.markdown('<span class="pill">PROTECT · DETECT · LEARN</span>',unsafe_allow_html=True)
    st.caption("A student-built digital safety project")

def card(title,copy,icon):
    st.markdown(f'<div class="glass-card"><div style="font-size:1.45rem">{icon}</div><div class="card-title">{title}</div><div class="card-copy">{copy}</div></div>',unsafe_allow_html=True)

if selected == "Home":

    st.markdown(
        '<div class="dashboard-hero">'
        '<div class="hero-left">'
        '<div class="eyebrow">DIGITAL SAFETY INTELLIGENCE</div>'
        '<h1 class="dashboard-heading">Your digital world.<br><span>Your safety, simplified.</span></h1>'
        '<p class="dashboard-description">Detect suspicious messages, understand digital threats, and take confident action with your personal safety companion.</p>'
        '<div class="hero-tags">'
        '<span>✦ AI-powered analysis</span>'
        '<span>✦ Learn to recognize scams</span>'
        '<span>✦ Guided protection</span>'
        '</div></div>'
        '<div class="hero-visual">'
        '<div class="shield-glow"></div>'
        '<div class="shield-orbit orbit-one"></div>'
        '<div class="shield-orbit orbit-two"></div>'
        '<div class="shield-core">'
        '<div class="shield-icon">🛡️</div>'
        '<div class="shield-status">PROTECTION</div>'
        '<div class="shield-status-value">ACTIVE</div>'
        '</div></div></div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        '<div class="section-heading">'
        '<div class="eyebrow">YOUR SAFETY TOOLKIT</div>'
        '<h2>Everything you need to stay alert.</h2>'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        st.markdown(
            '<div class="dashboard-feature">'
            '<div class="feature-top">'
            '<div class="feature-symbol blue">⌕</div>'
            '<span class="feature-label">DETECT</span>'
            '</div>'
            '<h3>AI Scam Scanner</h3>'
            '<p>Analyze suspicious messages and discover the warning signs hidden in them.</p>'
            '<div class="feature-bottom">Message intelligence</div>'
            '</div>',
            unsafe_allow_html=True
        )

        if st.button("Scan a message →", use_container_width=True, key="d2_scan"):
            st.session_state.navigation = "AI Scam Scanner"
            st.rerun()

    with col2:
        st.markdown(
            '<div class="dashboard-feature">'
            '<div class="feature-top">'
            '<div class="feature-symbol purple">✦</div>'
            '<span class="feature-label">LEARN</span>'
            '</div>'
            '<h3>Cyber Academy</h3>'
            '<p>Build awareness through real-world scam examples, interactive quizzes and practical learning.</p>'
            '<div class="feature-bottom">Knowledge & awareness</div>'
            '</div>',
            unsafe_allow_html=True
        )

        if st.button("Explore academy →", use_container_width=True, key="d2_academy"):
            st.session_state.navigation = "Cyber Academy"
            st.rerun()

    with col3:
        st.markdown(
            '<div class="dashboard-feature">'
            '<div class="feature-top">'
            '<div class="feature-symbol green">↗</div>'
            '<span class="feature-label">RESPOND</span>'
            '</div>'
            '<h3>Emergency Help</h3>'
            '<p>Get clear next steps, evidence guidance and official reporting information.</p>'
            '<div class="feature-bottom">Guided incident support</div>'
            '</div>',
            unsafe_allow_html=True
        )

        if st.button("Get guidance →", use_container_width=True, key="d2_emergency"):
            st.session_state.navigation = "Emergency Help"
            st.rerun()

    st.write("")

    st.markdown(
        '<div class="dashboard-trust">'
        '<div class="trust-icon">✧</div>'
        '<div>'
        '<div class="trust-title">Think before you trust.</div>'
        '<div class="trust-description">Unexpected messages, urgent requests and unfamiliar links deserve a second look. Verify through official channels.</div>'
        '</div></div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        '<div class="dashboard-footer">'
        '<span>CYBERSAATHI</span>'
        '<span>Protect · Detect · Learn</span>'
        '</div>',
        unsafe_allow_html=True
    )
elif selected=="AI Scam Scanner":
    st.markdown('<div class="eyebrow">ANALYZE · UNDERSTAND · VERIFY</div>',unsafe_allow_html=True)
    st.title("AI Scam Scanner")
    st.markdown('<div class="card-copy">Paste a message or suspicious text. Review indicators and safer next steps.</div>',unsafe_allow_html=True)
    text=st.text_area("Message to analyze",height=170,placeholder="Paste suspicious SMS, WhatsApp message, email or text…")
    a,b=st.columns([1,4])
    with a: clicked=st.button("Analyze message",type="primary",use_container_width=True)
    with b: st.caption("Avoid entering passwords, OTPs, PINs or sensitive personal information.")
    if clicked:
        if not text.strip(): st.warning("Please paste some text to analyze.")
        else:
            with st.spinner("Reviewing warning signs…"): result=RiskAnalyzer().evaluate_text(text)
            level=result.get("risk_level","UNKNOWN"); score=result.get("risk_score",result.get("composite_score",0))
            accent={"HIGH":"#ff8f9f","SUSPICIOUS":"#ffd27a","CAUTION":"#ffd27a","LOW":"#69e0b6"}.get(level,"#98abc1")
            summary=html.escape(str(result.get("summary","")))
            st.markdown(f'<div class="glass-card"><div class="eyebrow">RISK INDICATOR</div><div style="font-size:2rem;font-weight:850;color:{accent};margin:.4rem 0">{html.escape(str(level))}</div><div style="font-size:1.4rem;font-weight:750">{html.escape(str(score))} / 100</div><div class="card-copy">{summary}</div></div>',unsafe_allow_html=True)
            st.progress(min(max(float(score)/100,0),1))
            st.markdown("### What triggered the warning?")
            indicators=result.get("indicators",[])
            if indicators:
                for ind in indicators:
                    title=html.escape(str(ind.get("title","Warning sign"))); evidence=html.escape(str(ind.get("evidence","Not available"))); explanation=html.escape(str(ind.get("explanation","")))
                    st.markdown(f'<div class="glass-card"><div class="card-title">{title}</div><div class="card-copy"><b>Evidence:</b> {evidence}<br><b>Why it matters:</b> {explanation}</div></div>',unsafe_allow_html=True);st.write("")
            else: st.info("No prominent warning signs were identified. This does not guarantee the message is safe.")
            if result.get("url_findings"):
                st.markdown("### Link checks")
                for f in result["url_findings"]:
                    domain=html.escape(str(f.get("domain","Link"))); reasons="<br>".join(html.escape(str(x)) for x in f.get("reasons",[]))
                    status="Potentially suspicious" if f.get("is_suspicious") else "No obvious structural red flags"
                    st.markdown(f'<div class="glass-card"><div class="card-title">{domain}</div><div class="card-copy">{status}<br>{reasons}</div></div>',unsafe_allow_html=True)
            st.markdown("### Safer next steps")
            for rec in result.get("recommendations",[]): st.markdown(f"- {rec}")
            st.caption(result.get("disclaimer","Automated indicators are not proof. Verify independently."))

elif selected=="Cyber Academy":
    st.markdown('<div class="eyebrow">LEARN · PRACTISE · BUILD CONFIDENCE</div>',unsafe_allow_html=True);st.title("Cyber Academy");render_awareness_tab()
else:
    st.markdown('<div class="eyebrow">PAUSE · PROTECT · REPORT</div>',unsafe_allow_html=True);st.title("Emergency Help");render_incident_tab()
