
import streamlit as st
import numpy as np
import pandas as pd

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="TrustWise | Everyday Risk Lab",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ TrustWise")
st.subheader("Everyday Risk Lab")

st.write(
    "An everyday deception and vulnerability self-assessment "
    "exploring how people navigate trust, relationships, "
    "opportunities and potentially misleading situations."
)

st.info(
    "This is an experimental educational self-assessment. "
    "It is not a validated psychological instrument and does "
    "not predict the probability of being deceived."
)

st.divider()

# ==================================================
# 2. SCORING OPTIONS
# ==================================================

frequency_options = {
    "Never": 0.00,
    "Rarely": 0.25,
    "Sometimes": 0.50,
    "Often": 0.75,
    "Very frequently": 1.00
}

sensitivity_options = {
    "Not at all": 0.00,
    "Slightly": 0.25,
    "Moderately": 0.50,
    "Very much": 0.75,
    "Extremely": 1.00
}

adaptive_options = {
    "Not at all": 0.00,
    "To a small extent": 0.20,
    "To a moderate extent": 0.40,
    "To a considerable extent": 0.60,
    "To a great extent": 0.80,
    "Completely": 1.00
}

# ==================================================
# 3. HAZARD ASSESSMENT
# ==================================================

st.header("Section 1: Hazard")

st.write(
    "Thinking about the last 12 months, how frequently "
    "have you encountered the following deceptive, misleading "
    "or manipulative behaviours? Include attempts you recognised "
    "at the time or identified later."
)

hazard_questions = {

    "H1": (
        "How frequently have you encountered a friend, relative, "
        "colleague or romantic partner giving contradictory "
        "explanations, concealing important information or "
        "manipulating you emotionally?"
    ),

    "H2": (
        "How frequently have you encountered unfamiliar people "
        "misrepresenting their identity, intentions, relationship "
        "status or background during social, personal or online interactions?"
    ),

    "H3": (
        "How frequently have you encountered unrealistic promises "
        "of extraordinary financial returns, prizes, rewards or "
        "substantial benefits in exchange for a small payment or investment?"
    ),

    "H4": (
        "How frequently have you encountered suspicious job offers, "
        "fake internships, recruitment fee demands or misleading "
        "overseas employment opportunities?"
    ),

    "H5": (
        "How frequently have you encountered misleading advertisements, "
        "counterfeit products, deceptive sales practices, fraudulent "
        "services or impersonation attempts?"
    )
}

hazard_answers = {}

for code, question in hazard_questions.items():

    hazard_answers[code] = st.radio(
        question,
        list(frequency_options.keys()),
        key=code
    )

# ==================================================
# 4. EXPOSURE ASSESSMENT
# ==================================================

st.divider()

st.header("Section 2: Exposure")

st.write(
    "Thinking about the last 12 months, how frequently "
    "have you participated in the following activities "
    "or interactions? Consider online and offline situations."
)

exposure_questions = {

    "E1": (
        "How frequently do you interact with friends, relatives, "
        "colleagues, acquaintances or other people in situations "
        "involving personal trust, communication or dependence?"
    ),

    "E2": (
        "How frequently do you communicate with unfamiliar people "
        "through social media, messaging applications, online "
        "communities or personal and romantic interactions?"
    ),

    "E3": (
        "How frequently do you explore or participate in investment "
        "opportunities, financial proposals, business arrangements "
        "or money-related transactions?"
    ),

    "E4": (
        "How frequently do you search for jobs, apply for internships, "
        "communicate with recruiters or explore employment opportunities?"
    ),

    "E5": (
        "How frequently do you search for, purchase or enrol in "
        "educational courses, professional training programmes "
        "or skill-development opportunities?"
    ),

    "E6": (
        "How frequently do you purchase products, use online services, "
        "respond to advertisements or interact with sellers "
        "and service providers?"
    )
}

exposure_answers = {}

