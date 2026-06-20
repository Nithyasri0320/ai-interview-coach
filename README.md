# 🎯 AI Interview Coach CLI

Practice Technical and HR interviews with real-time AI feedback — powered by Claude AI.

---

## Features

- 🤖 AI-generated interview questions (Technical / HR / Mixed)
- 💬 Type your answer and get instant structured feedback
- ✅ Strengths, ⚠️ Improvements, 💡 Tips — every answer
- 🔁 Replay sessions anytime
- ⏭️ Skip questions you want to pass

---

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your Anthropic API key

**Windows (CMD):**
```cmd
set ANTHROPIC_API_KEY=your_api_key_here
```

**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY="your_api_key_here"
```

**Mac/Linux:**
```bash
export ANTHROPIC_API_KEY=your_api_key_here
```

### 3. Run the app
```bash
python interview_coach.py
```

---

## How to Use

1. Choose interview type: **Technical**, **HR**, or **Both**
2. Choose number of questions (1–10)
3. Read the question, type your answer, press Enter
4. Get instant AI feedback on your answer
5. Continue to next question or start a new session

---

## Project Structure

```
ai-interview-coach/
├── interview_coach.py   # Main CLI app
├── requirements.txt     # Dependencies
└── README.md            # This file
```

---

## Tech Stack

- **Python 3.8+**
- **Anthropic SDK** (Claude claude-sonnet-4-6)
- Pure CLI — no extra frameworks needed

---

## GitHub

```bash
git init
git add .
git commit -m "Initial commit: AI Interview Coach CLI"
git remote add origin https://github.com/Nithyasri0320/ai-interview-coach.git
git push -u origin main
```
