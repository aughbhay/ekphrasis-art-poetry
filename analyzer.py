import cv2
import numpy as np
from sklearn.cluster import KMeans

def rgb_to_hex(rgb_color):
    """Converts RGB tuple to HEX string."""
    return '#{:02x}{:02x}{:02x}'.format(int(rgb_color[0]), int(rgb_color[1]), int(rgb_color[2]))

def analyze_image_aesthetics(image_path, num_colors=3):
    """
    Reads an image file and extracts key visual & aesthetic properties.
    """
    # 1. Load image using OpenCV
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not find or open image at '{image_path}'")
        
    # Convert BGR (OpenCV default) to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # 2. Measure overall brightness and contrast
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray)  # Scale 0-255
    contrast = np.std(gray)     # Standard deviation of pixel intensities
    
    # Classify lighting mood
    if contrast > 60:
        lighting_mood = "dramatic chiaroscuro with sharp highlights and heavy shadows"
    elif brightness > 160:
        lighting_mood = "high-key, luminous, and soft light"
    else:
        lighting_mood = "subdued, atmospheric, and moody tones"
        
    # 3. Extract dominant color palette using K-Means Clustering
    pixels = img_rgb.reshape(-1, 3)
    
    # Downsample pixels slightly for fast execution
    sample_pixels = pixels[::10]
    
    kmeans = KMeans(n_clusters=num_colors, random_state=42, n_init=10)
    kmeans.fit(sample_pixels)
    
    dominant_rgb = kmeans.cluster_centers_
    hex_colors = [rgb_to_hex(color) for color in dominant_rgb]
    
    return {
        "brightness": round(float(brightness), 2),
        "contrast": round(float(contrast), 2),
        "lighting_mood": lighting_mood,
        "dominant_hex_colors": hex_colors
    }

if __name__ == "__main__":
    # Test run (replace 'test.jpg' with a real image path in your directory)
    sample_path = "test.jpg"
    try:
        results = analyze_image_aesthetics(sample_path)
        print("--- Aesthetic Extraction Successful ---")
        print(f"Lighting Mood: {results['lighting_mood']}")
        print(f"Dominant Colors: {results['dominant_hex_colors']}")
        print(f"Brightness: {results['brightness']} | Contrast: {results['contrast']}")
    except FileNotFoundError as e:
        print(e)
        print("\n--> Drop a sample painting or image into your folder and name it 'test.jpg' to test it!")