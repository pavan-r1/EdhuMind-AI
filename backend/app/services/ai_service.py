"""
AI service for generating summaries, quizzes, and other AI-powered content
"""

import logging
from typing import List, Dict
import json

try:
    import openai
except ImportError:
    openai = None

logger = logging.getLogger(__name__)


class AIService:
    def __init__(self, api_key=None, use_ollama=False):
        """
        Initialize AI service
        
        Args:
            api_key: OpenAI API key
            use_ollama: Whether to use Ollama instead of OpenAI
        """
        self.api_key = api_key
        self.use_ollama = use_ollama
        self.client = None
        
        if not use_ollama and api_key and openai:
            try:
                self.client = openai.OpenAI(api_key=api_key)
                logger.info("OpenAI client initialized")
            except Exception as e:
                logger.warning(f"Failed to initialize OpenAI: {str(e)}")
        elif use_ollama:
            logger.info("Using Ollama for AI services")
        else:
            logger.warning("OpenAI not available and Ollama not selected")

    def generate_summary(self, text: str, length: str = "medium") -> Dict:
        """
        Generate summary from text
        
        Args:
            text: Text to summarize
            length: "short", "medium", or "long"
        
        Returns:
            Dict with summary and metadata
        """
        try:
            if len(text) < 100:
                return {"error": "Text too short for summarization"}
            
            prompt = f"""Summarize the following educational content in a {length} summary. 
            Make it clear and student-friendly.
            
            Content:
            {text[:3000]}  # Limit to first 3000 chars for API
            
            Provide:
            1. Brief summary
            2. Key points (bullet list)
            3. Important concepts"""
            
            response = self._call_ai_model(prompt)
            
            return {
                "summary": response,
                "word_count": len(response.split()),
                "success": True
            }
        except Exception as e:
            logger.error(f"Error generating summary: {str(e)}")
            return {"error": str(e), "success": False}

    def generate_quiz(self, text: str, num_questions: int = 5) -> List[Dict]:
        """
        Generate quiz questions from text
        
        Args:
            text: Text to generate quiz from
            num_questions: Number of questions to generate
        
        Returns:
            List of quiz questions
        """
        try:
            prompt = f"""Generate {num_questions} quiz questions from the following content.
            Mix different question types.
            
            Content:
            {text[:2000]}
            
            For each question, provide:
            1. Question
            2. Question type (MCQ, True/False, Short Answer, Fill in the blank)
            3. Options (if applicable)
            4. Correct answer
            5. Explanation
            
            Return as JSON array."""
            
            response = self._call_ai_model(prompt)
            
            try:
                questions = json.loads(response)
            except:
                questions = [{"question": response, "type": "short_answer"}]
            
            return questions
        except Exception as e:
            logger.error(f"Error generating quiz: {str(e)}")
            return []

    def generate_assignment(self, text: str, num_questions: int = 5) -> List[Dict]:
        """
        Generate assignment questions from text
        
        Args:
            text: Text to generate assignment from
            num_questions: Number of questions to generate
        
        Returns:
            List of assignment questions
        """
        try:
            prompt = f"""Generate {num_questions} assignment questions from the following content.
            Include 2-mark, 5-mark, and long-answer questions.
            
            Content:
            {text[:2000]}
            
            For each question, provide:
            1. Question
            2. Marks
            3. Expected answer points
            4. Difficulty level
            
            Return as JSON array."""
            
            response = self._call_ai_model(prompt)
            
            try:
                questions = json.loads(response)
            except:
                questions = [{"question": response, "marks": 2}]
            
            return questions
        except Exception as e:
            logger.error(f"Error generating assignment: {str(e)}")
            return []

    def extract_key_topics(self, text: str) -> List[str]:
        """
        Extract important topics from text
        
        Args:
            text: Text to extract topics from
        
        Returns:
            List of key topics
        """
        try:
            prompt = f"""Extract the most important topics and concepts from this educational content.
            List them in order of importance.
            
            Content:
            {text[:2000]}
            
            Provide a JSON array of topics with brief descriptions."""
            
            response = self._call_ai_model(prompt)
            
            try:
                topics = json.loads(response)
            except:
                topics = response.split('\n')
            
            return topics
        except Exception as e:
            logger.error(f"Error extracting topics: {str(e)}")
            return []

    def _call_ai_model(self, prompt: str) -> str:
        """
        Call the AI model (OpenAI or Ollama)
        
        Args:
            prompt: Prompt to send to model
        
        Returns:
            Model response
        """
        if self.use_ollama:
            return self._call_ollama(prompt)
        else:
            return self._call_openai(prompt)

    def _call_openai(self, prompt: str) -> str:
        """Call OpenAI API"""
        if not self.client:
            return "Error: OpenAI client not initialized"
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert educator AI assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"OpenAI API error: {str(e)}")
            return f"Error: {str(e)}"

    def _call_ollama(self, prompt: str) -> str:
        """Call Ollama local model"""
        try:
            import requests
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={"model": "llama2", "prompt": prompt},
                stream=False
            )
            if response.status_code == 200:
                return response.json()["response"]
            else:
                return "Error: Ollama request failed"
        except Exception as e:
            logger.error(f"Ollama error: {str(e)}")
            return f"Error: {str(e)}"
