import streamlit as st

st.title("Agentic AI Compliance Auditor")

policy = st.text_area(
    "Enter Company Policy",
    height=250
)

if st.button("Audit Policy"):

    from app.researcher import researcher_agent
    from app.auditor import auditor_agent

    regulations = researcher_agent(
        "AML and KYC compliance regulations"
    )

    report = auditor_agent(
        policy,
        regulations
    )

    st.subheader("Compliance Report")

    st.write(report)