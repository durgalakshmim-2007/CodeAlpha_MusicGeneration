
import streamlit as st
import numpy as np
from scipy.io.wavfile import write
import io

st.set_page_config(page_title="AI Music Generator", page_icon="🎵")

st.title("🎵 AI Music Generation")
st.write("Create simple music using computer-generated notes!")

genre = st.selectbox(
    "Choose Music Style",
    ["Happy", "Calm", "Energetic"]
)

duration = st.slider("Music Duration (seconds)", 3, 15, 5)

if st.button("Generate Music 🎶"):

    sample_rate = 44100

    frequencies = {
        "Happy": [261.63, 329.63, 392.00, 523.25],
        "Calm": [220.00, 261.63, 329.63, 392.00],
        "Energetic": [293.66, 369.99, 440.00, 587.33]
    }

    notes = frequencies[genre]
    music = np.array([], dtype=np.float32)

    for i in range(duration):
        frequency = notes[i % len(notes)]
        t = np.linspace(
            0, 1, sample_rate, endpoint=False
        )
        note = 0.5 * np.sin(2 * np.pi * frequency * t)
        music = np.concatenate((music, note))

    audio = np.int16(music * 32767)

    buffer = io.BytesIO()
    write(buffer, sample_rate, audio)
    buffer.seek(0)

    st.success("Your music is ready!")
    st.audio(buffer, format="audio/wav")

    st.download_button(
        "Download Music 🎧",
        data=buffer.getvalue(),
        file_name="AI_Generated_Music.wav",
        mime="audio/wav"
    )
