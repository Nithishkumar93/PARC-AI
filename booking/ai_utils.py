# In booking/ai_utils.py
import requests
import os

def estimate_weight_from_image(image_file):
    # This is a fictional URL for the dimensioning service
    api_url = "https://api.dimensioning-service.com/v1/measure" 
    
    # Securely get the API key from the environment variables
    api_key = os.environ.get("DIMENSIONING_API_KEY")

    if not api_key:
        print("ERROR: API Key not found. Make sure it is set in your .env file.")
        return None

    headers = {"Authorization": f"Bearer {api_key}"}

    try:
        # Send the image file to the API
        response = requests.post(api_url, headers=headers, files={"image": image_file})
        response.raise_for_status()

        # Get the results back in JSON format
        data = response.json()
        
        # Extract the dimensions from the response
        length_cm = data['dimensions']['length_cm']
        width_cm = data['dimensions']['width_cm']
        height_cm = data['dimensions']['height_cm']

        # Calculate volumetric weight and return it
        volumetric_weight = (length_cm * width_cm * height_cm) / 5000
        return volumetric_weight

    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")
        return None