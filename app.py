import html
import re

import streamlit as st

from src.modules.risk_analyzer import RiskAnalyzer
from src.ui.glass_theme import inject_glass_theme
from src.modules.awareness import render_awareness_tab
from src.modules.incident_helper import render_incident_tab


st.set_page_config(
    page_title="CyberSaathi | Digital Safety",
    page_icon="🛡️",
    layout="wide",
)
inject_glass_theme()

PAGES = ["Home", "AI Scam Scanner", "Cyber Academy", "Emergency Help"]

INDICATOR_EXPLANATIONS = {
    "urgency": (
        "Artificial deadlines, warnings or threats can pressure people into "
        "acting before they independently verify a request."
    ),
    "financial_lure": (
        "Unrealistic rewards, guaranteed income or advance-fee requests are "
        "commonly used to attract victims."
    ),
    "sensitive_info": (
        "Never disclose OTPs, UPI PINs, passwords, CVVs or identity details "
        "to an unverified person or through an unexpected message."
    ),
    "suspicious_action": (
        "Requests to install unfamiliar apps, grant remote access, pay fees "
        "or approve unexpected payment requests need independent verification."
    ),
    "impersonation": (
        "A message may mention a real bank or authority without actually "
        "coming from that organization. Verify through its official channel."
    ),
    "suspicious_link": (
        "The URL inspector found structural warning signs. Do not open the "
        "link; visit the organization's official app or website independently."
    ),
    "link_present": (
        "An external link is present. Its presence alone does not prove fraud; "
        "verify the destination before opening it."
    ),
}


@st.cache_resource
def get_analyzer():
    """Load model assets once per Streamlit process."""
    return RiskAnalyzer()


def _sentence_for_term(message: str, term: str) -> str | None:
    """Find the original message sentence containing a detected term."""
    term = term.strip()
    if not term:
        return None

    match = re.search(re.escape(term), message, flags=re.IGNORECASE)
    if not match:
        return None

    left_candidates = [message.rfind(mark, 0, match.start()) for mark in ".!?\n"]
    start = max(left_candidates) + 1
    right_candidates = [message.find(mark, match.end()) for mark in ".!?\n"]
    right_candidates = [pos for pos in right_candidates if pos >= 0]
    end = min(right_candidates) + 1 if right_candidates else len(message)
    excerpt = message[start:end].strip()
    return excerpt or None


def display_evidence(message: str, evidence: str) -> str:
    """Render sentence context from the original message without editing the analyzer."""
    evidence = str(evidence or "").strip()
    if not evidence:
        return "Detection evidence was not supplied by the analyzer."

    direct = _sentence_for_term(message, evidence)
    if direct:
        return direct

    # Jayanth's locked heuristics report comma-separated matching terms.
    terms = [part.strip() for part in evidence.split(",") if part.strip()]
    matches = []
    for term in terms:
        match = re.search(re.escape(term), message, flags=re.IGNORECASE)
        if match:
            matches.append((match.start(), term))
    if matches:
        _, earliest_term = min(matches, key=lambda item: item[0])
        excerpt = _sentence_for_term(message, earliest_term)
        if excerpt:
            return excerpt

    # Obfuscated text may have been normalized before matching. Do not invent
    # a sentence that cannot be located in the original user input.
    return f"Detected pattern(s): {evidence}"


def url_status(finding: dict) -> tuple[str, str]:
    """Translate Jayanth's URL schema and the older UI schema for display."""
    risk = str(finding.get("risk", "")).lower()
    is_official = finding.get("is_official") is True
    is_suspicious = finding.get("is_suspicious") is True

    if risk == "high" or is_suspicious:
        return "⚠ Potentially suspicious / high-risk link", "#FFB86B"
    if is_official or risk == "low":
        return "✓ Official domain identified by the URL inspector", "#65E6B4"
    if risk == "neutral":
        return "○ General unverified link — evaluated with message context", "#FFD166"
    return "○ Link detected — verify the destination independently", "#9CB4CD"


def risk_color(level: str) -> str:
    return {
        "HIGH": "#FF7188",
        "SUSPICIOUS": "#FFB86B",
        "CAUTION": "#FFD166",
        "LOW": "#65E6B4",
    }.get(level, "#9CB4CD")


def navigate_to(page: str) -> None:
    """Update the sidebar radio before Streamlit instantiates it on rerun."""
    if page not in PAGES:
        raise ValueError(f"Unknown page: {page}")
    st.session_state.navigation = page