for code, question in exposure_questions.items():

    exposure_answers[code] = st.radio(
        question,
        list(frequency_options.keys()),
        key=code
    )

# ==================================================
# 5. SENSITIVITY ASSESSMENT
# ==================================================

st.divider()

st.header("Section 3: Sensitivity")

st.write(
    "Indicate how strongly each statement describes "
    "your usual behaviour."
)

sensitivity_questions = {

    "S1": (
        "I find it difficult to question someone I am emotionally "
        "close to, even when their behaviour seems inconsistent."
    ),

    "S2": (
        "I tend to trust people quickly when they appear friendly, "
        "caring, experienced or helpful."
    ),

    "S3": (
        "I sometimes agree to requests because I feel guilty "
        "or uncomfortable refusing someone."
    ),

    "S4": (
        "Attractive promises of money, career advancement, "
        "educational success or other benefits can influence my judgement."
    ),

    "S5": (
        "I tend to give greater importance to someone's claimed "
        "position, authority, qualifications or social status "
        "than to independently verified information."
    ),

    "S6": (
        "I sometimes make decisions quickly because I fear losing "
        "an opportunity or disappointing someone."
    )
}

sensitivity_answers = {}

for code, question in sensitivity_questions.items():

    sensitivity_answers[code] = st.radio(
        question,
        list(sensitivity_options.keys()),
        key=code
    )

# ==================================================
# 6. ADAPTIVE CAPACITY ASSESSMENT
# ==================================================

st.divider()

st.header("Section 4: Adaptive Capacity")

st.write(
    "This section assesses your existing knowledge, resources, "
    "support systems and capabilities when dealing with potentially "
    "deceptive or manipulative situations."
)

adaptive_questions = {

    "AC1": (
        "I am aware of common forms of deception, manipulation "
        "and fraud that occur in everyday relationships, employment, "
        "financial transactions and commercial activities."
    ),

    "AC2": (
        "I know how to access reliable information and independently "
        "verify the identity, claims and credibility of unfamiliar "
        "people, organisations and opportunities."
    ),

    "AC3": (
        "I have trusted people, such as friends, family members, "
        "colleagues or mentors, whom I can approach for advice "
        "when I am uncertain about a person's intentions or an opportunity."
    ),

    "AC4": (
        "I know where and how to seek assistance or report deception "
        "through appropriate institutions, such as banks, consumer "
        "protection authorities, cybercrime services or legal support."
    ),

    "AC5": (
        "I have sufficient digital and financial knowledge to evaluate "
        "online communications, transactions, payment requests, "
        "investment claims and commercial offers."
    ),

    "AC6": (
        "I have sufficient personal autonomy, time and resources "
        "to delay decisions, refuse unreasonable requests and seek "
        "independent advice without being forced by financial, "
        "social or emotional pressure."
    )
}

adaptive_answers = {}

for code, question in adaptive_questions.items():

    adaptive_answers[code] = st.radio(
        question,
        list(adaptive_options.keys()),
        key=code
    )


# ==================================================
# 8. CALCULATE INDICES
# ==================================================

st.divider()

st.header("Your Assessment")

