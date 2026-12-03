import streamlit as st


SCAM_TOPICS = [
    {
        "title": "1. Digital Arrest & Authority Impersonation",
        "tag": "IMPERSONATION",
        "summary": "A caller or video-chat contact pretends to represent the police, CBI, Customs or another authority and uses fear to pressure the recipient.",
        "warning_signs": [
            "Threats of immediate arrest, account action or public embarrassment.",
            "Instructions to stay on a video call or keep the conversation secret.",
            "Demands to transfer money, pay a 'verification fee' or disclose banking credentials.",
        ],
        "safer_response": "End the unexpected conversation. Do not transfer money or share OTPs, PINs or identity documents. Independently contact the relevant organisation using contact details from its official website. In India, report cyber financial fraud promptly through 1930.",
    },
    {
        "title": "2. UPI, QR-Code & Collect-Request Fraud",
        "tag": "PAYMENT FRAUD",
        "summary": "A fraudster may pose as a buyer, seller or support agent and persuade someone to approve a payment request or enter a UPI PIN.",
        "warning_signs": [
            "A person says a UPI PIN is required to receive money.",
            "An unexpected collect request appears for approval.",
            "Someone asks you to scan an unfamiliar QR code to receive a refund or payment.",
        ],
        "safer_response": "A UPI PIN authorises a payment; it is not needed simply to receive money. Read the payment screen carefully, reject unexpected collect requests and verify refunds inside your payment app.",
    },
    {
        "title": "3. Phishing & Fake Websites",
        "tag": "PHISHING",
        "summary": "Messages imitate banks, delivery companies, shopping platforms or government services and direct people to deceptive websites.",
        "warning_signs": [
            "A shortened or unfamiliar link asks you to sign in or update KYC.",
            "The domain contains misspellings, extra words or unusual characters.",
            "The page asks for an OTP, password, card PIN or recovery code unexpectedly.",
        ],
        "safer_response": "Do not open suspicious links or enter credentials. Open the organisation's official app or type its known website address yourself. A padlock/HTTPS alone does not prove a site is genuine.",
    },
    {
        "title": "4. Electricity & Utility Disconnection Threats",
        "tag": "URGENT PAYMENT",
        "summary": "A message claims a power, mobile or other utility service will be disconnected unless the recipient pays immediately or calls an unknown number.",
        "warning_signs": [
            "A very short deadline paired with a threat of disconnection.",
            "A personal mobile number is supplied for urgent payment support.",
            "A payment link or QR code is sent outside the utility's normal process.",
        ],
        "safer_response": "Check the bill and service status through the provider's official app, website or printed bill. Do not rely on contact numbers or payment links contained only in the warning message.",
    },
    {
        "title": "5. Fake Jobs & Task-Based Work Scams",
        "tag": "JOB / TASK FRAUD",
        "summary": "A recruiter offers unusually high earnings for simple online tasks, then asks for deposits or fees before allowing a withdrawal.",
        "warning_signs": [
            "Guaranteed high income for likes, ratings or very little work.",
            "A registration, training or recharge fee is required to unlock tasks.",
            "The recruiter asks you to move to an unofficial chat group and pay more to withdraw earnings.",
        ],
        "safer_response": "Research the company independently and verify the vacancy through its official careers page. Do not pay to unlock earnings or share banking credentials with an unverified recruiter.",
    },
    {
        "title": "6. Fake Customer Support & Remote-Access Scams",
        "tag": "DEVICE / ACCOUNT ACCESS",
        "summary": "An unsolicited caller claims to fix a bank, shopping or device issue and asks the user to install an app or share their screen.",
        "warning_signs": [
            "A caller asks for remote-control or screen-sharing access without a verified support request.",
            "An APK or app is sent through a message instead of an official app store.",
            "The caller asks you to reveal an OTP, password or payment PIN while 'helping'.",
        ],
        "safer_response": "End unexpected support calls. Contact support through the official app or website. Never share OTPs or PINs, and do not grant remote access to an unknown person.",
    },
]


