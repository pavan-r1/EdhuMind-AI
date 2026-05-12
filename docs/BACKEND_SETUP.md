# Backend Setup Guide

## Prerequisites

- Python 3.8+
- MongoDB Atlas Account
- OpenAI API Key (or Ollama setup)

## Installation

1. **Create Virtual Environment**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure Environment Variables**
```bash
cp .env.example .env
```

Edit `.env` and fill in:
- MongoDB URI
- OpenAI API Key or Ollama URL
- Flask Secret Key

4. **Run the Application**
```bash
python app.py
```

The server will start at `http://localhost:5000`

## API Endpoints

### Authentication
- `POST /api/auth/signup` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/profile` - Get user profile
- `PUT /api/auth/profile` - Update user profile

### Materials
- `POST /api/material/upload` - Upload study material
- `GET /api/material/list/<teacher_id>` - List teacher's materials
- `GET /api/material/<material_id>` - Get material details
- `DELETE /api/material/<material_id>` - Delete material

### AI Services (Coming Soon)
- `POST /api/ai/summary` - Generate summary
- `POST /api/ai/quiz` - Generate quiz
- `POST /api/ai/assignment` - Generate assignment
- `POST /api/ai/chat` - RAG chatbot

## Development

### Project Structure
```
backend/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── config/              # Configuration
│   ├── models/              # Data models
│   ├── routes/              # API endpoints
│   ├── services/            # Business logic
│   └── utils/               # Helper functions
├── requirements.txt         # Dependencies
├── .env.example            # Environment template
└── app.py                  # Entry point
```

### Adding New Features

1. Create model in `app/models/`
2. Create service logic in `app/services/`
3. Create API routes in `app/routes/`
4. Register blueprint in `app/__init__.py`

## Database

MongoDB collections:
- `users` - User accounts
- `study_materials` - Uploaded documents
- `quizzes` - Quiz questions
- `quiz_attempts` - Student quiz responses
- `assignments` - Assignment questions
- `summaries` - AI-generated summaries
- `departments` - Department information

## Troubleshooting

**MongoDB Connection Error**
- Ensure MongoDB Atlas URI is correct
- Check network access in MongoDB Atlas

**OpenAI API Error**
- Verify API key is valid
- Check API rate limits

## Next Steps

- Implement quiz generation endpoint
- Add assignment generation endpoint
- Build RAG chatbot
- Add analytics endpoints
