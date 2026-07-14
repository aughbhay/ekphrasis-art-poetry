from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import shutil
import os

# Import your existing functions from poetry_generator.py
from poetry_generator import generate_ekphrastic_poem, generate_audio_voiceover

app = FastAPI()

# Enable CORS so Next.js (port 3000) can talk to FastAPI (port 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/generate")
async def generate_poem_api(
    file: UploadFile = File(...),
    poetic_style: str = Form("Free Verse")
):
    temp_path = f"temp_{file.filename}"
    
    # Save uploaded file temporarily
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    try:
        # Call your existing poetry generation function
        poem_result = generate_ekphrastic_poem(temp_path, poetic_style=poetic_style)
        
        # Ensure poem_text is a string
        if isinstance(poem_result, dict):
            poem_text = poem_result.get("poem", "")
        else:
            poem_text = str(poem_result)

        # Generate audio voiceover file
        generate_audio_voiceover(poem_text, output_filename="temp_audio.mp3")
        
        return {
            "poem": poem_text,
            "audio_url": "/api/audio"
        }
    except Exception as e:
        print("Backend Error:", str(e))
        return {"error": str(e)}, 500
    finally:
        # Clean up temporary uploaded image
        if os.path.exists(temp_path):
            os.remove(temp_path)

@app.get("/api/audio")
async def get_audio():
    return FileResponse("temp_audio.mp3", media_type="audio/mp3")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)