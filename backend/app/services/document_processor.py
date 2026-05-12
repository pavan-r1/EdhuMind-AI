"""
PDF and document processing service
Handles extraction of text from PDF, DOCX, PPTX files
"""

try:
    import PyPDF2
except ImportError:
    PyPDF2 = None

try:
    import pdfplumber
except ImportError:
    pdfplumber = None

try:
    from docx import Document
except ImportError:
    Document = None

try:
    from pptx import Presentation
except ImportError:
    Presentation = None

import logging

logger = logging.getLogger(__name__)


class DocumentProcessor:
    @staticmethod
    def extract_text_from_pdf(file_path):
        """Extract text from PDF file"""
        if not pdfplumber:
            logger.warning("pdfplumber not installed, skipping PDF processing")
            return None
        try:
            text = ""
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
            return text
        except Exception as e:
            logger.error(f"Error extracting PDF text: {str(e)}")
            return None

    @staticmethod
    def extract_text_from_docx(file_path):
        """Extract text from DOCX file"""
        if not Document:
            logger.warning("python-docx not installed, skipping DOCX processing")
            return None
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            logger.error(f"Error extracting DOCX text: {str(e)}")
            return None

    @staticmethod
    def extract_text_from_pptx(file_path):
        """Extract text from PPTX file"""
        if not Presentation:
            logger.warning("python-pptx not installed, skipping PPTX processing")
            return None
        try:
            prs = Presentation(file_path)
            text = ""
            for slide in prs.slides:
                for shape in slide.shapes:
                    if hasattr(shape, "text"):
                        text += shape.text + "\n"
            return text
        except Exception as e:
            logger.error(f"Error extracting PPTX text: {str(e)}")
            return None

    @staticmethod
    def chunk_text(text, chunk_size=1000, overlap=100):
        """
        Split text into chunks with overlap
        
        Args:
            text: Text to chunk
            chunk_size: Size of each chunk
            overlap: Number of overlapping characters between chunks
        
        Returns:
            List of text chunks
        """
        chunks = []
        step = chunk_size - overlap
        
        for i in range(0, len(text), step):
            chunk = text[i:i + chunk_size]
            if chunk.strip():
                chunks.append(chunk)
        
        return chunks

    @staticmethod
    def extract_text_from_file(file_path):
        """Extract text from any supported file type"""
        file_ext = file_path.lower().split('.')[-1]
        
        if file_ext == 'pdf':
            return DocumentProcessor.extract_text_from_pdf(file_path)
        elif file_ext == 'docx':
            return DocumentProcessor.extract_text_from_docx(file_path)
        elif file_ext in ['ppt', 'pptx']:
            return DocumentProcessor.extract_text_from_pptx(file_path)
        else:
            logger.error(f"Unsupported file type: {file_ext}")
            return None
