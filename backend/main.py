import os
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from google import genai
from google.genai import types

# Set the path to the React build folder (dist)
dist_path = os.path.join(os.getcwd(), 'dist')

app = Flask(__name__, static_folder=dist_path, static_url_path='/')
CORS(app)

# Initialize Gemini Client
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# 1. API Endpoint for Instagram Data (AI-Powered Search)
@app.route('/api/instagram/<username>')
def get_instagram_user(username):
    try:
        # Use Gemini Search Grounding to find the data
        # This avoids the "login wall" and session files
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=f"Find the current Instagram profile statistics for the user '{username}'. I need followers, following, posts, full name, and profile pic URL.",
            config=types.GenerateContentConfig(
                tools=[types.Tool(google_search=types.GoogleSearch())],
                response_mime_type="application/json",
                response_schema={
                    "type": "OBJECT",
                    "properties": {
                        "username": {"type": "STRING"},
                        "followers": {"type": "NUMBER"},
                        "following": {"type": "NUMBER"},
                        "posts": {"type": "NUMBER"},
                        "full_name": {"type": "STRING"},
                        "profile_pic_url": {"type": "STRING"},
                    },
                    "required": ["username", "followers", "following", "posts", "full_name"],
                },
            ),
        )
        
        # Parse the JSON response
        import json
        data = json.loads(response.text)
        
        # Ensure we have a profile pic fallback
        if not data.get("profile_pic_url"):
            data["profile_pic_url"] = f"https://picsum.photos/seed/{username}/200/200"
            
        return jsonify(data)
        
    except Exception as e:
        print(f"Gemini Python Error for {username}: {e}")
        # Fallback to mock data if search fails
        return jsonify({
            "username": username,
            "followers": 1234567,
            "following": 456,
            "posts": 89,
            "full_name": f"{username} (Mock)",
            "profile_pic_url": f"https://picsum.photos/seed/{username}/200/200",
            "warning": "AI Search failed. Using mock data."
        })

# 2. Serve the React Frontend
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    else:
        return send_from_directory(app.static_folder, 'index.html')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=3000)
