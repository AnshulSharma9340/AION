from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from openai import OpenAI
import os

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)  # Allow frontend to connect

# Initialize NVIDIA client
client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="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"  # Replace with your actual API key
)

# Serve the HTML file at root
@app.route('/')
def serve_index():
    return send_from_directory('.', 'index.html')

# Serve any other static files (if needed)
@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        # Get message from request
        data = request.get_json()
        messages = data.get('messages', [])
        
        # Add system message (optional)
        # messages.insert(0, {"role": "system", "content": "You are a helpful assistant."})
        
        # Call NVIDIA API
        completion = client.chat.completions.create(
            model="google/gemma-2-2b-it",
            messages=messages,
            temperature=0.2,
            top_p=0.7,
            max_tokens=1024
        )
        
        # Get response
        response = completion.choices[0].message.content
        
        return jsonify({'response': response})
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)