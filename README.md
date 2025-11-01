# Sora Video Generator

A simple web app to generate videos using OpenAI's Sora API.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file with your OpenAI API key:
```bash
cp .env.example .env
# Edit .env and add your API key
```

3. Run the server:
```bash
python server.py
```

4. Open `index.html` in your browser or visit `http://localhost:8000`

## Usage

1. Enter a text prompt describing the video you want to generate
2. Select model (Sora 2 or Sora 2 Pro)
3. Choose duration (4, 8, or 12 seconds)
4. Select resolution
5. Click "Generate Video"
6. Wait for the video to be generated (polls status automatically)
7. Video will display when ready

## API Endpoints

- `POST /generate` - Create a new video generation job
- `GET /status/<job_id>` - Check the status of a job
