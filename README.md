# Study AI - Intelligent Web-Based Study Companion

Study AI is a modern web application built for college students to manage digital notes, summarise study materials using AI, and interact with an AI academic tutor.

## System Requirements
- Python 3.10+
- macOS (ARM64 / Apple Silicon supported) or Linux/Windows

## Project Architecture & Setup Instructions

### 1. Clone or Open Workspace
Open the `study-ai` folder in VS Code.

### 2. Create and Activate Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env` and configure your settings:
```bash
cp .env.example .env
```

To use Google Gemini API:
1. Obtain an API key from [Google AI Studio](https://aistudio.google.com/).
2. Set your API key in `.env`:
   ```env
   GEMINI_API_KEY=your-actual-api-key-here
   GEMINI_MODEL=gemini-3.8-flash
   ```

### 5. Run Database Migrations / Initialization
The application automatically creates the SQLite database inside the `instance/` folder upon startup if it does not exist.

### 6. Verify Gemini API Connectivity
You can test the backend connection to Google Gemini using the Flask CLI diagnostic command:
```bash
flask gemini-test
```

### 7. Run the Application
```bash
python run.py
```
Open your browser at `http://127.0.0.1:5000`.

### 8. Run Tests
```bash
pytest
```

---

## AI Summariser Feature (Phase 6)
The AI Summariser allows students to quickly generate structured, academic summaries of their study materials.

### Features & Workflow:
1. **Summarise Pasted Material**: Paste lecture notes, textbook chapters, or transcripts directly into the summariser text area (supports up to 15,000 characters).
2. **Summarise Saved Notes**: Select any of your saved notes from the dropdown to automatically load its content into the summariser.
3. **Detail Levels**: Choose from three detail levels:
   - **Short**: Concise revision summary focusing on core takeaways.
   - **Medium**: Balanced explanation of important concepts.
   - **Detailed**: Comprehensive structured summary covering all nuances.
4. **Structured Output**: Summaries are structured into Overview, Key Concepts, Important Points, Definitions, Examples, Conclusion, and Revision Questions.
5. **Persistence & History**: Generated summaries are automatically saved to your account. You can view, copy, or delete saved summaries at any time via the Summary History page (`/summariser/history`). Deleting an original note preserves its saved summaries (`note_id` is safely set to `NULL`).
6. **Security**: Protected by login requirements and strict user-scoping (users cannot view, delete, or summarise other users' private notes or summaries).

---

## AI Tutor Chatbot Feature (Phase 7)
The AI Tutor Chatbot provides students with an interactive, patient, and knowledgeable academic assistant with persistent multi-turn conversation history.

### Features & Workflow:
1. **Interactive Academic Doubt Solving**: Ask questions regarding mathematics, computer science, science, humanities, or general academic topics.
2. **Persistent Conversation History**: All conversations and messages are securely stored in the SQLite database (`Conversation` and `ChatMessage` models) and ordered by recent activity.
3. **Multi-Turn Context**: Follow-up questions maintain the full conversation context, allowing the tutor to provide coherent, step-by-step explanations referencing prior messages (governed by a configurable history window limit).
4. **Conversation Management**:
   - **New Chat**: Instantly start a new conversation session.
   - **Rename Chat**: Change conversation titles to easily organize subjects.
   - **Delete Chat**: Delete conversations and their associated messages with a single click.
5. **AI Tutor Behaviour**: Configured with specialised academic system instructions, the tutor explains underlying logic and code step-by-step without encouraging blind copying.
6. **Security & Ownership Isolation**: Strict backend user-scoping ensures users can only access, rename, message, or delete their own conversations. Unauthorized requests return 403 Forbidden.

---

## Gemini API Integration & Quotas (Phases 5, 6 & 7)
- **Official SDK**: Uses the official `google-genai` Python library.
- **Security**: API keys are securely loaded via environment variables on the Flask backend and are never exposed to frontend JavaScript, HTML templates, or API responses.
- **Rate Limits & Quotas**: Free-tier usage on Google AI Studio has rate limits and daily quotas (RPM/RPD). If limits are reached, `GeminiRateLimitError` is raised gracefully.
- **Data Privacy Note**: Free-tier Gemini API usage may involve submitted content being reviewed or used by Google to improve its products and machine learning models. Do not submit sensitive personal data or proprietary credentials.


