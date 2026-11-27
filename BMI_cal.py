import streamlit as st

st.set_page_config(page_title= 'BMI Calculator')

#Sidebar
with st.sidebar:
    st.header("User Input:")
    username=st.text_input("Username","Test")

#Main title
st.title("Welcome to the BMI Calculator:")
st.write(f"Hello{username}, This app is built to calculate your BMI")

#Tabs
tab1,tab2 = st.tabs(["Greetings", "Results"])

with tab1:
    st.subheader("Hi")
    if st.button("Say Aloha"):
        st.success(f"Aloha{username}, please proceed to enter your details.")
        if st.button("Proceed"):
            st.success(f"By pressing proceed, you agree for us to collect your details")
    

with tab2:
    height = st.slider("How tall are you? (in cm)", 50, 220, 150)
    weight = st.slider("How much do you weigh? (in kg)", 10, 150, 50)

    if st.button("Calculate"):
        bmi = weight / ((height / 100) ** 2)
        st.write(f"Here is your BMI: **{bmi:.2f}**")

        if bmi <= 19:
            st.write("You're underweight brutha")
        elif bmi <= 24:
            st.write("Normal woh")
        else:
            st.write("you bigback fuck")
