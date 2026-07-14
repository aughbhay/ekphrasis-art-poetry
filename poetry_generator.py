import os
from dotenv import load_dotenv
from groq import Groq
from gtts import gTTS
from analyzer import analyze_image_aesthetics
from vision_engine import analyze_image_semantics

load_dotenv()

def generate_ekphrastic_poem(image_path, poetic_style="Free Verse"):
    """
    Combines computer vision metadata and visual semantics 
    to synthesize a poem using Groq LLM.
    """
    # 1. Gather visual metadata
    aesthetics = analyze_image_aesthetics(image_path)
    semantics = analyze_image_semantics(image_path)
    
    # 2. Build LLM Master Prompt based on style
    prompt = f"""
    You are a master poet and cinematographer. Write an evocative {poetic_style} poem inspired by an artwork.

    Visual Metadata Extracted:
    - Dominant Color Palette (HEX): {', '.join(aesthetics['dominant_hex_colors'])}
    - Lighting & Mood: {aesthetics['lighting_mood']} (Brightness: {aesthetics['brightness']}, Contrast: {aesthetics['contrast']})

    Visual Description & Scene Details:
    {semantics}

    Poetic Guidelines:
    - Style requested: {poetic_style}.
    - Subtly incorporate the color tones, lighting dynamics, and sensory details from the analysis.
    - Avoid directly listing technical stats; weave them into vivid imagery and metaphors.
    - Do NOT add conversational preamble—output ONLY the poem title and poem text.
    """

    api_key = os.getenv("GROQ_API_KEY")
    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    poem_text = response.choices[0].message.content

    return {
        "poem": poem_text,
        "aesthetics": aesthetics,
        "semantics": semantics
    }

def generate_audio_voiceover(text, output_filename="poem_audio.mp3"):
    """
    Converts poem text to speech and saves it as an MP3 file.
    """
    tts = gTTS(text=text, lang='en', slow=False)
    tts.save(output_filename)
    return output_filename