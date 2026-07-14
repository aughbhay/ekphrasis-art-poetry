import os
import base64
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def analyze_image_semantics(image_path):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("Missing GROQ_API_KEY in .env file.")

    client = Groq(api_key=api_key)
    base64_image = encode_image(image_path)

    prompt = """
    You are an expert art critic and cinematographer. Analyze this image and provide a concise response with:
    1. subject: Main subjects/objects in the scene.
    2. atmosphere: Emotional mood or vibe (e.g., nostalgic, desolate, triumphant, serene).
    3. artistic_style: Visual style (e.g., impressionistic oil painting, chiaroscuro sketch, cinematic film still).
    4. sensory_details: Texture, light quality, or implicit sound/smell (e.g., rough canvas, crackling fire, sea breeze).

    Keep descriptions rich, visual, and brief.
    """

    response = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ]
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    test_image = "test.jpg"
    try:
        print("Analyzing semantic art details via Groq...")
        description = analyze_image_semantics(test_image)
        print("\n--- Visual & Semantic Description ---")
        print(description)
    except Exception as e:
        print(f"Error: {e}")