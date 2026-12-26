
import streamlit as st
from main import ContactBook

# Page configuration
st.set_page_config(
    page_title="Contact Book App",
    page_icon="📒",
    layout="wide"
)

# Initialize backend
if "book" not in st.session_state:
    st.session_state.book = ContactBook()

book = st.session_state.book

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}
.block-container {
    padding-top: 2rem;
}
[data-testid="stMetric"] {
    background-color: #202938;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# Application header
st.title("📒 Contact Book App")
st.subheader("Manage your contacts in one place.")
st.caption("Add • Search • Update • Delete • Organize")

st.divider()

# Sidebar navigation
st.sidebar.title("📱 Navigation")

page = st.sidebar.radio(
    "Select Option",
    [
        "Dashboard",
        "Add Contact",
        "View Contacts",
        "Search Contact",
        "Update Contact",
        "Delete Contact"
    ]
)

st.sidebar.divider()
st.sidebar.info("Stay connected. Manage your contacts easily!")

# Dashboard
if page == "Dashboard":

    st.header("🏠 Dashboard")

    contacts = book.view_contacts()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Contacts", len(contacts))

    with col2:
        st.metric(
            "Saved Emails",
            sum(1 for c in contacts if c["email"])
        )

    with col3:
        st.metric(
            "Saved Addresses",
            sum(1 for c in contacts if c["address"])
        )

    st.divider()

    st.subheader("📋 Recent Contacts")

    if contacts:
        for contact in contacts[-5:][::-1]:
            with st.container(border=True):
                st.write("👤", contact["name"])
                st.write("📞", contact["phone"])
                st.write("📧", contact["email"] or "Not provided")
    else:
        st.info("No contacts available. Add your first contact!")

# Add Contact
elif page == "Add Contact":

    st.header("➕ Add New Contact")

    with st.form("add_contact_form"):

        name = st.text_input("Full Name")
        phone = st.text_input("Phone Number")
        email = st.text_input("Email Address")
        address = st.text_area("Address")

        submitted = st.form_submit_button(
            "Save Contact",
            use_container_width=True
        )

        if submitted:

            success, message = book.add_contact(
                name, phone, email, address
            )

            if success:
                st.success(message)
            else:
                st.error(message)

# View Contacts
elif page == "View Contacts":

    st.header("📋 All Contacts")

    contacts = book.view_contacts()

    st.write(f"Total Contacts: {len(contacts)}")

    if contacts:

        for i, contact in enumerate(contacts, start=1):

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:
                    st.subheader(f"{i}. {contact['name']}")
                    st.write("📞", contact["phone"])
                    st.write("📧", contact["email"] or "Not provided")
                    st.write("🏠", contact["address"] or "Not provided")

                with col2:
                    st.write("Contact")

    else:
        st.info("No contacts found.")

# Search Contact
elif page == "Search Contact":

    st.header("🔍 Search Contact")

    keyword = st.text_input(
        "Enter name or phone number"
    )

    if keyword:

        results = book.search_contact(keyword)

        if results:

            st.success(f"{len(results)} contact(s) found.")

            for contact in results:

                with st.container(border=True):
                    st.subheader(contact["name"])
                    st.write("📞", contact["phone"])
                    st.write("📧", contact["email"] or "Not provided")
                    st.write("🏠", contact["address"] or "Not provided")

        else:
            st.warning("No matching contacts found.")

# Update Contact
elif page == "Update Contact":

    st.header("✏️ Update Contact")

    contacts = book.view_contacts()

    if contacts:

        selected = st.selectbox(
            "Select Contact",
            contacts,
            format_func=lambda c: f"{c['name']} ({c['phone']})"
        )

        with st.form("update_contact_form"):

            name = st.text_input(
                "Full Name",
                value=selected["name"]
            )

            phone = st.text_input(
                "Phone Number",
                value=selected["phone"]
            )

            email = st.text_input(
                "Email Address",
                value=selected["email"]
            )

            address = st.text_area(
                "Address",
                value=selected["address"]
            )

            submitted = st.form_submit_button(
                "Update Contact",
                use_container_width=True
            )

            if submitted:

                success, message = book.update_contact(
                    selected["phone"],
                    name,
                    phone,
                    email,
                    address
                )

                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)

    else:
        st.info("No contacts available to update.")

# Delete Contact
elif page == "Delete Contact":

    st.header("🗑️ Delete Contact")

    contacts = book.view_contacts()

    if contacts:

        selected = st.selectbox(
            "Select Contact to Delete",
            contacts,
            format_func=lambda c: f"{c['name']} ({c['phone']})"
        )

        st.warning(
            f"You are about to delete {selected['name']}."
        )

        if st.button(
            "Delete Contact",
            type="primary",
            use_container_width=True
        ):

            success, message = book.delete_contact(
                selected["phone"]
            )

            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)

    else:
        st.info("No contacts available to delete.")

# Footer
st.divider()
st.caption("© 2026 Contact Book App | Built with Python & Streamlit")
