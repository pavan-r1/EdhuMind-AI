# EduMind AI - AI-Powered Education Platform

An intelligent web application that empowers teachers to upload study materials and automatically generate summaries, quizzes, assignments, and AI-powered doubt resolution for students.

## Project Overview

EduMind AI is designed to reduce teacher workload while enhancing student learning through AI-powered educational tools. Teachers can upload PDFs, PowerPoints, and DOCX files, and the system automatically processes them to create study materials.

### Key Features

1. **Teacher Authentication** - Secure login/signup with subject and department management
2. **File Upload System** - Support for PDF, PPT, DOCX files organized by subject
3. **PDF/Text Processing** - Extract and chunk content with vector embeddings
4. **AI Summary Generator** - Topic-wise explanations and student-friendly summaries
5. **Important Topic Extraction** - Identify key concepts and exam-important points
6. **Automatic Quiz Generator** - MCQs, True/False, Fill-in-the-blanks, Short answers
7. **Assignment Generator** - 2-mark, 5-mark, long-answer, and case-study questions
8. **AI Chatbot (RAG-Based)** - Answer student doubts based on uploaded materials only
9. **Student Dashboard** - Access notes, summaries, quizzes, and performance tracking
10. **Teacher Dashboard** - Upload materials, generate content, view analytics
11. **Quiz Analytics** - Track student scores, performance, and weak areas
12. **Admin Dashboard** - User management, department management, usage analytics
13. **Optional Advanced Features** - Voice-based queries, multi-language support, mobile responsiveness

## Technical Stack

### Frontend
- React.js
- HTML5, CSS3
- Tailwind CSS
- JavaScript

### Backend
- Python Flask
- Flask-RESTful for APIs

### Database
- MongoDB Atlas

### AI & NLP
- OpenAI API / Ollama
- LangChain
- HuggingFace Transformers

### Vector Database
- FAISS or ChromaDB

### File Processing
- PyPDF2
- pdfplumber

### Authentication
- Firebase Authentication / JWT

### Deployment
- Vercel (Frontend)
- Render/Railway (Backend)

## Project Structure

```
EduMind AI/
├── frontend/              # React application
│   ├── src/
│   ├── public/
│   └── package.json
├── backend/              # Flask application
│   ├── app/
│   ├── venv/
│   └── requirements.txt
├── docs/                 # Documentation
├── deployment/          # Deployment configs
└── README.md
```

## Getting Started

### Prerequisites
- Node.js (v14 or higher)
- Python 3.8+
- MongoDB Atlas account
- OpenAI API key or Ollama setup

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

## Project Workflow

```
Teacher uploads notes
        ↓
System extracts text from files
        ↓
AI processes notes
        ↓
Generate:
- Summary
- Important topics
- Quiz
- Assignments
        ↓
Students study materials
        ↓
Students attempt tests
        ↓
Results stored in database
        ↓
Teacher views analytics dashboard
```

## Development Roadmap

- Phase 1: Setup and Core Architecture
- Phase 2: Teacher Authentication & File Upload
- Phase 3: PDF Processing & Text Extraction
- Phase 4: AI Summary & Topic Generation
- Phase 5: Quiz & Assignment Generation
- Phase 6: Student Dashboard
- Phase 7: RAG Chatbot Implementation
- Phase 8: Analytics Dashboard
- Phase 9: Admin Panel
- Phase 10: Testing & Deployment

## Important Notes

⚠️ **Security**: API keys and sensitive credentials should be stored in `.env` files and never committed to version control.

## Future Scope

- Convert to SaaS product with multi-college support
- AI-powered LMS
- Mobile app version
- Google Classroom integration
- Voice-based queries
- Multi-language support

## Team

Built with ❤️ for education transformation.

## License

MIT License
