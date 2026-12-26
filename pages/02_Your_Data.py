
import streamlit as st
import pandas as pd

from src.validation import validate_csv

st.set_page_config(
    page_title="Your Data | Proven Impact",
    page_icon="📁",
    layout="wide"
)

st.title("Your Data")

st.write(
    "Upload your organisation's aggregate recruitment figures."
)

st.info(
    "Do not upload candidate or employee personal information."
)

st.divider()

st.subheader("Upload recruitment data")

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    help="Maximum file size: 2 MB"
)

if uploaded_file is not None:

    df, errors = validate_csv(uploaded_file)

    if errors:

        st.error("Your file could not be accepted.")

        for error in errors:
            st.warning(error)

    else:

        st.success("CSV validation successful!")

        st.subheader("Data Preview")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.metric(
            "Number of records",
            len(df)
        )

        st.metric(
            "Total hires",
            int(df["hires"].sum())
        )

        st.caption(
            "Your uploaded file has been processed in memory. "
            "It has not been saved to disk."
        )
