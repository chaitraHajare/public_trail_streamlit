import streamlit as st

# Set the title for the browser tab and the app
st.set_page_config(page_title="Greeting App", page_icon="👋")

# Add a title to the app's main page
st.title("Welcome to My First Streamlit App!")

# Display the main greeting text
st.header("Hi there, how you doing?")

# Add a little extra flair with a divider and more text
st.divider()
st.write("This is running live from the Streamlit Community Cloud. Pretty cool, right?")

# Add an interactive element
if st.button("Click me for a surprise!"):
    st.balloons()
    st.success("You found the surprise! 🎉")
