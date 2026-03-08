# 🤖 Billa AI — Vision-Powered Chatbot

An intelligent AI chatbot built with Flask and Google Gemini 1.5 Flash that can analyze images, answer questions about them, and hold natural conversations.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.3-000000?style=for-the-badge&logo=flask&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-1.5_Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)

---

## 📋 Problem Statement

Traditional chatbots are limited to text-only interactions and cannot understand visual context. Users often need to ask questions about images — identifying objects, extracting information, or getting descriptions — but most chatbot solutions require separate tools for image analysis and conversation.

## 💡 Solution Overview

**Billa AI** combines Google's Gemini 1.5 Flash multimodal model with a clean web interface to deliver:

1. **Image Analysis** — Upload any image and get a detailed AI-generated description
2. **Visual Q&A** — Ask follow-up questions about the uploaded image
3. **General Chat** — Converse with the AI even without uploading images

All interactions happen through a single, intuitive chat-style interface.

## ✨ Features

- 🖼️ **Drag-and-drop image upload** with preview
- 🔍 **AI-powered image analysis** using Google Gemini 1.5 Flash
- 💬 **Context-aware Q&A** — ask questions about uploaded images
- 🤝 **General chatbot mode** — works without images too
- 📱 **Fully responsive** — works on desktop and mobile
- ⚠️ **Robust error handling** — graceful fallbacks for API failures
- 🔒 **Secure file handling** — randomized filenames, size limits (16MB), MIME validation

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3.8+, Flask 2.3 |
| **AI Model** | Google Gemini 1.5 Flash (Multimodal) |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Image Processing** | Pillow (PIL) |
| **Session Management** | Flask-Session (filesystem-based) |
| **Environment** | python-dotenv |

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────┐
│                    Client Browser                │
│  ┌──────────────┐    ┌────────────────────────┐  │
│  │ Image Upload  │    │   Chat Interface       │  │
│  └──────┬───────┘    └──────────┬─────────────┘  │
└─────────┼───────────────────────┼────────────────┘
          │ POST /               │ POST /
          ▼                      ▼
┌─────────────────────────────────────────────────┐
│              Flask Application (app.py)          │
│  ┌──────────────┐  ┌──────────────┐             │
│  │ Image Handler │  │ Chat Handler │             │
│  └──────┬───────┘  └──────┬───────┘             │
│         └────────┬─────────┘                     │
│                  ▼                                │
│  ┌───────────────────────────────┐               │
│  │  Google Gemini 1.5 Flash API  │               │
│  └───────────────────────────────┘               │
└─────────────────────────────────────────────────┘
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- A Google Gemini API key ([Get one here](https://ai.google.dev/))

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/billa-ai-vision-chatbot.git
cd billa-ai-vision-chatbot
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your API key:

```env
SECRET_KEY=your_secure_random_key_here
GEMINI_API_KEY=your_gemini_api_key_here
```

### Step 5: Run the Application

```bash
python app.py
```

Open your browser and navigate to `http://localhost:5001`

## 📖 Usage

1. **Upload an Image** — Click "Choose Image", select a file, and click "Upload"
2. **Read the Analysis** — Billa provides a detailed description of the image
3. **Ask Questions** — Type questions about the image in the chat
4. **General Chat** — Without an image, chat directly with Billa

## 📸 Example Output

| Action | Response |
|--------|----------|
| Upload a photo of a sunset | *"This image shows a stunning sunset over the ocean with vibrant shades of orange, pink, and purple..."* |
| Ask "What time of day is it?" | *"Based on the position of the sun near the horizon and the warm colors, this appears to be taken during golden hour, approximately 30 minutes before sunset..."* |

## 📁 Folder Structure

```
billa-ai-vision-chatbot/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── .gitignore              # Git ignore rules
├── LICENSE                 # MIT License
├── README.md               # Project documentation
├── static/
│   ├── style.css           # Application styles
│   ├── script.js           # Client-side JavaScript
│   └── uploads/            # Uploaded images (gitignored)
└── templates/
    └── upload.html         # Main HTML template
```

## 🔮 Future Improvements

- [ ] Add conversation history persistence (database-backed)
- [ ] Support multiple images in a single conversation
- [ ] Add voice input for accessibility
- [ ] Implement streaming responses for real-time AI output
- [ ] Add image comparison mode (upload two images)
- [ ] Deploy on cloud (Railway / Render / Google Cloud Run)
- [ ] Add rate limiting per user session

## 👤 Author

**Karthik** — AI/ML Enthusiast & Full-Stack Developer

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.