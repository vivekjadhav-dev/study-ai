# Study AI: Project Report

## 1. Title Page
**Project Title**: Study AI - Intelligent Web-Based Study Companion  
**Submitted by**: [Student Name]  
**Submitted for**: Bachelor of Computer Applications (BCA) Final Year Project  
**Submission Date**: [Date]  

---

## 2. Certificate
*(Certificate placeholder)*

---

## 3. Declaration
*(Declaration placeholder)*

---

## 4. Acknowledgement
*(Acknowledgement placeholder)*

---

## 5. Abstract
Study AI is an intelligent web-based application designed for college students to streamline academic workflow. The system integrates note-taking, AI-powered summarisation, and an interactive AI tutor for doubt solving. Built on the Flask web framework, it leverages the Google Gemini API to provide students with structured academic assistance, while ensuring data privacy through user-scoping.

---

## 6. Table of Contents
1. Introduction
2. Problem Statement
3. Objectives
4. Existing vs Proposed System
5. Scope and Limitations
6. Requirements (Hardware/Software)
7. Technology Stack
8. System Architecture
9. Database Design (ER Diagram)
10. Module Descriptions
11. Implementation Details
12. Testing and Results
13. Security Considerations
14. Future Enhancements
15. Conclusion

---

## 7. Introduction
Traditional academic note-taking often lacks integrated intelligence. Students struggle to summarise long documents or clarify complex academic concepts outside of classroom hours. Study AI addresses this by providing a unified digital workspace.

## 8. Problem Statement
Current study tools are fragmented (e.g., separate apps for notes, summaries, and tutoring). Additionally, manual summarisation is time-consuming, and students often lack an on-demand AI academic tutor for conceptual clarification.

## 9. Objectives
- Develop a central dashboard for subject and note management.
- Automate academic summarisation using the Gemini API.
- Provide a patient, persistent AI academic tutor via chatbot.
- Ensure strict privacy and data isolation for all user-generated content.

## 10. Existing vs Proposed System
- **Existing**: Manual note-taking, disjointed study tools, no automated tutoring.
- **Proposed**: Web-based portal, automated AI summarisation, interactive tutor, centralized dashboard.

## 11. Scope and Limitations
- **Scope**: Covers all academic core features (notes, summaries, tutoring).
- **Limitations**: Requires active internet connectivity for AI services; depends on Google Gemini API quota.

## 12. Requirements
- **Hardware**: Standard Laptop/Desktop with internet access.
- **Software**: Python 3.12+, VS Code, Flask, SQLite.

## 13. Technology Stack
- **Backend**: Python 3.12, Flask Framework.
- **ORM**: SQLAlchemy (Flask-SQLAlchemy).
- **Database**: SQLite.
- **Auth**: Flask-Login.
- **Forms**: Flask-WTF (with CSRF protection).
- **AI Integration**: Google GenAI SDK (Gemini).
- **Frontend**: Bootstrap 5, Jinja2, HTML5/CSS3/JS.

## 14. System Architecture
The application uses an MVC-like pattern (Blueprint-based controllers, SQLAlchemy models, Jinja2 templates, and an external API service layer). 
*(Refer to `docs/diagrams/system_architecture.mmd`)*

## 15. Database Design
The schema includes `User`, `Subject`, `Note`, `Summary`, `Conversation`, and `ChatMessage` models.
*(Refer to `docs/diagrams/er_diagram.mmd`)*

## 16. Module Descriptions
- **Authentication**: Secure login, registration, and session persistence.
- **Dashboard**: Centralized statistics.
- **Notes**: Full CRUD operations for digital notes and subjects.
- **Summariser**: AI-powered text processing via Gemini API.
- **AI Tutor**: Persistent, stateful chatbot with multi-turn context.

## 17. Implementation Details
The application employs `Flask Blueprints` for clean code organization. Gemini integration is isolated in `app/services/gemini_service.py`.

## 18. Testing and Results
- **Testing Methodology**: Unit testing with `pytest`.
- **Results**: 42 automated tests covering security, CRUD, and API interaction are currently passing.

## 19. Screenshots
*(Placeholder: Screenshots to be captured from running app)*

## 20. Security Considerations
- CSRF Protection on all forms.
- Per-user ownership validation on all routes.
- Secure session cookies.
- No client-side exposure of API secrets.

## 21. Future Enhancements
- User settings/profile customization.
- Dark mode interface.
- Advanced export options (PDF/DOCX).

## 22. Conclusion
Study AI successfully integrates modern AI capabilities into a focused academic toolset, providing a cohesive and privacy-conscious experience for college students.

## 23. References
- Flask Documentation (flask.palletsprojects.com)
- Google GenAI Python SDK (github.com/google/generative-ai-python)
- SQLAlchemy Documentation (sqlalchemy.org)