QUIZ_QUESTIONS = [
    {
        "question": "A message says your bank account will be blocked tonight and asks you to update KYC using a shortened link. What is the strongest warning sign?",
        "options": [
            "It mentions a bank name",
            "Urgency combined with an unfamiliar shortened link",
            "It uses a greeting",
            "It is shorter than a normal email",
        ],
        "answer": 1,
        "explanation": "The combination of pressure and an unfamiliar link is suspicious. Verify through the bank's official app or website instead of opening the link.",
    },
    {
        "question": "A stranger says you must enter your UPI PIN to receive a refund. What should you do?",
        "options": [
            "Enter the PIN to accept the refund",
            "Share the PIN only on a phone call",
            "Reject the request and verify the refund in your payment app",
            "Scan another QR code sent by the stranger",
        ],
        "answer": 2,
        "explanation": "A UPI PIN authorises a payment. It is not required simply to receive money. Reject unexpected requests and check the transaction inside your payment app.",
    },
    {
        "question": "A caller claims to be a police officer and demands money immediately to avoid arrest. Which response is safest?",
        "options": [
            "Transfer a small amount first",
            "End the call and independently verify through official channels",
            "Share your OTP to prove your identity",
            "Keep the call secret and follow the instructions",
        ],
        "answer": 1,
        "explanation": "Fear and urgency are common pressure tactics. Do not transfer money or disclose credentials. Verify the claim using independently found official contact details.",
    },
    {
        "question": "A work-from-home recruiter promises large daily earnings but asks for a deposit before you can withdraw task payments. What is the key red flag?",
        "options": [
            "The role is remote",
            "The recruiter uses a messaging app",
            "You must pay money to unlock earnings",
            "The job has flexible hours",
        ],
        "answer": 2,
        "explanation": "Upfront deposits or repeated fees to release earnings are warning signs. Verify the employer independently and do not pay to access promised wages.",
    },
    {
        "question": "An unexpected support caller asks you to install an APK and share your phone screen. What should you do?",
        "options": [
            "Install it if the caller knows your name",
            "Grant access only for five minutes",
            "End the call and contact support through its official app or website",
            "Share your banking app while the caller guides you",
        ],
        "answer": 2,
        "explanation": "An unsolicited request for an app installation or remote access can expose your device and accounts. Use official support channels and do not grant access to an unknown caller.",
    },
    {
        "question": "A utility message threatens disconnection and includes a personal mobile number for immediate payment. What is the safest next step?",
        "options": [
            "Call the number and pay quickly",
            "Check the bill through the provider's official app or website",
            "Forward the message to everyone",
            "Send your account password to confirm the bill",
        ],
        "answer": 1,
        "explanation": "Verify the bill through a trusted channel already known to you. Do not use payment details or phone numbers supplied only in an alarming message.",
    },
    {
        "question": "A website shows HTTPS and a padlock, but its address has extra words around a bank's name. What should you conclude?",
        "options": [
            "It must be the bank's official website",
            "HTTPS proves the company is genuine",
            "The domain still needs independent verification",
            "You should enter an OTP to test it",
        ],
        "answer": 2,
        "explanation": "HTTPS protects the connection but does not prove who operates the website. Check the exact domain through the bank's official materials.",
    },
    {
        "question": "You notice an unauthorised digital payment from your account in India. What should you do first?",
        "options": [
            "Wait several days to see whether it reverses",
            "Contact your bank/payment provider and report it promptly through 1930",
            "Delete the message and call history",
            "Pay a recovery agent who contacts you online",
        ],
        "answer": 1,
        "explanation": "Report suspected financial cyber fraud immediately. Contact your bank/payment provider and use India's 1930 cyber-fraud helpline. Avoid unsolicited recovery agents.",
    },
]


QUIZ_STATE_KEYS = (
    "academy_quiz_index",
    "academy_quiz_score",
    "academy_quiz_submitted",
    "academy_quiz_completed",
    "academy_quiz_responses",
)


