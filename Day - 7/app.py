
import re
import streamlit as st

from agents.phishing_agent import phishing_agent
from agents.url_agent import url_agent
from agents.invoice_agent import invoice_agent
from agents.shipment_agent import shipment_agent

from database.db import (
    initialize_database,
    add_incident,
    get_all_incidents,
    update_incident_status
)

from audit_logger import log_action


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="LogiShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. CUSTOM DASHBOARD DESIGN
# =====================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F4F7FB;
    color: #172B4D;
}

.block-container {
    padding: 2rem 2.5rem;
    max-width: 1500px;
}

/* Main headings */
h1 {
    font-size: 40px !important;
    font-weight: 800 !important;
    color: #17365D !important;
}

h2 {
    font-size: 30px !important;
    font-weight: 750 !important;
    color: #17365D !important;
}

h3 {
    font-size: 23px !important;
    font-weight: 700 !important;
    color: #24476B !important;
}

/* General text */
p, label, li, .stMarkdown {
    font-size: 18px !important;
    line-height: 1.6 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #10243E;
    min-width: 280px;
}

[data-testid="stSidebar"] * {
    color: white !important;
    font-size: 17px !important;
}

/* Sidebar radio navigation */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px;
    border-radius: 8px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 3px 12px rgba(20, 40, 70, 0.05);
}

[data-testid="stMetricValue"] {
    font-size: 34px !important;
    font-weight: 800 !important;
    color: #17365D !important;
}

[data-testid="stMetricLabel"] {
    font-size: 17px !important;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    font-size: 17px !important;
    font-weight: 700 !important;
    padding: 11px 20px !important;
    border-radius: 9px !important;
}

/* Input fields */
input, textarea {
    font-size: 18px !important;
}

/* Select boxes */
[data-testid="stSelectbox"] {
    font-size: 18px !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: white;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
}

