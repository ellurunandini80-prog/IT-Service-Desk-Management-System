import streamlit as st
import requests
import pandas as pd

# ==================================================
# CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="IT Service Desk",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://localhost:5678/webhook/admin-tickets"
UPDATE_URL = "http://localhost:5678/webhook/update-ticket-status"

# ==================================================
# PREMIUM UI DESIGN
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f5f7fb;
    color: #17243b;
}

[data-testid="stSidebar"] {
    background: #101b33;
}

[data-testid="stSidebar"] * {
    color: #f8fafc !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #cbd5e1 !important;
}

.main-header {
    font-size: 30px;
    font-weight: 800;
    color: #14213d;
    letter-spacing: -0.8px;
}

.sub-header {
    color: #718096;
    font-size: 14px;
    margin-bottom: 25px;
}

.section-heading {
    font-size: 20px;
    font-weight: 700;
    color: #17243b;
    margin-top: 15px;
    margin-bottom: 15px;
}

.kpi-card {
    background: #ffffff;
    border: 1px solid #e7edf5;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.035);
}

.kpi-label {
    color: #718096;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.kpi-value {
    color: #14213d;
    font-size: 30px;
    font-weight: 800;
    margin-top: 10px;
}

.kpi-icon {
    font-size: 21px;
}

div[data-testid="stButton"] button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 40px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #e5eaf2;
    border-radius: 12px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border: 1px solid #e7edf5;
    border-radius: 12px;
}

hr {
    border-color: #e5eaf2;
}

