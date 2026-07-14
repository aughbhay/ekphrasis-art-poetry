import os
import streamlit as st
from PIL import Image
from poetry_generator import generate_ekphrastic_poem, generate_audio_voiceover

st.set_page_config(page_title="Ekphrasis Engine", layout="wide")

st.title("🎨 Ekphrasis: Art-to-Poetry & Audio Engine")
st.write("Upload any artwork, film still, or photograph to transform its visual DNA into poetry and audio.")

# Sidebar Controls
st.sidebar.header("Poetic Controls")
poetic_style = st.sidebar.selectbox(
    "Choose Poetic Style:",
    ["Free Verse", "Sonnet", "Haiku", "Cinematic Film Voiceover", "Beat Poetry"]
)

# File Uploader
uploaded_file = st.file_uploader("Upload an Image (JPG, PNG, JPEG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Save uploaded file locally as temporary file
    temp_image_path = "temp_uploaded_image.jpg"
    with open(temp_image_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Create two columns layout
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Uploaded Image")
        st.image(temp_image_path, use_column_width=True)

    with col2:
        st.subheader("Generated Output")
        
        if st.button("✨ Generate Poem & Voiceover"):
            with st.spinner("Analyzing colors, scene semantics, and synthesizing poetry..."):
                # Run Pipeline
                result = generate_ekphrastic_poem(temp_image_path, poetic_style=poetic_style)
                poem_text = result["poem"]
                aesthetics = result["aesthetics"]
                
                # Render Color Palette Swatches
                st.write("**Extracted Color Palette:**")
                color_cols = st.columns(len(aesthetics['dominant_hex_colors']))
                for idx, hex_code in enumerate(aesthetics['dominant_hex_colors']):
                    color_cols[idx].markdown(
                        f"<div style='background-color:{hex_code}; height:40px; border-radius:5px; text-align:center; color:#fff; font-weight:bold;'>{hex_code}</div>",
                        unsafe_allow_html=True
                    )
                
                st.write(f"**Lighting Mood:** {aesthetics['lighting_mood']}")
                st.markdown("---")
                
                # Display Generated Poem
                st.markdown("### 📜 Poem")
                st.write(poem_text)
                
                # Generate and Embed Audio Voiceover
                st.markdown("---")
                st.markdown("### 🔊 Audio Voiceover")
                audio_file = generate_audio_voiceover(poem_text)
                st.audio(audio_file, format="audio/mp3")