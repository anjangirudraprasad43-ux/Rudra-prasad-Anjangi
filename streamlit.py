
import streamlit as st
import pandas as pd
import numpy as np
import time



st.title("5 Minute Engineering Course")
st.header("5 Minute Course")
st.subheader("Start of the Course")

st.write("Write anything through paragraph")
st.markdown("**Markdown words**")
st.caption("Slightly lighter colored words")

=
st.image(r"C:\Users\rudra\OneDrive\Pictures\Gemini_Generated_Image_ebk89febk89febk8.png")

st.video(r"C:\Users\rudra\Downloads\vedanshi.mp4")


st.checkbox("Checkbox")
st.button("Click Button")

st.radio(
    "Pick your city",
    ["Hyderabad", "Bengaluru", "Jaipur"]
)

st.selectbox(
    "Pick your city",
    ["Hyderabad", "Bengaluru", "Jaipur"]
)

st.multiselect(
    "Pick your favourite sports",
    ["Cricket", "Hockey", "Football"]
)

st.slider("Your marks", 0, 100)

st.select_slider(
    "Performance",
    ["Bad", "Average", "Excellent"]
)




on = st.toggle("Feature activated button")

if on:
    st.write("Feature activated!")



number = st.number_input("Enter a number")
st.write("Your number is:", number)

date = st.date_input("Enter your date of birth", value=None)
st.write("Your birthday date is:", date)

alarm_time = st.time_input("Enter your alarm time")
st.write("Your alarm will ring at:", alarm_time)


st.number_input("Enter a number", 0, 100)

st.text_input("Enter your feedback in one word")

st.date_input("Exam date")
st.time_input("Exam time")

st.text_area("Enter your description about web")

st.file_uploader("Upload your file")

st.color_picker("Choose your favourite colour")



st.success("Success")
st.error("Error")
st.warning("Warning")
st.info("Information")

st.exception(RuntimeError("RuntimeError exception"))



st.sidebar.title("Made by Rudra")

st.sidebar.image(
    r"C:\Users\rudra\OneDrive\Pictures\Gemini_Generated_Image_ebk89febk89febk8.png"
)


df = pd.DataFrame(
    np.random.randn(50, 20),
    columns=[f"col {i}" for i in range(20)]
)

st.dataframe(df)

df2 = pd.DataFrame(
    np.random.rand(20, 30),
    columns=[f"col {i}" for i in range(30)]
)

st.table(df2)



col1, col2, col3 = st.columns(3)

col1.metric("Temperature", "73.3 F", "0.4%")
col2.metric("Humidity", "74.8%", "4.5%")
col3.metric("Wind", "23 mph", "-4%")




prompt = st.chat_input("Enter your questions")

if prompt:
    st.write(
        "You asked: " + prompt
    )

--

with st.status("Working..."):

    st.write("Step 2: Let me do some fake work")
    time.sleep(1)

    st.write("Step 3: Let me do some fake work")
    time.sleep(1)

    st.write("Step 4: Let me do some fake work")


st.button("Rerun")



chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["a", "b", "c"]
)

st.bar_chart(chart_data)
st.area_chart(chart_data)
st.scatter_chart(chart_data)
st.line_chart(chart_data)




location = pd.DataFrame({
    "lat": [20.2961],
    "lon": [85.8245]
})

st.map(location)


  