
import streamlit as st
import json

from agent import classify_maintenance_complaint
from database import (
    initialize_database,
    save_maintenance_result,
    get_all_records
)


# Page configuration
st.set_page_config(
    page_title="Intelligent Maintenance Agent",
    page_icon="🛠️",
    layout="centered"
)


# Initialize database
initialize_database()


# Application title
st.title("🛠️ Intelligent Maintenance Agent")

st.write(
    "Enter an industrial equipment maintenance complaint. "
    "The AI agent will classify the issue and assign priority."
)


# User complaint input
complaint = st.text_area(
    "Maintenance Complaint",
    placeholder="Example: The motor is overheating and making unusual noise.",
    height=120
)


# Process complaint
if st.button("Analyze Complaint", type="primary"):

    if not complaint.strip():

        st.warning("Please enter a maintenance complaint.")

    else:

        try:

            with st.spinner("AI is analyzing the complaint..."):

                result = classify_maintenance_complaint(complaint)

            # Save result to SQL database
            record_id = save_maintenance_result(result)

            st.success("Complaint analyzed and saved successfully!")

            st.subheader("AI Classification Result")

            st.json(result)

            st.write("Database Record ID:", record_id)

        except Exception as error:

            st.error(f"Error: {error}")


# Display previous records
st.divider()

st.subheader("Maintenance History")

records = get_all_records()

if records:

    for record in records:

        with st.expander(
            f"Record #{record[0]} - {record[2]} ({record[3]})"
        ):

            st.write("Complaint:", record[1])
            st.write("Issue Type:", record[2])
            st.write("Priority:", record[3])
            st.write("Explanation:", record[4])
            st.write("Created At:", record[5])

else:

    st.info("No maintenance records available yet.")


# JSON output download
if records:

    history = []

    for record in records:

        history.append({
            "id": record[0],
            "complaint": record[1],
            "issue_type": record[2],
            "priority": record[3],
            "explanation": record[4],
            "created_at": record[5]
        })

    st.download_button(
        label="Download Maintenance History (JSON)",
        data=json.dumps(history, indent=4),
        file_name="maintenance_history.json",
        mime="application/json"
    )
