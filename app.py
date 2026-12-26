
import streamlit as st

# =====================================
# PROVEN | IMPACT
# Main Application
# =====================================

st.set_page_config(
    page_title="Proven | Impact",
    page_icon="📊",
    layout="wide"
)

# =====================================
# CUSTOM STYLING
# =====================================

st.markdown("""
<style>
.main-title {
    font-size: 42px;
    font-weight: 700;
    color: #183153;
}

.subtitle {
    font-size: 19px;
    color: #526579;
}

.hero {
    padding: 30px;
    border-radius: 12px;
    background-color: #eef3f9;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("PROVEN | IMPACT")

st.sidebar.caption(
    "Discover talent. Not applicants."
)

st.sidebar.divider()

st.sidebar.write(
    "Workforce economics calculator"
)

# =====================================
# HOMEPAGE
# =====================================

st.markdown(
    '<div class="main-title">Proven | Impact</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Make the business case for discovering international talent.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

# Hero section

st.markdown("""
<div class="hero">

<h3>Understand the true cost of recruitment.</h3>

<p>
Discover how much your organisation spends recruiting
technical professionals.
</p>

<p>
Compare conventional recruitment with discovering
pre-vetted STEM talent through Proven.
</p>

</div>
""", unsafe_allow_html=True)

st.write("")

# =====================================
# APPLICATION OPTIONS
# =====================================

col1, col2 = st.columns(2)

with col1:

    st.subheader("Free Snapshot")

    st.write(
        "Get an initial estimate of recruitment costs."
    )

    if st.button(
        "Start Free Snapshot",
        key="home_free_snapshot",
        use_container_width=True
    ):

        st.switch_page(
            "pages/01_Free_Snapshot.py"
        )


with col2:

    st.subheader("Organisational Assessment")

    st.write(
        "Explore recruitment costs, scenarios and risks."
    )

    st.button(
        "Full Assessment",
        key="home_full_assessment",
        disabled=True,
        use_container_width=True
    )

# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "Proven | Impact · Chicago Education Advocacy Cooperative"
)

st.caption(
    "Results are estimates based on employer-provided "
    "figures and stated assumptions."
)