.footer {
    color: #94a3b8;
    font-size: 12px;
    text-align: center;
    padding: 25px 0 10px 0;
}
</style>
""", unsafe_allow_html=True)

# ==================================================
# DATA FUNCTIONS
# ==================================================

@st.cache_data(ttl=15)
def fetch_tickets():
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()
    data = response.json()

    if isinstance(data, list):
        records = data
    elif isinstance(data, dict):
        records = data.get("data", data.get("items", []))
        if not records and data.get("ticket_id"):
            records = [data]
    else:
        records = []

    return pd.DataFrame(records)


def refresh_data():
    st.cache_data.clear()
    st.rerun()


def update_ticket(ticket_id, new_status):
    response = requests.post(
        UPDATE_URL,
        json={
            "ticket_id": ticket_id,
            "new_status": new_status
        },
        timeout=20
    )
    response.raise_for_status()
    return response.json()


# ==================================================
# CLEAN SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## 🛡️ IT SERVICE DESK")
    st.caption("ENTERPRISE ADMIN PORTAL")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Ticket Management",
            "Analytics",
            "Settings"
        ],
        label_visibility="collapsed"
    )

# ==================================================
# HEADER
# ==================================================

st.markdown(
    '<div class="main-header">IT Service Desk Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-header">'
    'Centralized employee support and IT operations management'
    '</div>',
    unsafe_allow_html=True
)

# ==================================================
# LOAD TICKETS
# ==================================================

try:
    df = fetch_tickets()

except Exception as error:
    st.error(f"Unable to connect to the ticket service: {error}")
    st.info(
        "Please check that Docker, n8n and the Admin Management "
        "workflow are running."
    )
    st.stop()

if df.empty:
    st.warning("No ticket records are currently available.")
    if st.button("Refresh Data"):
        refresh_data()
    st.stop()

# Normalize fields

for column in ["status", "priority", "department", "category"]:
    if column in df.columns:
        df[column] = (
            df[column]
            .fillna("UNKNOWN")
            .astype(str)
            .str.upper()
            .str.strip()
        )

# ==================================================
# KPI VALUES
# ==================================================

total = len(df)

open_count = (
    (df["status"] == "OPEN").sum()
    if "status" in df.columns else 0
)

progress_count = (
    (df["status"] == "IN PROGRESS").sum()
    if "status" in df.columns else 0
)

resolved_count = (
    (df["status"] == "RESOLVED").sum()
    if "status" in df.columns else 0
)

# ==================================================
# OVERVIEW PAGE
# ==================================================

if page == "Overview":

    st.markdown(
        '<div class="section-heading">Operations Overview</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Monitor the current status of employee support requests."
    )

    c1, c2, c3, c4 = st.columns(4)

    cards = [
        (c1, "🎫", "TOTAL TICKETS", total),
        (c2, "📩", "OPEN TICKETS", open_count),
        (c3, "⚙️", "IN PROGRESS", progress_count),
        (c4, "✅", "RESOLVED", resolved_count)
    ]

    for col, icon, label, value in cards:
        with col:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">{icon}</div>
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    left, right = st.columns(2)

    with left:
        st.markdown("### Ticket Status Distribution")
        if "status" in df.columns:
            st.bar_chart(df["status"].value_counts())

    with right:
        st.markdown("### Department Workload")
        if "department" in df.columns:
            st.bar_chart(df["department"].value_counts())

    st.divider()

    st.markdown("### Recent Support Tickets")

    recent_columns = [
        "ticket_id",
        "employee_name",
        "department",
        "priority",
        "status"
    ]

    available = [
        c for c in recent_columns if c in df.columns
    ]

    st.dataframe(
        df[available].head(8),
        use_container_width=True,
        hide_index=True
    )

    if st.button("↻ Refresh Dashboard"):
        refresh_data()

# ==================================================
# TICKET MANAGEMENT PAGE
# ==================================================

elif page == "Ticket Management":

    st.markdown("### Ticket Management")

    st.caption(
        "Search, filter and manage employee support requests."
    )

    search = st.text_input(
        "🔎 Search Tickets",
        placeholder="Enter ticket ID or employee name"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        statuses = (
            ["All"] + sorted(df["status"].dropna().unique().tolist())
            if "status" in df.columns else ["All"]
        )
        status_filter = st.selectbox(
            "Filter by Status", statuses
        )

    with col2:
        priorities = (
            ["All"] + sorted(df["priority"].dropna().unique().tolist())
            if "priority" in df.columns else ["All"]
        )
        priority_filter = st.selectbox(
            "Filter by Priority", priorities
        )

    with col3:
        departments = (
            ["All"] + sorted(df["department"].dropna().unique().tolist())
            if "department" in df.columns else ["All"]
        )
        department_filter = st.selectbox(
            "Filter by Department", departments
        )

    filtered = df.copy()

    if search:
        search_columns = [
            c for c in [
                "ticket_id",
                "employee_name",
                "employee_email"
            ]
            if c in filtered.columns
        ]

        if search_columns:
            mask = filtered[search_columns].astype(str).apply(
                lambda col: col.str.contains(
                    search,
                    case=False,
                    na=False
                )
            ).any(axis=1)

            filtered = filtered[mask]

    if status_filter != "All" and "status" in filtered.columns:
        filtered = filtered[
            filtered["status"] == status_filter
        ]

    if priority_filter != "All" and "priority" in filtered.columns:
        filtered = filtered[
            filtered["priority"] == priority_filter
        ]

    if department_filter != "All" and "department" in filtered.columns:
        filtered = filtered[
            filtered["department"] == department_filter
        ]

    st.markdown("### Support Ticket Records")

    display_columns = [
        c for c in [
            "ticket_id",
            "employee_name",
            "employee_email",
            "department",
            "issue",
            "priority",
            "status",
            "assigned_team"
        ]
        if c in filtered.columns
    ]

    st.dataframe(
        filtered[display_columns],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Displaying {len(filtered)} of {total} tickets."
    )

    st.divider()

    st.markdown("### Update Ticket Status")

    st.caption(
        "Change the status of an existing support request."
    )

    if "ticket_id" in filtered.columns and not filtered.empty:

        selected_ticket = st.selectbox(
            "Select Ticket ID",
            filtered["ticket_id"].dropna().astype(str).tolist()
        )

        selected_row = filtered[
            filtered["ticket_id"].astype(str) == selected_ticket
        ].iloc[0]

        current_status = str(
            selected_row.get("status", "UNKNOWN")
        ).upper()

        st.info(
            f"Employee: {selected_row.get('employee_name', 'N/A')} "
            f"| Current Status: {current_status}"
        )

        allowed_statuses = [
            "OPEN",
            "IN PROGRESS",
            "RESOLVED"
        ]

        new_status = st.selectbox(
            "Choose New Status",
            allowed_statuses,
            index=(
                allowed_statuses.index(current_status)
                if current_status in allowed_statuses else 0
            )
        )

        if st.button(
            "Update Ticket Status",
            type="primary"
        ):

            if new_status == current_status:
                st.warning(
                    "The ticket already has this status. "
                    "Choose a different status."
                )
            else:
                try:
                    result = update_ticket(
                        selected_ticket,
                        new_status
                    )

                    if (
                        isinstance(result, dict)
                        and result.get("success") is False
                    ):
                        st.error(
                            result.get(
                                "message",
                                "Ticket update failed."
                            )
                        )
                    else:
                        st.success(
                            "Ticket status updated successfully!"
                        )
                        st.cache_data.clear()
                        st.rerun()

                except Exception as error:
                    st.error(
                        f"Unable to update ticket: {error}"
                    )

    else:
        st.info(
            "No tickets match the selected filters."
        )

    if st.button("↻ Refresh Tickets"):
        refresh_data()

# ==================================================
# ANALYTICS PAGE
# ==================================================

elif page == "Analytics":

    st.markdown("### Service Desk Analytics")

    st.caption(
        "Insights into support demand and ticket distribution."
    )

    a, b = st.columns(2)

    with a:
        st.markdown("#### Priority Distribution")
        if "priority" in df.columns:
            st.bar_chart(df["priority"].value_counts())

    with b:
        st.markdown("#### Department Workload")
        if "department" in df.columns:
            st.bar_chart(df["department"].value_counts())

    st.divider()

    st.markdown("### Ticket Status Summary")

    if "status" in df.columns:
        summary = (
            df["status"]
            .value_counts()
            .rename_axis("Status")
            .reset_index(name="Ticket Count")
        )

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )

    st.markdown("### Overall Service Desk Performance")

    m1, m2, m3 = st.columns(3)

    m1.metric("Total Tickets", total)
    m2.metric("Open Tickets", open_count)
    m3.metric("Resolved Tickets", resolved_count)

# ==================================================
# SETTINGS PAGE
# ==================================================

elif page == "Settings":

    st.markdown("### Dashboard Settings")

    st.caption(
        "Integration and system information."
    )

    st.markdown("#### Backend Integration")

    st.markdown("**Admin Management API**")
    st.code(API_URL, language="text")

    st.markdown("**Ticket Status Update API**")
    st.code(UPDATE_URL, language="text")

    st.divider()

    st.markdown("#### Technology Stack")

    tech1, tech2 = st.columns(2)

    with tech1:
        st.markdown("""
        **Frontend**
        - Streamlit

        **Automation**
        - n8n
        """)

    with tech2:
        st.markdown("""
        **Database**
        - PostgreSQL

        **Notifications**
        - Gmail
        """)

    st.divider()

    st.markdown("#### System Information")

    s1, s2 = st.columns(2)

    s1.metric("Total Records", total)
    s2.success("Backend integration configured")

    if st.button("↻ Refresh Data"):
        refresh_data()

# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    IT Service Desk Management System |
    Built with Streamlit, n8n and PostgreSQL
</div>
""", unsafe_allow_html=True)
