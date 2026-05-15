# AlgoMentor — AI LeetCode Interview Copilot 🚀

AlgoMentor is a GenAI-powered Chrome extension that acts like an AI coding mentor while solving LeetCode problems.

Instead of immediately dumping solutions, AlgoMentor helps users think like interview candidates by providing contextual hints, complexity analysis, bug detection, pattern recognition, and code explanations tailored to the exact LeetCode problem and user code.

---

## Features ✨

### AI Hint Generation
Get conceptual hints tailored to the exact LeetCode problem you're solving.

### Complexity Analysis
Analyzes your submitted code and explains:
- Time Complexity
- Space Complexity
- Optimization suggestions
- Likely algorithmic pattern

### Better Approach Suggestions
Guides users toward more optimal problem-solving strategies without directly dumping the full solution.

### Pattern Detection
Detects algorithmic patterns such as:
- Hashing
- Two Pointers
- Sliding Window
- Dynamic Programming
- Graph Traversal
- Recursion / Backtracking

### Explain My Code
Breaks down your code step-by-step like a DSA mentor:
- Logic flow
- Why it works
- Complexity intuition
- Optimization reasoning

### Find Bugs
Reviews code for:
- Logic flaws
- Edge cases
- Inefficiencies
- Risky assumptions

---

## Tech Stack 🛠️

### Frontend
- Chrome Extension (Manifest V3)
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask
- Flask-CORS
- Requests

### AI Integration
- OpenRouter API
- LLM-based code reasoning

---

## Architecture 🧠

```text
LeetCode Problem Page
        ↓
Chrome Extension
        ↓
Extract Problem Context + User Code
        ↓
Flask Backend API
        ↓
Prompt Engineering Layer
        ↓
OpenRouter LLM
        ↓
AI Response Generation
        ↓
Chrome Extension UI
```

---

## Project Structure 📂

```bash
AlgoMentor/
│
├── backend/
│   ├── app.py
│   └── requirements.txt
│
├── extension/
│   ├── manifest.json
│   ├── popup.html
│   ├── popup.js
│   ├── styles.css
│   └── background.js
│
└── README.md
```

---

## Installation ⚙️

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AlgoMentor.git
cd AlgoMentor
```

---

### 2. Backend Setup

Install dependencies:

```bash
pip install flask flask-cors requests
```

Or:

```bash
pip install -r requirements.txt
```

Add your OpenRouter API key inside:

```python
backend/app.py
```

Replace:

```python
OPENROUTER_API_KEY = "YOUR_API_KEY"
```

Run backend:

```bash
cd backend
python app.py
```

Backend runs at:

```bash
http://127.0.0.1:5000
```

---

### 3. Load Chrome Extension

Open Chrome:

```bash
chrome://extensions/
```

Enable:

- Developer Mode

Then:

- Click **Load unpacked**
- Select the `extension/` folder

---

## Usage 🎯

1. Open LeetCode
2. Open any coding problem
3. Write your solution inside the editor
4. Open the AlgoMentor extension
5. Use AI mentor tools:

- Get Hint
- Analyze Complexity
- Better Approach
- Detect Pattern
- Explain My Code
- Find Bugs

---

## Example Use Cases 💡

AlgoMentor helps with:

- Coding interview preparation
- DSA practice with guided AI mentorship
- Learning algorithmic patterns
- Debugging coding solutions
- Understanding optimal approaches
- Code explanation and learning

---

## Why This Project Matters 🚀

AlgoMentor demonstrates practical application of:

- Generative AI integration
- Prompt engineering
- Chrome extension development
- DOM scraping / browser automation
- Backend API development
- Human-centered AI product design
- Full-stack integration

This project is designed as an AI coding mentor rather than a code generator.

---

## Future Improvements 🔥

Planned enhancements:

- Multi-language support (Python / C++ / JavaScript)
- Voice-based AI mentor
- AI mock interviewer mode
- Step-by-step debugging assistant
- Follow-up interview question generation
- Public deployment
- Authentication / user profiles
- Performance analytics for learners

---

## Team 👥

AlgoMentor was built collaboratively by:

- **Trishna Sharma**
- **Jaydeep Pradhan**

---

## License

MIT License