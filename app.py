import streamlit as st
from src.modules.risk_analyzer import RiskAnalyzer
from src.modules.awareness import render_awareness_tab
from src.modules.incident_helper import render_incident_tab

st.set_page_config(
    page_title="Citizen Cyber Safety Platform",
    page_icon="🛡️",
    layout="wide"
)

st.title("Citizen Cyber Safety & Digital Fraud Awareness App")
st.caption("Course: 1BCP308 (Community Project) | Department of AIML, CMRIT")

selected_module = st.sidebar.radio(
    "Navigation Menu",
    ["AI Risk Analyzer", "Scam Awareness & Quizzes", "Emergency Incident Helper (1930)"]
)

if selected_module == "AI Risk Analyzer":
    st.header("AI-Powered Message & Link Risk Analyzer")
    st.write("Paste suspicious SMS messages, WhatsApp alerts, or emails to detect fraud indicators.")

    user_input = st.text_area(
        "Enter message text to analyze:",
        height=130,
        placeholder="e.g. Your electricity will be disconnected tonight at 9:30 PM. Call officer immediately..."
    )
    
    if st.button("Evaluate Message Risk", type="primary"):
        if not user_input.strip():
            st.warning("Please enter some text to analyze.")
        else:
            analyzer = RiskAnalyzer()
            results = analyzer.evaluate_text(user_input)

            st.markdown(f"### Verdict: :{results['color']}[{results['severity']}]")
            st.progress(results["composite_score"] / 100)
            st.write(f"**Calculated Threat Risk:** {results['composite_score']} / 100")

            st.divider()
            st.subheader("Explainable Threat Indicators:")
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Psychological & Urgency Cues:**")
                urgency_types = {"urgency", "financial_lure", "sensitive_info", "impersonation", "suspicious_action"}
                text_indicators = [ind for ind in results["indicators"] if ind["type"] in urgency_types]
                if text_indicators:
                    for indicator in text_indicators:
                        st.write(f"- **{indicator['title']}**: {indicator['evidence']}")
                else:
                    st.write("- No prominent urgency triggers found.")
                
            with col2:
                st.markdown("**Link & Domain Analysis:**")
                if results["url_findings"]:
                    for finding in results["url_findings"]:
                        status = "Suspicious" if finding["is_suspicious"] else "No obvious red flags"
                        st.write(f"- `{finding['domain']}` — {status}")
                else:
                    st.write("- No external hyperlinks detected.")

            st.info(results["summary"])
            st.markdown("**Safety Recommendations:**")
            for recommendation in results["recommendations"]:
                st.write(f"- {recommendation}")

elif selected_module == "Scam Awareness & Quizzes":
    render_awareness_tab()

elif selected_module == "Emergency Incident Helper (1930)":
    render_incident_tab()