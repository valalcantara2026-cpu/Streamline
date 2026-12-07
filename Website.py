
import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="My First Website",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================
st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fa;
    }

    .main-title {
        font-size: 42px;
        font-weight: bold;
        color: #1B5E20;
        text-align: center;
    }

    .subtitle {
        font-size: 18px;
        color: #555555;
        text-align: center;
    }

    .footer {
        text-align: center;
        color: gray;
        font-size: 14px;
    }

    [data-testid="stSidebar"] {
        background-color: #e8f5e9;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================
st.sidebar.title("🌐 MY WEBSITE")
st.sidebar.write("Welcome to my website!")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "About", "Services", "Contact"]
)


# ==========================================
# HOME PAGE
# ==========================================
if page == "Home":

    st.markdown(
        '<p class="main-title">Welcome to My Website</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">A website developed using Python and Streamlit</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.image(
        "https://images.unsplash.com/photo-1498050108023-c5249f4df085",
        caption="Building Digital Solutions with Python",
        width="stretch"
    )

    st.subheader("Explore Our Website")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("🏠 HOME")
        st.write("Explore the main page of our website.")

    with col2:
        st.success("📖 ABOUT")
        st.write("Learn more about our website.")

    with col3:
        st.warning("🛠️ SERVICES")
        st.write("Discover the services we offer.")


# ==========================================
# ABOUT PAGE
# ==========================================
elif page == "About":

    st.title("📖 About Us")

    st.write("""
    Welcome to our website!

    This platform was developed using Python and Streamlit.

    It demonstrates how Python can be used to create
    interactive websites without extensive knowledge
    of HTML, CSS, or JavaScript.
    """)

    st.divider()

    st.subheader("Our Mission")

    st.write("""
    To develop accessible, innovative, and
    user-friendly digital solutions.
    """)


# ==========================================
# SERVICES PAGE
# ==========================================
elif page == "Services":

    st.title("🛠️ Our Services")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("💻 Web Development")
        st.write("Creating interactive websites.")

    with col2:
        st.subheader("📊 Data Analysis")
        st.write("Analyzing and visualizing data using Python.")

    st.divider()

    st.subheader("Available Technologies")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Pandas")
    st.write("- Matplotlib")
    st.write("- NumPy")


# ==========================================
# CONTACT PAGE
# ==========================================
elif page == "Contact":

    st.title("📩 Contact Us")

    st.write("Send us a message using the form below.")

    with st.form("contact_form"):

        name = st.text_input("Full Name")

        email = st.text_input("Email Address")

        message = st.text_area("Your Message")

        submitted = st.form_submit_button("Submit Message")

        if submitted:

            if name and email and message:

                st.success("Thank you! Your message has been submitted.")

                st.write("### Submission Details")
                st.write("Name:", name)
                st.write("Email:", email)
                st.write("Message:", message)

            else:
                st.error("Please complete all fields.")


# ==========================================
# FOOTER
# ==========================================
st.divider()

st.markdown(
    '<p class="footer">© 2026 My Website | Developed using Python and Streamlit</p>',
    unsafe_allow_html=True
)
