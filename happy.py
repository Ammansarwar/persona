import streamlit as st
from datetime import datetime

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(page_title="Birthday Surprise 🎉", page_icon="🎂", layout="centered")

# ---------------------------
# Custom CSS Styling
# ---------------------------
st.markdown("""
<style>
body {
    background-color: #fff0f5;
}
.title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    color: #ff4b6e;
}
.card {
    background-color: white;
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>🎂 Birthday Surprise App 🎂</div>", unsafe_allow_html=True)
st.write("")

# ---------------------------
# Countdown Section
# ---------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.subheader("⏳ Birthday Countdown")

birthday = st.date_input("Select Birthday Date")

now = datetime.now()
birthday_dt = datetime.combine(birthday, datetime.min.time())

if birthday_dt < now:
    birthday_dt = birthday_dt.replace(year=now.year + 1)

time_left = birthday_dt - now

st.write(f"🎉 **Days left:** {time_left.days}")
st.write(f"⏰ **Hours left:** {time_left.seconds // 3600}")

st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------
# Letter Section
# ---------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.subheader("💌 Personalized Message")

name = st.text_input("Enter Name")

if name:
    st.markdown(f"""
    <div style="
        background: linear-gradient(to right, #ffdde1, #ee9ca7);
        padding:20px;
        border-radius:15px;
        font-size:20px;
        color:black;">
    Dear {name} 💖,<br><br>
    Wishing you a magical birthday filled with happiness, love, and success! 🎉🎂✨<br>
    May all your dreams come true 🌸
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------
# Image Section
# ---------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.subheader("📸 Birthday Moment")
st.image("birthday_image.jpg", use_container_width=True)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------
# Surprise Gift + Music
# ---------------------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.subheader("🎁 Open Your Surprise")

if st.button("Click to Open Gift 🎁"):
    st.balloons()
    st.success("Surprise!!! 🎉 You are truly special! 💖")

    audio_file = open("happy_birthday.mp3", "rb")
    audio_bytes = audio_file.read()
    st.audio(audio_bytes, format="audio/mp3")

st.markdown("</div>", unsafe_allow_html=True)
