import streamlit as st

def render_awareness_tab():
    st.header("Digital Fraud Awareness & Spot-the-Fake")
    st.write("Learn how modern social engineering scams operate and test your detection reflexes.")

    tab1, tab2 = st.tabs(["Common Scam Typologies", "Interactive Quiz"])

    with tab1:
        st.subheader("1. Digital Arrest Scams")
        st.info("**Vector:** Fraudsters impersonate CBI, Police, or Customs over WhatsApp/Skype video calls claiming a parcel in your name contains narcotics. **Defense Rule:** Indian law enforcement agencies NEVER issue arrest warrants or conduct official investigations via video call.")

        st.subheader("2. Electricity Disconnection Threats")
        st.warning("**Vector:** SMS claiming power will be disconnected at 9:30 PM due to an unpaid bill, urging the recipient to call an individual mobile number. **Defense Rule:** Utility boards only send official billing alerts through designated SMS headers (e.g., BESCOM) and never require calling personal phone numbers.")

        st.subheader("3. Task-Based Work-From-Home Frauds")
        st.error("**Vector:** Offers lucrative payouts for liking YouTube videos or leaving reviews, then transitions to demanding upfront deposits on Telegram to release funds.")

    with tab2:
        st.subheader("Knowledge Check: Identify the Red Flag")
        st.markdown("**Sample Message:**")
        st.code("Dear Customer, your bank KYC has expired. Update PAN immediately to avoid Rs 5000 penalty: http://bit.ly/kyc-sbi-update")

        choice = st.radio(
            "What makes this message suspicious?",
            [
                "The message mentions an Indian bank",
                "Artificial urgency combined with a non-bank shortened link (bit.ly)",
                "The text is sent as a standard SMS notification"
            ]
        )

        if st.button("Check Answer"):
            if choice == "Artificial urgency combined with a non-bank shortened link (bit.ly)":
                st.success("Correct. Banks will never threaten immediate fines over SMS or provide shortened external links for KYC.")
            else:
                st.error("Incorrect. Look for the combination of panic-inducing urgency and an unofficial URL.")