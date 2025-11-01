#!/usr/bin/env python3
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(dotenv_path='/Users/ryancarson/projects/sora/.env')

app = Flask(__name__)
CORS(app)

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("ERROR: OPENAI_API_KEY not found in environment")
    print("Make sure you have a .env file with OPENAI_API_KEY=your-key")
    exit(1)

client = OpenAI(api_key=api_key)

@app.route('/generate', methods=['POST'])
def generate_video():
    try:
        data = request.json
        prompt = data.get('prompt')
        model = data.get('model', 'sora-2')
        size = data.get('size', '1280x720')
        seconds = data.get('seconds', '8')
        
        if not prompt:
            return jsonify({'error': 'Prompt is required'}), 400
        
        response = client.videos.create(
            model=model,
            prompt=prompt,
            size=size,
            seconds=seconds
        )
        
        return jsonify({
            'job_id': response.id,
            'status': response.status,
            'model': model
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/status/<job_id>', methods=['GET'])
def get_status(job_id):
    try:
        job = client.videos.retrieve(job_id)
        
        response_data = {
            'status': job.status,
            'job_id': job_id
        }
        
        if job.status == 'completed':
            # For completed videos, provide download endpoint
            response_data['video_url'] = f'/download/{job_id}'
        elif job.status == 'failed':
            response_data['error'] = str(job.error) if job.error else 'Unknown error'
        
        return jsonify(response_data)
    
    except Exception as e:
        print(f"ERROR in get_status: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/download/<job_id>', methods=['GET'])
def download_video(job_id):
    try:
        content = client.videos.download_content(job_id)
        from flask import Response
        return Response(content, mimetype='video/mp4')
    except Exception as e:
        print(f"ERROR in download_video: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Starting Sora Video Generator Server...")
    print("Make sure OPENAI_API_KEY is set in your .env file")
    app.run(host='0.0.0.0', port=8000, debug=True)
