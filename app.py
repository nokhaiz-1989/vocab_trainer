# app.py
import streamlit as st
from gtts import gTTS
import os
from io import BytesIO

# Title
st.title("Pronunciation Tool 🎤")
st.write("Type a word or sentence and hear its pronunciation.")

# Text input
text_input = st.text_input("Enter text here:")

# Language selection
language = st.selectbox("Select language:", ["en", "es", "fr", "de", "ar"])  # English, Spanish, French, German, Arabic

# Button to generate pronunciation
if st.button("Pronounce"):
    if text_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        try:
            # Convert text to speech
            tts = gTTS(text=text_input, lang=language)
            
            # Save to in-memory file
            audio_bytes = BytesIO()
            tts.write_to_fp(audio_bytes)
            audio_bytes.seek(0)

            # Play audio in Streamlit
            st.audio(audio_bytes, format="audio/mp3")
        except Exception as e:
            st.error(f"Error generating pronunciation: {e}")

# Footer
st.markdown("---")
st.markdown("Made with ❤️ using Streamlit and gTTS")
