import html
import streamlit as st


CHECKLIST_ITEMS = [
    "Transaction reference / UTR number from the bank or payment app",
    "Screenshot of the suspicious message, email or website",
    "Sender ID, phone number, email address or account handle",
    "Call log details and approximate incident time, if relevant",
    "Bank, wallet or payment provider name and the amount involved",
    "1930 / portal complaint acknowledgement, if already received",
]


def _info_card(title: str, body: str, accent: str = "blue") -> None:
    safe_title = html.escape(title)
    safe_body = html.escape(body)
    st.markdown(
        f'<div class="dashboard-feature" style="height:100%;border-top:3px solid '
        f'{accent};"><h3>{safe_title}</h3><p>{safe_body}</p></div>',
        unsafe_allow_html=True,
    )


def _reset_evidence_checklist() -> None:
    """Reset checkbox state in a callback before Streamlit recreates widgets."""
    for index in range(len(CHECKLIST_ITEMS)):
        st.session_state[f"incident_evidence_{index}"] = False


def render_incident_tab() -> None:
    """Render practical, official-channel guidance for suspected cyber incidents."""
    st.header("Emergency Cyber Incident Response")
    st.caption("Pause · Protect · Report · Preserve")

    st.error(
        "If money has been transferred without your permission or financial details "
        "may have been exposed, report it immediately. Acting quickly can help the "
        "authorities and financial institutions respond; recovery is not guaranteed."
    )

    helpline_col, portal_col = st.columns(2, gap="medium")
    with helpline_col:
        st.markdown(
            '<div class="risk-result-panel">'
            '<div class="risk-label">NATIONAL CYBERCRIME HELPLINE</div>'
            '<div class="risk-level" style="color:#65DDB4">1930</div>'
            '<div class="risk-summary">Call for immediate reporting of financial cyber fraud.</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    with portal_col:
        st.markdown(
            '<div class="risk-result-panel">'
            '<div class="risk-label">OFFICIAL REPORTING PORTAL</div>'
            '<div class="risk-level" style="font-size:1.45rem">cybercrime.gov.in</div>'
            '<div class="risk-summary">Use the National Cyber Crime Reporting Portal to submit a complaint.</div>'
            '</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '[Open the official National Cyber Crime Reporting Portal](https://cybercrime.gov.in)',
            unsafe_allow_html=False,
        )

    st.info(
        "The 1930 helpline is intended for financial cyber fraud. The national portal "
        "also accepts reports about other kinds of cybercrime. Follow the instructions "
        "given by the helpline or portal and keep the acknowledgement details."
    )

    st.subheader("What to do now")
    action_cols = st.columns(3, gap="medium")
    with action_cols[0]:
        _info_card(
            "1 · Report immediately",
            "For money lost through a cyber fraud, call 1930. You can also report through the official portal.",
            "#65DDB4",
        )
    with action_cols[1]:
        _info_card(
            "2 · Contact your bank or provider",
            "Use the official banking app, the number on your card or the provider's verified website. Ask them to secure affected accounts, cards or UPI services.",
            "#68CFFF",
        )
    with action_cols[2]:
        _info_card(
            "3 · Preserve evidence",
            "Keep messages, sender details, transaction references, timestamps and complaint acknowledgements. Do not delete relevant records.",
            "#B99AFF",
        )

    st.warning(
        "Do not click more links, install apps, share OTPs or PINs, pay a fee to recover money, "
        "or trust callers who claim they can guarantee a refund. Contact organisations only "
        "through independently verified channels."
    )

    st.divider()
    st.subheader("Choose the situation that best fits")
    financial_tab, message_tab, account_tab = st.tabs(
        ["Money transferred", "Suspicious message or call", "Account may be compromised"]
    )

    with financial_tab:
        st.markdown("**If an unauthorised payment or transfer occurred:**")
        st.markdown(
            "1. Call **1930 immediately**.\n"
            "2. Contact the bank, wallet or payment provider using its official channel.\n"
            "3. Ask the provider to secure the affected account, card or payment service.\n"
            "4. Submit the complaint on the official portal and follow any acknowledgement instructions.\n"
            "5. Save the transaction reference, amount, date, time and complaint number."
        )

    with message_tab:
        st.markdown("**If you received a suspicious SMS, email, social-media message or call:**")
        st.markdown(
            "1. Do not reply, click links, open attachments or follow payment instructions.\n"
            "2. Do not share OTPs, passwords, PINs or identity details.\n"
            "3. Keep a screenshot and note the sender details and time.\n"
            "4. Use the messaging or email service's built-in report and block options.\n"
            "5. Report suspected cybercrime through the official portal."
        )

    with account_tab:
        st.markdown("**If someone may have accessed an account or device:**")
        st.markdown(
            "1. From a trusted device, contact the affected service through its official app or website.\n"
            "2. Change the affected password and enable multi-factor authentication where available.\n"
            "3. Ask your bank or payment provider to secure affected payment services if financial access may be involved.\n"
            "4. Preserve alerts and other evidence, and report suspected cybercrime through official channels."
        )

    st.divider()
    st.subheader("Evidence collection checklist")
    st.caption("Tick the items you have collected. Do not enter passwords, OTPs, PINs or full card details here.")

    for index, item in enumerate(CHECKLIST_ITEMS):
        key = f"incident_evidence_{index}"
        if key not in st.session_state:
            st.session_state[key] = False
        st.checkbox(item, key=key)

    completed = sum(
        bool(st.session_state.get(f"incident_evidence_{index}", False))
        for index in range(len(CHECKLIST_ITEMS))
    )
    st.progress(completed / len(CHECKLIST_ITEMS))
    st.caption(f"{completed} of {len(CHECKLIST_ITEMS)} evidence items checked")

    st.button(
        "Reset evidence checklist",
        key="incident_reset_checklist",
        on_click=_reset_evidence_checklist,
    )

    st.caption(
        "CyberSaathi provides general awareness guidance. It does not file a complaint, "
        "contact a bank, freeze transactions or guarantee recovery of funds."
    )