/* Dividers */
hr {
    border-color: #DCE4EF;
    margin-top: 25px;
    margin-bottom: 25px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. DATABASE INITIALIZATION
# =====================================================

initialize_database()


# =====================================================
# 4. SESSION STATE
# =====================================================

session_defaults = {
    "phishing_analysis": None,
    "url_analysis": None,
    "invoice_analysis": None,
    "shipment_analysis": None,
    "save_message": None
}

for key, value in session_defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# 5. APPLICATION HEADER
# =====================================================

st.title("🛡️ LogiShield AI")

st.markdown(
    "### Logistics Cybersecurity Monitoring Center"
)

st.caption(
    "An AI-powered security platform for identifying "
    "phishing, suspicious URLs, invoice irregularities "
    "and shipment anomalies."
)

st.divider()


# =====================================================
# 6. SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("🛡️ LogiShield AI")

st.sidebar.caption("Security Management System")

st.sidebar.divider()

page = st.sidebar.radio(
    "SELECT MODULE",
    [
        "Security Dashboard",
        "Phishing Detection",
        "URL Analysis",
        "Invoice Security",
        "Shipment Monitoring",
        "Incident Management"
    ]
)

st.sidebar.divider()

st.sidebar.success("Application Ready")

st.sidebar.caption(
    "AI-powered Logistics Security Platform"
)


# =====================================================
# 7. RISK LEVEL HELPER
# =====================================================

def get_risk_level(result):

    text = str(result).upper()

    match = re.search(
        r"(?:RISK LEVEL|RISK|SEVERITY)\s*[:=-]\s*(HIGH|MEDIUM|LOW)",
        text
    )

    if match:
        return match.group(1)

    return "INCONCLUSIVE"


# =====================================================
# 8. SAVE INCIDENT FUNCTION
# =====================================================

def save_incident(incident_type, description, result):

    risk = get_risk_level(result)

    findings = str(result)

    recommendations = (
        "Review the findings and verify with the "
        "responsible security team."
    )

    incident_id = add_incident(
        incident_type,
        description,
        risk,
        findings,
        recommendations
    )

    log_action(
        "INCIDENT_CREATED",
        f"Incident ID: {incident_id}, Type: {incident_type}"
    )

    return incident_id


# =====================================================
# 9. DISPLAY ANALYSIS RESULTS
# =====================================================

def display_result(result):

    if not result:
        return

    st.subheader("Analysis Results")

    if "analysis" in result:

        st.write(result["analysis"])

    if "technical_findings" in result:

        st.markdown("### Technical Findings")

        for finding in result["technical_findings"]:
            st.write("•", finding)

    if "ai_analysis" in result:

        st.markdown("### AI Analysis")

        st.write(result["ai_analysis"])


# =====================================================
# 10. SAVE INCIDENT BUTTON
# =====================================================

def display_save_button(
    state_key,
    incident_type,
    description,
    result
):

    if not result:
        return

    if st.button(
        f"💾 Save {incident_type} Incident",
        key=f"save_{state_key}"
    ):

        try:

            incident_id = save_incident(
                incident_type,
                description,
                result
            )

            st.session_state.save_message = (
                f"Incident #{incident_id} saved successfully."
            )

            st.session_state[state_key] = None

            st.rerun()

        except Exception as error:

            st.error(f"Could not save incident: {error}")


# =====================================================
# 11. DISPLAY SAVE MESSAGE
# =====================================================

if st.session_state.save_message:

    st.success(st.session_state.save_message)

    st.session_state.save_message = None


# =====================================================
# 12. SECURITY DASHBOARD
# =====================================================

if page == "Security Dashboard":

    st.title("📊 Security Overview")

    st.caption(
        "Overview of recorded LogiShield AI security incidents."
    )

    incidents = get_all_incidents()

    # Database columns:
    # 0 = ID
    # 1 = Incident Type
    # 2 = Description
    # 3 = Risk Level
    # 4 = Findings
    # 5 = Recommendations
    # 6 = Status
    # 7 = Created At

    total = len(incidents)

    high = sum(
        1 for item in incidents if item[3] == "HIGH"
    )

    medium = sum(
        1 for item in incidents if item[3] == "MEDIUM"
    )

    low = sum(
        1 for item in incidents if item[3] == "LOW"
    )

    open_count = sum(
        1 for item in incidents if item[6] == "OPEN"
    )

    investigating = sum(
        1 for item in incidents if item[6] == "INVESTIGATING"
    )

    resolved = sum(
        1 for item in incidents if item[6] == "RESOLVED"
    )

    # SECURITY STATISTICS

    st.subheader("Security Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Incidents", total)

    col2.metric("High Risk", high)

    col3.metric("Medium Risk", medium)

    col4.metric("Open Incidents", open_count)

    st.divider()

    # RISK DISTRIBUTION

    st.subheader("Threat Risk Distribution")

    left, right = st.columns(2)

    with left:

        st.markdown("#### Risk Summary")

        risk_values = [
            ("High Risk", high),
            ("Medium Risk", medium),
            ("Low Risk", low)
        ]

        for label, count in risk_values:

            st.write(f"**{label}: {count}**")

            percentage = (
                count / total if total > 0 else 0
            )

            st.progress(percentage)

        if total == 0:

            st.info("No risk data available yet.")

    with right:

        st.markdown("#### Incident Status")

        st.metric("Open", open_count)

        st.metric("Investigating", investigating)

        st.metric("Resolved", resolved)

    st.divider()

    # RECENT INCIDENTS

    st.subheader("Recent Security Incidents")

    if incidents:

        recent_data = []

        for item in incidents[:10]:

            recent_data.append({
                "Incident ID": item[0],
                "Incident Type": item[1],
                "Risk Level": item[3],
                "Status": item[6],
                "Created At": str(item[7])
            })

        st.dataframe(
            recent_data,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No incidents recorded yet. "
            "Start by testing the security modules."
        )

    st.divider()

    # SECURITY MODULE OVERVIEW

    st.subheader("Security Modules")

    module1, module2 = st.columns(2)

    with module1:

        st.markdown("### 📩 Phishing Detection")

        st.write(
            "Analyze suspicious emails, SMS and "
            "delivery-related scam messages."
        )

        st.markdown("### 🔗 URL Analysis")

        st.write(
            "Identify suspicious links and "
            "potential phishing indicators."
        )

        st.markdown("### 🧾 Invoice Security")

        st.write(
            "Check supplier details, duplicate invoices "
            "and bank account mismatches."
        )

    with module2:

        st.markdown("### 🚚 Shipment Monitoring")

        st.write(
            "Identify unusual shipment status changes "
            "and duplicate delivery confirmations."
        )

        st.markdown("### 📋 Incident Management")

        st.write(
            "Record security findings and manage "
            "incident resolution."
        )

    st.success(
        "LogiShield AI security dashboard is ready."
    )


# =====================================================
# 13. PHISHING DETECTION
# =====================================================

elif page == "Phishing Detection":

    st.title("📩 Phishing and Scam Detection")

    st.write(
        "Analyze suspicious emails, SMS and WhatsApp messages."
    )

    with st.form("phishing_form"):

        message = st.text_area(
            "Enter Suspicious Message",
            height=200,
            placeholder=(
                "Paste suspicious email, SMS or "
                "WhatsApp message here..."
            )
        )

        analyze_phishing = st.form_submit_button(
            "🔍 Analyze Message"
        )

    if analyze_phishing:

        if not message.strip():

            st.warning("Please enter a message.")

        else:

            try:

                with st.spinner("Analyzing message..."):

                    result = phishing_agent({
                        "input_text": message
                    })

                analysis = result["phishing_result"]

                st.session_state.phishing_analysis = {
                    "description": message,
                    "result": analysis
                }

                st.success("Phishing analysis completed.")

            except Exception as error:

                st.error(
                    f"Phishing analysis failed: {error}"
                )

    if st.session_state.phishing_analysis:

        data = st.session_state.phishing_analysis

        display_result(data["result"])

        display_save_button(
            "phishing_analysis",
            "Phishing",
            data["description"],
            data["result"]
        )


# =====================================================
# 14. URL ANALYSIS
# =====================================================

elif page == "URL Analysis":

    st.title("🔗 Suspicious URL Analysis")

    st.write(
        "Analyze suspicious links and identify "
        "possible phishing indicators."
    )

    with st.form("url_form"):

        url = st.text_input(
            "Enter URL",
            placeholder="https://example.com"
        )

        analyze_url = st.form_submit_button(
            "🔍 Analyze URL"
        )

    if analyze_url:

        if not url.strip():

            st.warning("Please enter a URL.")

        else:

            try:

                with st.spinner("Analyzing URL..."):

                    result = url_agent({
                        "input_text": url
                    })

                url_result = result["url_result"]

                st.session_state.url_analysis = {
                    "description": url,
                    "result": url_result
                }

                st.success("URL analysis completed.")

            except Exception as error:

                st.error(
                    f"URL analysis failed: {error}"
                )

    if st.session_state.url_analysis:

        data = st.session_state.url_analysis

        display_result(data["result"])

        st.warning(
            "Technical and AI checks identify warning signs. "
            "They do not confirm live website reputation."
        )

        display_save_button(
            "url_analysis",
            "URL",
            data["description"],
            data["result"]
        )


# =====================================================
# 15. INVOICE SECURITY
# =====================================================

elif page == "Invoice Security":

    st.title("🧾 Invoice Fraud Detection")

    st.write(
        "Check invoice information against configured "
        "supplier records."
    )

    with st.form("invoice_form"):

        invoice_number = st.text_input(
            "Invoice Number"
        )

        supplier = st.text_input(
            "Supplier Name"
        )

        bank_account = st.text_input(
            "Bank Account Number"
        )

        amount = st.number_input(
            "Invoice Amount",
            min_value=0.0,
            step=100.0
        )

        analyze_invoice = st.form_submit_button(
            "🔍 Analyze Invoice"
        )

    if analyze_invoice:

        invoice_data = {
            "invoice_number": invoice_number,
            "supplier": supplier,
            "bank_account": bank_account,
            "amount": amount
        }

        try:

            with st.spinner("Checking invoice..."):

                result = invoice_agent({
                    "invoice_data": invoice_data
                })

            invoice_result = result["invoice_result"]

            st.session_state.invoice_analysis = {
                "description": str(invoice_data),
                "result": invoice_result
            }

            st.success("Invoice analysis completed.")

        except Exception as error:

            st.error(
                f"Invoice analysis failed: {error}"
            )

    if st.session_state.invoice_analysis:

        data = st.session_state.invoice_analysis

        display_result(data["result"])

        display_save_button(
            "invoice_analysis",
            "Invoice",
            data["description"],
            data["result"]
        )


# =====================================================
# 16. SHIPMENT MONITORING
# =====================================================

elif page == "Shipment Monitoring":

    st.title("🚚 Shipment Anomaly Detection")

    st.write(
        "Monitor shipment status changes and "
        "identify unusual delivery activities."
    )

    with st.form("shipment_form"):

        tracking_id = st.text_input(
            "Tracking ID"
        )

        previous_status = st.selectbox(
            "Previous Status",
            [
                "created",
                "picked_up",
                "in_transit",
                "out_for_delivery",
                "delivered"
            ]
        )

        current_status = st.selectbox(
            "Current Status",
            [
                "created",
                "picked_up",
                "in_transit",
                "out_for_delivery",
                "delivered"
            ]
        )

        previous_location = st.text_input(
            "Previous Location"
        )

        current_location = st.text_input(
            "Current Location"
        )

        delivery_count = st.number_input(
            "Delivery Confirmation Count",
            min_value=0,
            step=1
        )

        analyze_shipment = st.form_submit_button(
            "🔍 Analyze Shipment"
        )

    if analyze_shipment:

        shipment_data = {
            "tracking_id": tracking_id,
            "previous_status": previous_status,
            "current_status": current_status,
            "previous_location": previous_location,
            "current_location": current_location,
            "delivery_confirmation_count": delivery_count
        }

        try:

            with st.spinner("Monitoring shipment..."):

                result = shipment_agent({
                    "shipment_data": shipment_data
                })

            shipment_result = result["shipment_result"]

            st.session_state.shipment_analysis = {
                "description": str(shipment_data),
                "result": shipment_result
            }

            st.success("Shipment analysis completed.")

        except Exception as error:

            st.error(
                f"Shipment analysis failed: {error}"
            )

    if st.session_state.shipment_analysis:

        data = st.session_state.shipment_analysis

        display_result(data["result"])

        display_save_button(
            "shipment_analysis",
            "Shipment",
            data["description"],
            data["result"]
        )


# =====================================================
# 17. INCIDENT MANAGEMENT
# =====================================================

elif page == "Incident Management":

    st.title("📋 Incident Management")

    st.caption(
        "Review recorded incidents and manage their status."
    )

    incidents = get_all_incidents()

    if incidents:

        st.metric(
            "Total Recorded Incidents",
            len(incidents)
        )

        st.divider()

        for item in incidents:

            with st.expander(
                f"Incident #{item[0]} | "
                f"{item[1]} | Risk: {item[3]}"
            ):

                st.write("**Description:**", item[2])

                st.write("**Risk Level:**", item[3])

                st.write("**Findings:**", item[4])

                st.write("**Recommendations:**", item[5])

                st.write("**Current Status:**", item[6])

                st.write("**Created At:**", item[7])

                allowed_statuses = [
                    "OPEN",
                    "INVESTIGATING",
                    "RESOLVED"
                ]

                current_status = (
                    item[6]
                    if item[6] in allowed_statuses
                    else "OPEN"
                )

                new_status = st.selectbox(
                    "Update Incident Status",
                    allowed_statuses,
                    index=allowed_statuses.index(
                        current_status
                    ),
                    key=f"status_{item[0]}"
                )

                if st.button(
                    "Update Incident",
                    key=f"update_{item[0]}"
                ):

                    try:

                        update_incident_status(
                            item[0],
                            new_status
                        )

                        log_action(
                            "INCIDENT_STATUS_UPDATED",
                            f"Incident {item[0]} changed to {new_status}"
                        )

                        st.success(
                            "Incident status updated successfully."
                        )

                        st.rerun()

                    except Exception as error:

                        st.error(
                            f"Could not update incident: {error}"
                        )

    else:

        st.info(
            "No incidents available. "
            "Run a security analysis and save an incident first."
        )
