import streamlit as st

def render_incident_tab():
    st.header("Emergency Cyber Incident Response (The Golden Hour)")
    st.error("If financial details were entered or money was debited without authorization, take action immediately.")

    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="National Cyber Crime Helpline", value="1930")
        st.markdown("[File an Official Report on cybercrime.gov.in](https://cybercrime.gov.in)")
    with col2:
        st.markdown("""
        **Essential Actions:**
        - Dial **1930** within 60 minutes to freeze illicit transfers before withdrawal.
        - Open your mobile banking app and lock all UPI and debit card transactions.
        - If an unknown APK was downloaded, immediately disconnect internet access and uninstall the application.
        """)

    st.divider()
    st.subheader("Evidence Collection Checklist")
    st.checkbox("Transaction Reference / UTR Number from banking app")
    st.checkbox("Screenshot of the fraudulent message showing sender phone number/header")
    st.checkbox("Caller phone numbers and call log timestamps")
    st.checkbox("Bank account statement showing debited amount")