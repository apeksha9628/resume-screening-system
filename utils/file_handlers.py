import streamlit as st
import io
import re
from typing import Optional, Union
import tempfile
import os

class FileHandler:
    """Handle file operations for resume processing"""
    
    def __init__(self):
        """Initialize file handler"""
        self.supported_types = ['pdf', 'docx', 'txt']
    
    def extract_text(self, uploaded_file) -> Optional[str]:
        """Extract text from uploaded file based on file type"""
        try:
            if uploaded_file is None:
                return None
            
            # Get file extension
            file_extension = self._get_file_extension(uploaded_file.name)
            
            if file_extension == 'pdf':
                return self._extract_from_pdf(uploaded_file)
            elif file_extension == 'docx':
                return self._extract_from_docx(uploaded_file)
            elif file_extension == 'txt':
                return self._extract_from_txt(uploaded_file)
            else:
                st.error(f"Unsupported file type: {file_extension}")
                return None
                
        except Exception as e:
            st.error(f"Error extracting text from file: {str(e)}")
            return None
    
    def _get_file_extension(self, filename: str) -> str:
        """Get file extension from filename"""
        return filename.split('.')[-1].lower() if '.' in filename else ''
    
    def _extract_from_pdf(self, uploaded_file) -> Optional[str]:
        """Extract text from PDF file"""
        try:
            # Try PyPDF2 first
            try:
                import PyPDF2
                
                # Create a temporary file
                with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
                    tmp_file.write(uploaded_file.getvalue())
                    tmp_file_path = tmp_file.name
                
                try:
                    with open(tmp_file_path, 'rb') as file:
                        pdf_reader = PyPDF2.PdfReader(file)
                        text = ""
                        
                        for page_num in range(len(pdf_reader.pages)):
                            page = pdf_reader.pages[page_num]
                            text += page.extract_text()
                        
                        return self._clean_extracted_text(text)
                finally:
                    # Clean up temporary file
                    if os.path.exists(tmp_file_path):
                        os.unlink(tmp_file_path)
                        
            except ImportError:
                # Fallback to pdfplumber
                try:
                    import pdfplumber
                    
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
                        tmp_file.write(uploaded_file.getvalue())
                        tmp_file_path = tmp_file.name
                    
                    try:
                        with pdfplumber.open(tmp_file_path) as pdf:
                            text = ""
                            for page in pdf.pages:
                                page_text = page.extract_text()
                                if page_text:
                                    text += page_text
                            
                            return self._clean_extracted_text(text)
                    finally:
                        # Clean up temporary file
                        if os.path.exists(tmp_file_path):
                            os.unlink(tmp_file_path)
                            
                except ImportError:
                    st.error("PDF processing libraries not available. Please install PyPDF2 or pdfplumber.")
                    return None
                    
        except Exception as e:
            st.error(f"Error processing PDF file: {str(e)}")
            return None
    
    def _extract_from_docx(self, uploaded_file) -> Optional[str]:
        """Extract text from DOCX file"""
        try:
            from docx import Document
            
            # Create a temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.docx') as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_file_path = tmp_file.name
            
            try:
                doc = Document(tmp_file_path)
                text = ""
                
                for paragraph in doc.paragraphs:
                    text += paragraph.text + "\n"
                
                # Extract text from tables if any
                for table in doc.tables:
                    for row in table.rows:
                        for cell in row.cells:
                            text += cell.text + " "
                        text += "\n"
                
                return self._clean_extracted_text(text)
                
            finally:
                # Clean up temporary file
                if os.path.exists(tmp_file_path):
                    os.unlink(tmp_file_path)
                    
        except ImportError:
            st.error("python-docx library not available. Please install python-docx to process DOCX files.")
            return None
        except Exception as e:
            st.error(f"Error processing DOCX file: {str(e)}")
            return None
    
    def _extract_from_txt(self, uploaded_file) -> Optional[str]:
        """Extract text from TXT file"""
        try:
            # Try different encodings
            encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
            
            file_content = uploaded_file.getvalue()
            
            for encoding in encodings:
                try:
                    text = file_content.decode(encoding)
                    return self._clean_extracted_text(text)
                except UnicodeDecodeError:
                    continue
            
            # If all encodings fail, try with error handling
            try:
                text = file_content.decode('utf-8', errors='ignore')
                return self._clean_extracted_text(text)
            except Exception:
                st.error("Unable to decode text file. Please check the file encoding.")
                return None
                
        except Exception as e:
            st.error(f"Error processing text file: {str(e)}")
            return None
    
    def _clean_extracted_text(self, text: str) -> str:
        """Clean and normalize extracted text"""
        if not text:
            return ""
        
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters that might interfere with processing
        text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\xff]', '', text)
        
        # Remove multiple consecutive newlines
        text = re.sub(r'\n\s*\n', '\n\n', text)
        
        # Trim whitespace
        text = text.strip()
        
        return text
    
    def validate_file(self, uploaded_file) -> tuple[bool, str]:
        """Validate uploaded file"""
        if uploaded_file is None:
            return False, "No file uploaded"
        
        # Check file extension
        file_extension = self._get_file_extension(uploaded_file.name)
        if file_extension not in self.supported_types:
            return False, f"Unsupported file type. Supported types: {', '.join(self.supported_types)}"
        
        # Check file size (limit to 10MB)
        max_size = 10 * 1024 * 1024  # 10MB in bytes
        if uploaded_file.size > max_size:
            return False, "File size too large. Maximum size is 10MB."
        
        # Check if file is empty
        if uploaded_file.size == 0:
            return False, "File is empty"
        
        return True, "File is valid"
    
    def get_file_info(self, uploaded_file) -> dict:
        """Get information about uploaded file"""
        if uploaded_file is None:
            return {}
        
        return {
            'name': uploaded_file.name,
            'size': uploaded_file.size,
            'type': uploaded_file.type,
            'extension': self._get_file_extension(uploaded_file.name)
        }
    
    def process_multiple_files(self, uploaded_files) -> list[dict]:
        """Process multiple uploaded files"""
        results = []
        
        for uploaded_file in uploaded_files:
            try:
                # Validate file
                is_valid, message = self.validate_file(uploaded_file)
                
                if is_valid:
                    # Extract text
                    text = self.extract_text(uploaded_file)
                    
                    result = {
                        'filename': uploaded_file.name,
                        'success': text is not None,
                        'text': text if text else "",
                        'error': None if text else "Failed to extract text",
                        'file_info': self.get_file_info(uploaded_file)
                    }
                else:
                    result = {
                        'filename': uploaded_file.name,
                        'success': False,
                        'text': "",
                        'error': message,
                        'file_info': self.get_file_info(uploaded_file)
                    }
                
                results.append(result)
                
            except Exception as e:
                result = {
                    'filename': uploaded_file.name,
                    'success': False,
                    'text': "",
                    'error': str(e),
                    'file_info': self.get_file_info(uploaded_file)
                }
                results.append(result)
        
        return results
    
    def save_processed_results(self, results: list, filename: str = "processed_resumes.json") -> bool:
        """Save processed results to a JSON file"""
        try:
            import json
            from datetime import datetime
            
            # Add timestamp to results
            output_data = {
                'timestamp': datetime.now().isoformat(),
                'total_files': len(results),
                'successful_extractions': sum(1 for r in results if r.get('success', False)),
                'results': results
            }
            
            # In a real application, you might want to save to a persistent storage
            # For now, we'll create a download link
            json_string = json.dumps(output_data, indent=2, ensure_ascii=False)
            
            # Create download button in Streamlit
            st.download_button(
                label="Download Results as JSON",
                data=json_string,
                file_name=filename,
                mime="application/json"
            )
            
            return True
            
        except Exception as e:
            st.error(f"Error saving results: {str(e)}")
            return False
    
    def create_sample_resume_text(self) -> str:
        """Create a sample resume text for testing purposes"""
        return """
        John Doe
        Software Engineer
        Email: john.doe@email.com
        Phone: (555) 123-4567
        
        PROFESSIONAL SUMMARY
        Experienced software engineer with 5 years of experience in web development and machine learning.
        Proficient in Python, JavaScript, and cloud technologies.
        
        TECHNICAL SKILLS
        • Programming Languages: Python, JavaScript, Java, SQL
        • Frameworks: React, Django, Flask, Node.js
        • Cloud Platforms: AWS, Azure
        • Databases: PostgreSQL, MongoDB
        • Tools: Git, Docker, Jenkins
        
        PROFESSIONAL EXPERIENCE
        Senior Software Engineer | Tech Company | 2021 - Present
        • Developed and maintained web applications using React and Django
        • Implemented machine learning algorithms for data analysis
        • Led a team of 3 junior developers
        • Improved application performance by 40%
        
        Software Engineer | StartupCo | 2019 - 2021
        • Built RESTful APIs using Python and Flask
        • Developed frontend components using JavaScript and React
        • Collaborated with cross-functional teams on product features
        
        EDUCATION
        Bachelor of Science in Computer Science | University of Technology | 2019
        Relevant Coursework: Data Structures, Algorithms, Machine Learning
        
        PROJECTS
        • E-commerce Platform: Built a full-stack e-commerce application using React and Django
        • ML Prediction Model: Developed a machine learning model for sales forecasting
        
        CERTIFICATIONS
        • AWS Certified Developer
        • Certified Scrum Master
        """
