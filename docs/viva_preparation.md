# Study AI: Viva Preparation Guide

## Basics
1. **What is Flask?** A lightweight WSGI web framework for Python. It's "micro," meaning it's easy to get started but extensible.
2. **Why Python?** It has excellent libraries for AI integration, web development, and is very readable.
3. **What is SQLAlchemy?** An ORM (Object Relational Mapper) that allows us to interact with databases using Python classes instead of raw SQL.
4. **Why SQLite?** It's a file-based, serverless database, perfect for small-to-medium web projects.

## Application Logic
5. **How does Gemini API work?** We use the official `google-genai` library on our backend to send prompts to Google's servers securely.
6. **How do you keep data private?** Every route checks `current_user.id` against the database ownership record (e.g., `note.user_id`).
7. **What is a Blueprint?** A way to organize Flask applications into smaller, reusable components (like `tutor_bp` or `notes_bp`).
8. **What is CSRF?** Cross-Site Request Forgery. We use `Flask-WTF` to generate tokens for every request to ensure it came from our site, not a third party.

## AI & Gemini
9. **Did you train the model?** No, we integrated the pre-trained Google Gemini API.
10. **How do you handle context in chat?** We pass the last N messages from our database history to the Gemini API with every new message.

## Viva Tips
- Keep answers short and direct.
- Explain the "Why" (e.g., "We used Flask because it gives us total control over the architecture").
- Know your code structure (know where routes and models are).
