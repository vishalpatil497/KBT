import streamlit as st

st.set_page_config(page_title="Simple Contact Form", layout="centered")

st.title("Simple Contact Form")

st.write("A minimal contact form — enter your name, email and a short message.")

with st.form("simple_contact"):
	name = st.text_input("Name")
	email = st.text_input("Email")
	age = st.number_input("Age", min_value=0, max_value=120, step=1)
	message = st.text_area("Message")
	submitted = st.form_submit_button("Send")

if submitted:
	if "submissions" not in st.session_state:
		st.session_state.submissions = []
	st.session_state.submissions.append({"name": name, "email": email, "age": age, "message": message})
	st.success("Thanks — your message was sent.")

if st.session_state.get("submissions"):
	st.markdown("### Recent messages")
	for i, s in enumerate(reversed(st.session_state.submissions[-5:]), 1):
		age_display = f" — Age: {s['age']}" if s.get('age') is not None else ""
		st.write(f"{i}. {s['name']} — {s['email']}{age_display}")

st.markdown("---")
st.info("Run: `streamlit run App6.py`")