def clear_scanner() -> None:
    """Clear scanner fields from the button callback, before widgets rerun."""
    st.session_state.scanner_input = ""
    st.session_state.scanner_result = None


if "navigation" not in st.session_state:
    st.session_state.navigation = "Home"
if "scanner_input" not in st.session_state:
    st.session_state.scanner_input = ""
if "scanner_result" not in st.session_state:
    st.session_state.scanner_result = None

with st.sidebar:
    st.markdown(
        """<div style="padding:1.1rem .35rem 1.3rem">
        <div style="font-size:2rem">🛡️</div>
        <div style="font-size:1.35rem;font-weight:800">CyberSaathi</div>
        <div style="font-size:.78rem;color:#93aac3">Digital safety companion</div>
        </div>""",
        unsafe_allow_html=True,
    )
    selected = st.radio(
        "NAVIGATION", PAGES, key="navigation", label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown('<span class="pill">PROTECT · DETECT · LEARN</span>', unsafe_allow_html=True)
    st.caption("A student-built digital safety project")


if selected == "Home":
    st.markdown(
        '<div class="dashboard-hero">'
        '<div class="hero-left">'
        '<div class="eyebrow">DIGITAL SAFETY INTELLIGENCE</div>'
        '<h1 class="dashboard-heading">Your digital world.<br><span>Your safety, simplified.</span></h1>'
        '<p class="dashboard-description">Detect suspicious messages, understand digital threats, and take confident action with your personal safety companion.</p>'
        '<div class="hero-tags"><span>✦ AI-powered analysis</span>'
        '<span>✦ Learn to recognize scams</span><span>✦ Guided protection</span>'
        '</div></div><div class="hero-visual"><div class="shield-glow"></div>'
        '<div class="shield-orbit orbit-one"></div><div class="shield-orbit orbit-two"></div>'
        '<div class="shield-core"><div class="shield-icon">🛡️</div>'
        '<div class="shield-status">PROTECTION</div><div class="shield-status-value">ACTIVE</div>'
        '</div></div></div>',
        unsafe_allow_html=True,
    )
    st.write("")
    st.markdown(
        '<div class="section-heading"><div class="eyebrow">YOUR SAFETY TOOLKIT</div>'
        '<h2>Everything you need to stay alert.</h2></div>',
        unsafe_allow_html=True,
    )
    col1, col2, col3 = st.columns(3, gap="medium")
    with col1:
        st.markdown(
            '<div class="dashboard-feature"><div class="feature-top">'
            '<div class="feature-symbol blue">⌕</div><span class="feature-label">DETECT</span>'
            '</div><h3>AI Scam Scanner</h3>'
            '<p>Analyze suspicious messages and discover the warning signs hidden in them.</p>'
            '<div class="feature-bottom">Message intelligence</div></div>',
            unsafe_allow_html=True,
        )
        st.button(
            "Scan a message →",
            use_container_width=True,
            key="d2_scan",
            on_click=navigate_to,
            args=("AI Scam Scanner",),
        )
    with col2:
        st.markdown(
            '<div class="dashboard-feature"><div class="feature-top">'
            '<div class="feature-symbol purple">✦</div><span class="feature-label">LEARN</span>'
            '</div><h3>Cyber Academy</h3>'
            '<p>Build awareness through real-world scam examples, interactive quizzes and practical learning.</p>'
            '<div class="feature-bottom">Knowledge & awareness</div></div>',
            unsafe_allow_html=True,
        )
        st.button(
            "Explore academy →",
            use_container_width=True,
            key="d2_academy",
            on_click=navigate_to,
            args=("Cyber Academy",),
        )
    with col3:
        st.markdown(
            '<div class="dashboard-feature"><div class="feature-top">'
            '<div class="feature-symbol green">↗</div><span class="feature-label">RESPOND</span>'
            '</div><h3>Emergency Help</h3>'
            '<p>Get clear next steps, evidence guidance and official reporting information.</p>'
            '<div class="feature-bottom">Guided incident support</div></div>',
            unsafe_allow_html=True,
        )
        st.button(
            "Get guidance →",
            use_container_width=True,
            key="d2_emergency",
            on_click=navigate_to,
            args=("Emergency Help",),
        )
    st.write("")
    st.markdown(
        '<div class="dashboard-trust"><div class="trust-icon">✧</div><div>'
        '<div class="trust-title">Think before you trust.</div>'
        '<div class="trust-description">Unexpected messages, urgent requests and unfamiliar links deserve a second look. Verify through official channels.</div>'
        '</div></div>',
        unsafe_allow_html=True,
    )
    st.write("")
    st.markdown(
        '<div class="dashboard-footer"><span>CYBERSAATHI</span>'
        '<span>Protect · Detect · Learn</span></div>',
        unsafe_allow_html=True,
    )

elif selected == "AI Scam Scanner":
    st.markdown('<div class="eyebrow">SECURITY INTELLIGENCE · ANALYZE · VERIFY</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="scanner-heading"><h1>AI Scam Scanner</h1>'
        '<p>One message. A clearer understanding. A safer decision.</p></div>',
        unsafe_allow_html=True,
    )
    st.write("")
    st.markdown('<div class="scanner-section-label">TRY A SAMPLE MESSAGE</div>', unsafe_allow_html=True)

    sample_messages = {
        "Bank KYC alert": (
            "URGENT: Your SBI account will be blocked within 24 hours. "
            "Update KYC with OTP immediately at http://sbi-kyc-verify.xyz"
        ),
        "Job offer": (
            "Congratulations! Work from home and earn Rs 5000 daily. "
            "Pay a registration fee to start immediately."
        ),
        "Electricity alert": (
            "Your electricity connection will be disconnected tonight due to pending payment. "
            "Call this personal number immediately."
        ),
        "Normal message": (
            "Hi, our college project meeting is scheduled for tomorrow at 10 AM. "
            "Please bring your laptop."
        ),
        "Legitimate OTP": (
            "482910 is your One Time Password (OTP) for HDFC Bank NetBanking login. "
            "Do not share it with anyone."
        ),
        "Official bank link": (
            "Dear Customer, view your monthly e-statement at https://sbi.bank.in/statements"
        ),
    }
    sample_cols = st.columns(3)
    for index, (sample_name, sample_text) in enumerate(sample_messages.items()):
        with sample_cols[index % 3]:
            if st.button(sample_name, use_container_width=True, key=f"sample_{index}"):
                st.session_state.scanner_input = sample_text
                st.session_state.scanner_result = None
                st.rerun()

    st.write("")
    st.markdown(
        '<div class="scanner-panel-header"><div>'
        '<div class="scanner-panel-title">Message intelligence</div>'
        '<div class="scanner-panel-subtitle">Inspect suspicious messages, emails, SMS or other text</div>'
        '</div><div class="scanner-badge">✦ AI ANALYSIS</div></div>',
        unsafe_allow_html=True,
    )
    text = st.text_area(
        "Message to analyze",
        key="scanner_input",
        height=220,
        placeholder="Paste the message here...",
        label_visibility="collapsed",
    )
    st.caption(f"{len(text):,} characters")
    st.markdown(
        '<div class="scanner-safety-note">🛡️ <b>Privacy reminder:</b> Never paste passwords, OTPs, PINs or highly sensitive personal information.</div>',
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)
    st.write("")
    analyze_col, clear_col, info_col = st.columns([1.3, 0.8, 2])
    with analyze_col:
        clicked = st.button("✦ Analyze message", type="primary", use_container_width=True, key="scanner_analyze")
    with clear_col:
        st.button(
            "Clear",
            use_container_width=True,
            key="scanner_clear",
            on_click=clear_scanner,
        )
    with info_col:
        st.caption("Analysis identifies warning signs. It cannot guarantee whether a message is genuine.")

    if clicked:
        if not text.strip():
            st.warning("Please enter a message before starting the analysis.")
        else:
            try:
                with st.spinner("Examining message patterns and warning signs..."):
                    result = get_analyzer().evaluate_text(text)
                st.session_state.scanner_result = result
            except Exception as error:
                st.error("We couldn't complete the analysis. Please try again.")
                st.exception(error)

    result = st.session_state.get("scanner_result")
    if result:
        st.write("")
        st.markdown("---")
        st.markdown('<div class="eyebrow">ANALYSIS COMPLETE</div>', unsafe_allow_html=True)
        st.markdown("## Security assessment")

        level = str(result.get("risk_level", "UNKNOWN")).upper()
        try:
            score = float(result.get("risk_score", result.get("composite_score", 0)))
        except (TypeError, ValueError):
            score = 0.0
        score = max(0.0, min(100.0, score))
        color = risk_color(level)
        summary = html.escape(str(result.get("summary", "No summary available.")))
        st.markdown(
            f'<div class="risk-result-panel"><div class="risk-result-top"><div>'
            f'<div class="risk-label">DETECTED RISK LEVEL</div>'
            f'<div class="risk-level" style="color:{color}">{html.escape(level)}</div>'
            f'</div><div class="risk-score-container"><div class="risk-score">{score:.0f}'
            f'<span>/100</span></div><div class="risk-score-label">RISK INDICATOR SCORE</div>'
            f'</div></div><div class="risk-summary">{summary}</div></div>',
            unsafe_allow_html=True,
        )
        st.progress(score / 100)
        st.caption("Risk bands: LOW 0–19 · CAUTION 20–44 · SUSPICIOUS 45–69 · HIGH 70–100. This is an indicator score, not a probability of fraud.")
        st.write("")
        st.markdown('<div class="eyebrow">EXPLAINABLE INTELLIGENCE</div>', unsafe_allow_html=True)
        st.markdown("### What triggered the assessment?")

        indicators = result.get("indicators", [])
        if indicators:
            for index, indicator in enumerate(indicators):
                kind = str(indicator.get("type", ""))
                title = html.escape(str(indicator.get("title", "Warning indicator")))
                evidence_text = display_evidence(text, str(indicator.get("evidence", "")))
                evidence = html.escape(evidence_text)
                explanation_text = indicator.get("explanation") or INDICATOR_EXPLANATIONS.get(
                    kind, "This pattern was identified by the analyzer. Verify the message independently."
                )
                explanation = html.escape(str(explanation_text))
                st.markdown(
                    f'<div class="indicator-card"><div class="indicator-header">'
                    f'<div class="indicator-number">{index + 1:02}</div>'
                    f'<div class="indicator-title">{title}</div></div>'
                    f'<div class="indicator-evidence"><span class="indicator-label">MESSAGE EVIDENCE</span>'
                    f'<div>{evidence}</div></div><div class="indicator-explanation">'
                    f'<span class="indicator-label">WHY IT MATTERS</span><div>{explanation}</div>'
                    f'</div></div>',
                    unsafe_allow_html=True,
                )
                st.write("")
        else:
            st.info("No prominent warning indicators were identified. The absence of indicators does not prove a message is safe.")

        url_findings = result.get("url_findings", [])
        if url_findings:
            st.markdown("---")
            st.markdown("### 🔗 Link intelligence")
            for finding in url_findings:
                domain = html.escape(str(finding.get("domain", "Unknown link")))
                status, status_color = url_status(finding)
                reasons = finding.get("reasons", []) or []
                reasons_html = "<br>".join(html.escape(str(reason)) for reason in reasons)
                tier = html.escape(str(finding.get("tier", "general")).upper())
                st.markdown(
                    f'<div class="link-result-card"><div class="link-domain">{domain}</div>'
                    f'<div style="color:{status_color};font-weight:700">{html.escape(status)}</div>'
                    f'<div class="card-copy">Classification: {tier}<br>{reasons_html}</div></div>',
                    unsafe_allow_html=True,
                )
                st.write("")

        st.markdown("---")
        st.markdown('<div class="eyebrow">YOUR NEXT MOVE</div>', unsafe_allow_html=True)
        st.markdown("### Recommended safety actions")
        for recommendation in result.get("recommendations", []):
            st.markdown(
                f'<div class="recommendation-card"><span class="recommendation-icon">✓</span>'
                f'<span>{html.escape(str(recommendation))}</span></div>',
                unsafe_allow_html=True,
            )
        disclaimer = result.get("disclaimer", "Automated indicators are not proof. Verify independently.")
        st.write("")
        st.markdown(
            f'<div class="scanner-disclaimer">🛡️ {html.escape(str(disclaimer))}</div>',
            unsafe_allow_html=True,
        )

elif selected == "Cyber Academy":
    st.markdown('<div class="eyebrow">LEARN · PRACTISE · BUILD CONFIDENCE</div>', unsafe_allow_html=True)
    st.title("Cyber Academy")
    render_awareness_tab()
else:
    st.markdown('<div class="eyebrow">PAUSE · PROTECT · REPORT</div>', unsafe_allow_html=True)
    st.title("Emergency Help")
    render_incident_tab()
