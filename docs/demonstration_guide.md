# Study AI: Demonstration Guide

## Demo Order
1. **Launch**: Start server with `python run.py`.
2. **Registration/Login**: Open browser, register a fresh student account.
3. **Dashboard**: Show the summary dashboard stats.
4. **Subjects & Notes**: Create a new Subject (e.g., "Web Technologies"). Create a Note inside it. Search for the note.
5. **Summariser**:
    - Paste lecture transcript into summariser; generate "Medium" detail level summary.
    - Select a saved note from the dropdown; generate summary.
    - View Summary History; demonstrate "Copy to Clipboard".
6. **AI Tutor**:
    - Click "New Chat". Ask a programming question (e.g., "Explain Flask routing").
    - Ask a follow-up question (e.g., "How does this differ from Django?").
    - Rename the conversation.
    - Delete the conversation.
7. **Logout**: Demonstrate logout redirects to landing page.

## Expected Results
- No errors during submission.
- AI responses should appear within 5-10 seconds.
- User data isolation should be evident (no leakage between accounts).

## Possible Failure Scenarios
- **Gemini Rate Limits**: If API quota is hit, the UI will display a graceful "Rate Limit Exceeded" alert. (Explain this is due to free-tier API quotas).
- **Network Failure**: If internet is lost, the application will catch the network error and show a "Network Error" flash message.