def _initialise_quiz_state() -> None:
    defaults = {
        "academy_quiz_index": 0,
        "academy_quiz_score": 0,
        "academy_quiz_submitted": False,
        "academy_quiz_completed": False,
        "academy_quiz_responses": {},
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def _submit_quiz_answer() -> None:
    index = st.session_state.academy_quiz_index
    question = QUIZ_QUESTIONS[index]
    selected = st.session_state.get(f"academy_quiz_choice_{index}", 0)
    st.session_state.academy_quiz_responses[index] = selected
    if selected == question["answer"]:
        st.session_state.academy_quiz_score += 1
    st.session_state.academy_quiz_submitted = True


def _advance_quiz() -> None:
    next_index = st.session_state.academy_quiz_index + 1
    if next_index >= len(QUIZ_QUESTIONS):
        st.session_state.academy_quiz_completed = True
    else:
        st.session_state.academy_quiz_index = next_index
        st.session_state.academy_quiz_submitted = False


def _restart_quiz() -> None:
    for key in QUIZ_STATE_KEYS:
        if key in st.session_state:
            del st.session_state[key]
    for index in range(len(QUIZ_QUESTIONS)):
        choice_key = f"academy_quiz_choice_{index}"
        if choice_key in st.session_state:
            del st.session_state[choice_key]
    _initialise_quiz_state()


def _render_learning_topics() -> None:
    st.markdown(
        "Explore common fraud patterns, the warning signs to notice, and practical steps that help you verify unexpected requests."
    )
    for topic in SCAM_TOPICS:
        with st.container(border=True):
            st.markdown(f"### {topic['title']}")
            st.caption(topic["tag"])
            st.write(topic["summary"])
            left, right = st.columns(2)
            with left:
                st.markdown("**Warning signs**")
                for sign in topic["warning_signs"]:
                    st.markdown(f"- {sign}")
            with right:
                st.markdown("**Safer response**")
                st.write(topic["safer_response"])


def _render_quiz() -> None:
    _initialise_quiz_state()
    total = len(QUIZ_QUESTIONS)

    if st.session_state.academy_quiz_completed:
        score = st.session_state.academy_quiz_score
        percentage = round((score / total) * 100)
        st.progress(1.0)
        st.subheader("Quiz complete")
        st.metric("Your score", f"{score} / {total}", f"{percentage}%")
        if score == total:
            st.success("Excellent work! You identified every safety signal in this quiz.")
        elif score >= total * 0.6:
            st.success("Good effort. Review the explanations below and keep practising.")
        else:
            st.info("Use the learning topics to revise the warning signs, then try again.")

        with st.expander("Review your answers", expanded=True):
            for index, question in enumerate(QUIZ_QUESTIONS):
                chosen = st.session_state.academy_quiz_responses.get(index, 0)
                correct = chosen == question["answer"]
                st.markdown(f"**{index + 1}. {question['question']}**")
                st.write(f"Your answer: {question['options'][chosen]}")
                st.write(f"Correct answer: {question['options'][question['answer']]}")
                st.success(question["explanation"]) if correct else st.warning(question["explanation"])
        st.button("Try again", on_click=_restart_quiz, type="primary", key="academy_quiz_restart")
        return

    index = st.session_state.academy_quiz_index
    question = QUIZ_QUESTIONS[index]
    st.progress((index + 1) / total)
    st.caption(f"Question {index + 1} of {total} · Correct so far: {st.session_state.academy_quiz_score}")
    st.markdown(f"### {question['question']}")

    st.radio(
        "Choose the safest answer:",
        options=list(range(len(question["options"]))),
        format_func=lambda option_index: question["options"][option_index],
        key=f"academy_quiz_choice_{index}",
        disabled=st.session_state.academy_quiz_submitted,
    )

    if not st.session_state.academy_quiz_submitted:
        st.button("Check answer", type="primary", on_click=_submit_quiz_answer, key=f"academy_quiz_submit_{index}")
    else:
        selected = st.session_state.academy_quiz_responses[index]
        is_correct = selected == question["answer"]
        if is_correct:
            st.success("That's right.")
        else:
            st.warning(f"Not quite. The best answer is: {question['options'][question['answer']]}")
        st.info(question["explanation"])
        label = "See results" if index == total - 1 else "Next question"
        st.button(label, type="primary", on_click=_advance_quiz, key=f"academy_quiz_next_{index}")


def render_awareness_tab() -> None:
    st.header("Digital Fraud Awareness & Spot-the-Fake")
    st.write("Learn how common digital fraud attempts work, recognise warning signs and practise safer decisions.")

    learning_tab, quiz_tab = st.tabs(["Common Scam Typologies", "Interactive Quiz"])
    with learning_tab:
        _render_learning_topics()
    with quiz_tab:
        st.subheader("Knowledge Check: Identify the Red Flag")
        st.write("Answer eight short scenarios. You will receive feedback after each answer and a score at the end.")
        _render_quiz()