if st.button("Calculate My TrustWise Assessment", type="primary"):

    # Hazard Index
    hazard_values = [
        frequency_options[answer]
        for answer in hazard_answers.values()
    ]

    HI = np.mean(hazard_values)

    # Exposure Index
    exposure_values = [
        frequency_options[answer]
        for answer in exposure_answers.values()
    ]

    EI = np.mean(exposure_values)

    # Sensitivity Index
    sensitivity_values = [
        sensitivity_options[answer]
        for answer in sensitivity_answers.values()
    ]

    SI = np.mean(sensitivity_values)

    # Adaptive Capacity Index
    adaptive_values = [
        adaptive_options[answer]
        for answer in adaptive_answers.values()
    ]

    ACI = np.mean(adaptive_values)

    # Vulnerability Index
    VI = (0.5 * SI) + (0.5 * (1 - ACI))

    # Experimental TrustWise Deception Index
    risk_product = HI * EI * SI * (1 - ACI)

    RISK = float(np.cbrt(risk_product))

    RISK_PERCENT = RISK * 100
    # ==================================================
    # 9. DISPLAY COMPONENT SCORES
    # ==================================================

    st.subheader("Component Scores")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Hazard", f"{HI:.2f}")
    col2.metric("Exposure", f"{EI:.2f}")
    col3.metric("Sensitivity", f"{SI:.2f}")
    col4.metric("Adaptive Capacity", f"{ACI:.2f}")

    st.divider()

    # ==================================================
    # 10. VULNERABILITY RESULTS
    # ==================================================

    st.subheader("Experimental Vulnerability Results")

    result_col1, result_col2 = st.columns(2)

    result_col1.metric("Vulnerability Index", f"{VI:.2f}")

    result_col2.metric("TrustWise Deception Index", f"{TDI:.3f}")

    st.write(
        "The Vulnerability Index combines behavioural "
        "susceptibility and limited adaptive capacity."
    )

    st.write(
        "The TrustWise Deception Index combines the reported "
        "deceptive encounters, interaction opportunities and "
        "vulnerability component."
    )

    # ==================================================
    # 11. COMPONENT CHART
    # ==================================================

    st.subheader("Component Score Overview")

    component_results = pd.DataFrame({
        "Component": [
            "Hazard",
            "Exposure",
            "Sensitivity",
            "Adaptive Capacity"
        ],
        "Score": [
            HI,
            EI,
            SI,
            ACI
        ]
    })

    st.bar_chart(
        component_results.set_index("Component")
    )

    # ==================================================
    # 12. INDICATOR-LEVEL RESULTS
    # ==================================================

    st.subheader("Individual Indicator Scores")

    indicator_results = []

    for code, value in zip(hazard_questions.keys(), hazard_values):
        indicator_results.append({
            "Component": "Hazard",
            "Indicator": code,
            "Score": value
        })

    for code, value in zip(exposure_questions.keys(), exposure_values):
        indicator_results.append({
            "Component": "Exposure",
            "Indicator": code,
            "Score": value
        })

    for code, value in zip(sensitivity_questions.keys(), sensitivity_values):
        indicator_results.append({
            "Component": "Sensitivity",
            "Indicator": code,
            "Score": value
        })

    for code, value in zip(adaptive_questions.keys(), adaptive_values):
        indicator_results.append({
            "Component": "Adaptive Capacity",
            "Indicator": code,
            "Score": value
        })

    indicator_df = pd.DataFrame(indicator_results)

    st.dataframe(
        indicator_df,
        use_container_width=True,
        hide_index=True
    )

    # ==================================================
    # 13. INTERPRETATION
    # ==================================================

    st.subheader("Understanding Your Results")

    st.write(
        "**Hazard:** Higher scores indicate more frequent "
        "reported encounters with deceptive or manipulative attempts."
    )

    st.write(
        "**Exposure:** Higher scores indicate more frequent "
        "participation in interactions and activities where deception "
        "could potentially occur."
    )

    st.write(
        "**Sensitivity:** Higher scores indicate stronger "
        "self-reported behavioural susceptibility tendencies."
    )

    st.write(
        "**Adaptive Capacity:** Higher scores indicate greater "
        "reported knowledge, resources and access to support systems."
    )

    st.caption(
        "The indices and weighting are experimental and have not "
        "been empirically validated. They should not be interpreted "
        "as probabilities of being deceived or as individual diagnoses."
    )

    st.success("Your assessment has been calculated successfully.")

# ==================================================
# 14. FOOTER
# ==================================================

st.divider()

st.caption(
    "TrustWise | Everyday Risk Lab | Experimental self-assessment"
)

st.caption(
    "Your responses are processed within this application session. "
    "This version does not include a database or response-storage system."
)
