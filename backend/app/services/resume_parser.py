import PyPDF2
import docx
import pdfplumber
import re
from typing import Dict, List

class ResumeParser:
    """Parse resume files and extract text"""
    
    @staticmethod
    def extract_text_from_pdf(file_path: str) -> str:
        """Extract text from PDF using PyPDF2 and pdfplumber"""
        text = ""
        
        # Try PyPDF2 first
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"PyPDF2 failed: {e}, trying pdfplumber...")
            
        # Fallback to pdfplumber if text is empty
        if not text.strip():
            try:
                with pdfplumber.open(file_path) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
            except Exception as e:
                print(f"pdfplumber failed: {e}")
                
        return text.strip()
    
    @staticmethod
    def extract_text_from_docx(file_path: str) -> str:
        """Extract text from DOCX"""
        try:
            doc = docx.Document(file_path)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            return text.strip()
        except Exception as e:
            print(f"DOCX extraction failed: {e}")
            return ""
    
    @staticmethod
    def extract_text(file_path: str, file_extension: str) -> str:
        """Extract text based on file type"""
        if file_extension.lower() == '.pdf':
            return ResumeParser.extract_text_from_pdf(file_path)
        elif file_extension.lower() in ['.docx', '.doc']:
            return ResumeParser.extract_text_from_docx(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_extension}")
    
    @staticmethod
    def detect_sections(text: str) -> Dict[str, bool]:
        """Detect resume sections"""
        sections = {
            "Summary": False,
            "Education": False,
            "Experience": False,
            "Skills": False,
            "Projects": False,
            "Certifications": False,
        }
        
        section_patterns = {
            "Summary": r"(summary|objective|profile|about)",
            "Education": r"(education|academic|qualification)",
            "Experience": r"(experience|employment|work history)",
            "Skills": r"(skills|technical skills|competencies)",
            "Projects": r"(projects|portfolio)",
            "Certifications": r"(certifications|certificates|licenses)",
        }
        
        text_lower = text.lower()
        
        for section, pattern in section_patterns.items():
            if re.search(pattern, text_lower):
                sections[section] = True
                
        return sections
    
    @staticmethod
    def calculate_ats_score(sections: Dict, skills: List[str]) -> float:
        """Calculate ATS compatibility score"""
        score = 0.0
        
        # Section completeness (60% weight)
        required_sections = ["Education", "Experience", "Skills"]
        found_sections = sum(1 for s in required_sections if sections.get(s, False))
        section_score = (found_sections / len(required_sections)) * 0.6
        
        # Skills presence (30% weight)
        skill_score = min(len(skills) / 10, 1.0) * 0.3
        
        # Optional sections (10% weight)
        optional_sections = ["Summary", "Projects", "Certifications"]
        found_optional = sum(1 for s in optional_sections if sections.get(s, False))
        optional_score = (found_optional / len(optional_sections)) * 0.1
        
        score = section_score + skill_score + optional_score
        
        return round(score, 2)
