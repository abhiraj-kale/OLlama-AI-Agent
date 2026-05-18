# Llama Desktop Assistant 🤖

A sleek, **Spotlight-style local AI assistant** built with Electron and Python, powered by **Llama 3.2 1B**. It features a translucent, dynamic UI designed to be non-intrusive yet instantly accessible.

---

## ✨ Features

- **Command Bar UI**  
  A glassmorphism search bar that starts top-center for a natural HUD-like experience.

- **Floating Icon Mode**  
  Collapses into a minimal robot bubble in the corner when not in use.

- **Dynamic Window Resizing**  
  Automatically grows or shrinks to fit AI responses.

- **Scrollable Responses**  
  Includes a custom-styled scrollbar for long-form responses after reaching a height limit.

- **Global Shortcut**  
  Instantly toggle between modes using:

  ```text
  Ctrl + Shift + Space
  ```

- **Execution Control**  
  Includes a **Terminate (■)** button to stop AI generation mid-stream and unlock the input.

- **State Management**
  Input remains locked and displays your question while the AI is generating a response.

- **100% Local**
  Runs entirely on your machine via Ollama for complete privacy.

---

## 🛠️ Tech Stack

| Component | Technology |
|------------|------------|
| Frontend | Electron.js, HTML5, CSS3 |
| Backend | Python (FastAPI / Flask) |
| AI Engine | Llama 3.2 1B via Ollama |
| Communication | IPC + Fetch API |

---

## 🚀 Getting Started

### Prerequisites

Install the following before running the project:

- Node.js & npm  
- Python 3.10+
- Ollama

Pull the model:

```powershell
ollama pull llama3.2:1b
```

---

## Installation (Windows PowerShell)

### 1. Clone the repository

```powershell
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

cd "OLlama AI Agent"
```

---

### 2. Setup Backend

```powershell
cd backend

python -m venv venv

.\venv\Scripts\activate

pip install -r requirements.txt

python bridge.py
```

---

### 3. Setup Frontend

Open a **new PowerShell terminal:**

```powershell
cd frontend

npm install

npm start
```

---

## ⌨️ Usage

### Toggle Assistant

```text
Ctrl + Shift + Space
```

### Ask a Question

Type your prompt and press:

```text
Enter
```

The input will lock while the model generates a response.

### Stop AI Generation

Click the red **■ square button** to terminate the active request.

### Close Application

Click:

```text
×
```

in the top-right corner.

---

## 📂 Project Structure

```text
Llama-Desktop-Assistant/
│
├── frontend/
│   ├── main.js
│   ├── index.html
│   ├── renderer.js
│   └── styles.css
│
├── backend/
│   ├── bridge.py
│   ├── requirements.txt
│   └── venv/
│
├── .gitignore
├── package.json
└── README.md
```

### Directory Notes

- **frontend/** → Electron process and UI components
- **backend/** → Python bridge communicating with Ollama
- **.gitignore** → Excludes `node_modules`, `venv`, logs, and OS files

---

## 🔒 Privacy

This assistant runs **entirely offline** using local inference via Ollama.

No API keys.  
No cloud requests.  
No external tracking.

Your data never leaves your machine.

---

## 📸 Screenshots

Add screenshots here:

```md
![Main UI](screenshots/main.png)

![Floating Mode](screenshots/floating.png)
```

---

## 📌 Future Improvements

- Voice input support
- System actions & app launching
- Conversation history
- Custom themes
- Model switching
- Streaming responses
- Wake word support

---

## 👨‍💻 Created By

**Abhiraj**

Built with Electron, Python, and local LLMs.