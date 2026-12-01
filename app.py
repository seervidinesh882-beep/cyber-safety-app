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
if "scanner_input" not in st.session_state:
    st.session_state.scanner_input = ""

if "scanner_result" not in st.session_state:
    st.session_state.scanner_result = None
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
elif selected == "AI Scam Scanner":

    st.markdown(
        '<div class="eyebrow">SECURITY INTELLIGENCE · ANALYZE · VERIFY</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="scanner-heading">'
        '<h1>AI Scam Scanner</h1>'
        '<p>One message. A clearer understanding. A safer decision.</p>'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    # Sample messages
    st.markdown(
        '<div class="scanner-section-label">TRY A SAMPLE MESSAGE</div>',
        unsafe_allow_html=True
    )

    sample_messages = {
        "Bank KYC alert": (
            "Dear customer, your bank KYC has expired. "
            "Update immediately to avoid account suspension. "
            "Click this unfamiliar link to verify your details."
        ),
        "Job offer": (
            "Congratulations! You have been selected for a work-from-home job. "
            "Earn high daily income. Pay a registration fee to start immediately."
        ),
        "Electricity alert": (
            "Your electricity connection will be disconnected tonight "
            "due to pending payment. Call this personal number immediately."
        ),
        "Normal message": (
            "Hi, our college project meeting is scheduled for tomorrow at 10 AM. "
            "Please bring your laptop."
        )
    }

    sample_cols = st.columns(4)

    for i, (sample_name, sample_text) in enumerate(sample_messages.items()):
        with sample_cols[i]:
            if st.button(
                sample_name,
                use_container_width=True,
                key=f"sample_{i}"
            ):
                st.session_state.scanner_input = sample_text
                st.session_state.scanner_result = None
                st.rerun()

    st.write("")

    # Main scanner glass panel
    st.markdown(
        '<div class="scanner-panel-header">'
        '<div>'
        '<div class="scanner-panel-title">Message intelligence</div>'
        '<div class="scanner-panel-subtitle">'
        'Inspect suspicious messages, emails, SMS or other text'
        '</div>'
        '</div>'
        '<div class="scanner-badge">✦ AI ANALYSIS</div>'
        '</div>',
        unsafe_allow_html=True
    )

    text = st.text_area(
        "Message to analyze",
        key="scanner_input",
        height=220,
        placeholder=(
            "Paste the message here...\n\n"
            "Example: Your bank account will be blocked. "
            "Click this link immediately to update your KYC."
        ),
        label_visibility="collapsed"
    )

    character_count = len(text)

    st.caption(f"{character_count:,} characters")

    st.markdown(
        '<div class="scanner-safety-note">'
        '🛡️ <b>Privacy reminder:</b> Never paste passwords, OTPs, '
        'PINs or highly sensitive personal information.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("</div>", unsafe_allow_html=True)

    st.write("")

    analyze_col, clear_col, info_col = st.columns([1.3, 0.8, 2])

    with analyze_col:
        clicked = st.button(
            "✦ Analyze message",
            type="primary",
            use_container_width=True,
            key="scanner_analyze"
        )

    with clear_col:
        clear_clicked = st.button(
            "Clear",
            use_container_width=True,
            key="scanner_clear"
        )

    with info_col:
        st.caption(
            "Analysis identifies warning signs. "
            "It cannot guarantee whether a message is genuine."
        )

    if clear_clicked:
        st.session_state.scanner_input = ""
        st.session_state.scanner_result = None
        st.rerun()

    # Run analysis
    if clicked:

        if not text.strip():
            st.warning("Please enter a message before starting the analysis.")

        else:

            try:
                with st.spinner("Examining message patterns and warning signs..."):

                    result = RiskAnalyzer().evaluate_text(text)

                st.session_state.scanner_result = result

            except Exception as e:

                st.error(
                    "We couldn't complete the analysis. "
                    "Please try again."
                )

                st.exception(e)

    # Display saved results
    result = st.session_state.get("scanner_result")

    if result:

        st.write("")
        st.markdown("---")
        st.markdown(
            '<div class="eyebrow">ANALYSIS COMPLETE</div>',
            unsafe_allow_html=True
        )

        st.markdown("## Security assessment")

        level = str(result.get("risk_level", "UNKNOWN")).upper()

        score = result.get(
            "risk_score",
            result.get("composite_score", 0)
        )

        try:
            score = float(score)
        except (ValueError, TypeError):
            score = 0

        score = max(0, min(100, score))

        risk_colors = {
            "HIGH": "#FF7188",
            "SUSPICIOUS": "#FFB86B",
            "CAUTION": "#FFD166",
            "LOW": "#65E6B4",
            "UNKNOWN": "#9CB4CD"
        }

        risk_color = risk_colors.get(level, "#9CB4CD")

        summary = html.escape(
            str(result.get("summary", "No summary available."))
        )

        # Main result panel
        st.markdown(
            f'<div class="risk-result-panel">'
            f'<div class="risk-result-top">'
            f'<div>'
            f'<div class="risk-label">DETECTED RISK LEVEL</div>'
            f'<div class="risk-level" style="color:{risk_color}">'
            f'{html.escape(level)}'
            f'</div>'
            f'</div>'
            f'<div class="risk-score-container">'
            f'<div class="risk-score">{score:.0f}'
            f'<span>/100</span></div>'
            f'<div class="risk-score-label">RISK INDICATOR SCORE</div>'
            f'</div>'
            f'</div>'
            f'<div class="risk-summary">{summary}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

        st.progress(score / 100)

        st.caption(
            "The score represents detected indicators, "
            "not a guaranteed probability of fraud."
        )

        st.write("")

        # Indicators
        st.markdown(
            '<div class="eyebrow">EXPLAINABLE INTELLIGENCE</div>',
            unsafe_allow_html=True
        )

        st.markdown("### What triggered the assessment?")

        indicators = result.get("indicators", [])

        if indicators:

            for i, ind in enumerate(indicators):

                title = html.escape(
                    str(ind.get("title", "Warning indicator"))
                )

                evidence = html.escape(
                    str(ind.get("evidence", "Not available"))
                )

                explanation = html.escape(
                    str(ind.get("explanation", ""))
                )

                st.markdown(
                    f'<div class="indicator-card">'
                    f'<div class="indicator-header">'
                    f'<div class="indicator-number">{i + 1:02}</div>'
                    f'<div class="indicator-title">{title}</div>'
                    f'</div>'
                    f'<div class="indicator-evidence">'
                    f'<span class="indicator-label">MESSAGE EVIDENCE</span>'
                    f'<div>{evidence}</div>'
                    f'</div>'
                    f'<div class="indicator-explanation">'
                    f'<span class="indicator-label">WHY IT MATTERS</span>'
                    f'<div>{explanation}</div>'
                    f'</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )

                st.write("")

        else:

            st.info(
                "No prominent warning indicators were identified. "
                "However, the absence of indicators does not prove "
                "that a message is safe."
            )

        # URL findings
        url_findings = result.get("url_findings", [])

        if url_findings:

            st.markdown("---")
            st.markdown("### 🔗 Link intelligence")

            for finding in url_findings:

                domain = html.escape(
                    str(finding.get("domain", "Unknown link"))
                )

                reasons = finding.get("reasons", [])

                reasons_html = "<br>".join(
                    html.escape(str(reason))
                    for reason in reasons
                )

                suspicious = finding.get("is_suspicious", False)

                status = (
                    "⚠ Potentially suspicious"
                    if suspicious
                    else "✓ No obvious structural red flags"
                )

                status_color = (
                    "#FFB86B"
                    if suspicious
                    else "#65E6B4"
                )

                st.markdown(
                    f'<div class="link-result-card">'
                    f'<div class="link-domain">{domain}</div>'
                    f'<div style="color:{status_color};font-weight:700">'
                    f'{status}'
                    f'</div>'
                    f'<div class="card-copy">{reasons_html}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )

                st.write("")

        # Recommendations
        st.markdown("---")

        st.markdown(
            '<div class="eyebrow">YOUR NEXT MOVE</div>',
            unsafe_allow_html=True
        )

        st.markdown("### Recommended safety actions")

        recommendations = result.get("recommendations", [])

        if recommendations:

            for recommendation in recommendations:

                st.markdown(
                    f'<div class="recommendation-card">'
                    f'<span class="recommendation-icon">✓</span>'
                    f'<span>{html.escape(str(recommendation))}</span>'
                    f'</div>',
                    unsafe_allow_html=True
                )

        else:

            st.info(
                "Verify unexpected requests independently "
                "before sharing information or making payments."
            )

        # Disclaimer
        disclaimer = result.get(
            "disclaimer",
            "Automated indicators are not proof. Verify independently."
        )

        st.write("")

        st.markdown(
            f'<div class="scanner-disclaimer">'
            f'🛡️ {html.escape(str(disclaimer))}'
            f'</div>',
            unsafe_allow_html=True
        )
elif selected=="Cyber Academy":
    st.markdown('<div class="eyebrow">LEARN · PRACTISE · BUILD CONFIDENCE</div>',unsafe_allow_html=True);st.title("Cyber Academy");render_awareness_tab()
else:
    st.markdown('<div class="eyebrow">PAUSE · PROTECT · REPORT</div>',unsafe_allow_html=True);st.title("Emergency Help");render_incident_tab()
