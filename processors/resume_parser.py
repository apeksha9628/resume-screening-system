import re
import spacy
import streamlit as st
from datetime import datetime
from typing import Dict, List, Optional

class ResumeParser:

    def __init__(self):
        """Initialize resume parser with spaCy model"""
        self.nlp = self._load_spacy_model()
    
    @st.cache_resource
    def _load_spacy_model(_self):
        """Load spaCy model with caching"""
        try:
            # Try to load the English model
            nlp = spacy.load("en_core_web_sm")
            return nlp
        except OSError:
            st.warning("spaCy English model not found. Using basic parsing.")
            return None
    
    def parse_resume(self, resume_text: str) -> Dict:
        """Parse resume and extract structured information"""
        try:
            parsed_data = {
                'contact_info': self.extract_contact_info(resume_text),
                'skills': self.extract_skills(resume_text),
                'experience': self.extract_experience(resume_text),
                'education': self.extract_education(resume_text),
                'projects': self.extract_projects(resume_text),
                'certifications': self.extract_certifications(resume_text),
                'languages': self.extract_languages(resume_text),
                'summary': self.extract_summary(resume_text),
                'achievements': self.extract_achievements(resume_text)
            }
            
            return parsed_data
            
        except Exception as e:
            st.error(f"Error in resume parsing: {str(e)}")
            return {}
    
    def extract_contact_info(self, text: str) -> Dict:
        """Extract contact information"""
        contact_info = {}
        
        # Email extraction
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        if emails:
            contact_info['email'] = emails[0]
        
        # Phone extraction
        phone_patterns = [
            r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
            r'\(\d{3}\)\s*\d{3}[-.]?\d{4}',
            r'\+\d{1,3}[-.\s]?\d{3}[-.\s]?\d{3}[-.\s]?\d{4}'
        ]
        
        for pattern in phone_patterns:
            phones = re.findall(pattern, text)
            if phones:
                contact_info['phone'] = phones[0]
                break
        
        # LinkedIn extraction
        linkedin_pattern = r'linkedin\.com/in/[\w-]+'
        linkedin_matches = re.findall(linkedin_pattern, text, re.IGNORECASE)
        if linkedin_matches:
            contact_info['linkedin'] = linkedin_matches[0]
        
        # GitHub extraction
        github_pattern = r'github\.com/[\w-]+'
        github_matches = re.findall(github_pattern, text, re.IGNORECASE)
        if github_matches:
            contact_info['github'] = github_matches[0]
        
        # Location extraction (basic)
        location_patterns = [
            r'\b[A-Za-z\s]+,\s*[A-Z]{2}\b',  # City, State
            r'\b[A-Za-z\s]+,\s*[A-Za-z\s]+\b'  # City, Country
        ]
        
        for pattern in location_patterns:
            locations = re.findall(pattern, text)
            if locations:
                contact_info['location'] = locations[0]
                break
        
        return contact_info
    
    def extract_skills(self, text: str) -> List[str]:
        """Extract skills from resume text"""
        skills = []
        
        # Technical skills patterns
        technical_skills = [
            # Programming languages
            'python', 'java', 'javascript', 'c++', 'c#', 'go', 'rust', 'swift', 'kotlin',
            'scala', 'r', 'matlab', 'sql', 'html', 'css', 'php', 'ruby', 'perl','pyspark'
            
            # Frameworks and libraries
            'react', 'angular', 'vue', 'django', 'flask', 'spring', 'express', 'node.js',
            'laravel', 'rails', 'asp.net', 'tensorflow', 'pytorch', 'scikit-learn',
            'pandas', 'numpy', 'matplotlib', 'seaborn', 'opencv','hadoop'
            
            # Databases
            'mongodb', 'postgresql', 'mysql', 'redis', 'elasticsearch', 'cassandra',
            'oracle', 'sqlite', 'dynamodb',
            
            # Cloud and DevOps
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'linux',
            'windows', 'macos', 'ci/cd', 'devops', 'terraform', 'ansible',
            
            # Data Science and ML
            'machine learning', 'deep learning', 'artificial intelligence', 'nlp',
            'computer vision', 'data science', 'analytics', 'statistics', 'big data',
            
            # Web technologies
            'rest api', 'graphql', 'microservices', 'websockets', 'ajax', 'json',
            'xml', 'soap', 'oauth', 'jwt',
            
            # Tools and IDEs
            'vscode', 'pycharm', 'intellij', 'eclipse', 'vim', 'jira', 'confluence',
            'slack', 'teams', 'notion', 'figma', 'sketch'
        ]
        
        text_lower = text.lower()
        
        # Find technical skills
        for skill in technical_skills:
            if skill.lower() in text_lower:
                skills.append(skill.title())
        
        # Extract skills from skills section
        skills_section = self._extract_section(text, 'skills')
        if skills_section:
            # Split by common separators
            section_skills = re.split(r'[,\n\•\-\|\+]', skills_section)
            for skill in section_skills:
                skill = skill.strip()
                if skill and len(skill) > 2 and len(skill) < 50:
                    skills.append(skill.title())
        
        # spaCy for entity recognition if available
        if self.nlp:
            doc = self.nlp(text)
            for ent in doc.ents:
                if ent.label_ in ['ORG', 'PRODUCT'] and len(ent.text) < 30:
                    # Check if it looks like a technology/skill
                    if any(tech_word in ent.text.lower() for tech_word in 
                          ['software', 'system', 'platform', 'framework', 'library', 'tool']):
                        skills.append(ent.text.title())
        
        # Remove duplicates and return
        return list(set(skills))[:50]  # Limit to 50 skills
    
    def extract_experience(self, text: str) -> List[Dict]:
        """Extract work experience"""
        experience = []
        
        # Find experience section
        experience_section = self._extract_section(text, 'experience')
        if not experience_section:
            experience_section = text  # Use full text if no section found
        
        # Pattern for job entries
        job_patterns = [
            r'(\d{4})\s*[-–]\s*(\d{4}|present|current)',
            r'(\w+\s+\d{4})\s*[-–]\s*(\w+\s+\d{4}|present|current)',
            r'(\d{1,2}/\d{4})\s*[-–]\s*(\d{1,2}/\d{4}|present|current)'
        ]
        
        # Extract date ranges
        date_ranges = []
        for pattern in job_patterns:
            matches = re.findall(pattern, experience_section, re.IGNORECASE)
            date_ranges.extend(matches)
        
        job_title_patterns = [
            r'(software engineer|developer|analyst|manager|director|coordinator|specialist|consultant|architect|lead|senior|junior)',
            r'([A-Z][a-z]+\s+[A-Z][a-z]+)(?=\s+at\s+)'
        ]
        
        for i, (start_date, end_date) in enumerate(date_ranges):
            job_entry = {
                'start_date': start_date,
                'end_date': end_date,
                'title': f'Position {i+1}',  # Placeholder
                'company': 'Company Name',    # Placeholder
                'description': ''
            }
            experience.append(job_entry)
        
        return experience[:10]  # Limit to 10 entries
    
    def extract_education(self, text: str) -> List[Dict]:
        """Extract education information"""
        education = []
        
        # Education keywords and patterns
        degree_patterns = [
            r'(bachelor|b\.?s\.?|b\.?a\.?|master|m\.?s\.?|m\.?a\.?|phd|doctorate|associate)',
            r'(degree|diploma|certificate|certification)'
        ]
        
        # University/school patterns
        university_patterns = [
            r'university\s+of\s+\w+',
            r'\w+\s+university',
            r'\w+\s+college',
            r'\w+\s+institute'
        ]
        
        education_section = self._extract_section(text, 'education')
        if not education_section:
            education_section = text
        
        # Find degrees
        degrees_found = []
        for pattern in degree_patterns:
            matches = re.findall(pattern, education_section, re.IGNORECASE)
            degrees_found.extend(matches)
        
        # Find universities
        universities_found = []
        for pattern in university_patterns:
            matches = re.findall(pattern, education_section, re.IGNORECASE)
            universities_found.extend(matches)
        
        # Find graduation years
        year_pattern = r'\b(19|20)\d{2}\b'
        years_found = re.findall(year_pattern, education_section)
        
        # Combine findings
        max_entries = max(len(degrees_found), len(universities_found), 1)
        for i in range(max_entries):
            edu_entry = {
                'degree': degrees_found[i] if i < len(degrees_found) else 'Degree',
                'institution': universities_found[i] if i < len(universities_found) else 'Institution',
                'year': years_found[i] if i < len(years_found) else None,
                'field': 'Field of Study'  # Placeholder
            }
            education.append(edu_entry)
        
        return education[:5]  # Limit to 5 entries
    
    def extract_projects(self, text: str) -> List[Dict]:
        """Extract project information"""
        projects = []
        
        # Find projects section
        projects_section = self._extract_section(text, 'projects')
        if not projects_section:
            return projects
        
        # Split projects by bullet points or line breaks
        project_lines = re.split(r'[\n\•\-]', projects_section)
        
        for line in project_lines:
            line = line.strip()
            if line and len(line) > 20:  # Filter out short lines
                project = {
                    'name': line[:50] + '...' if len(line) > 50 else line,
                    'description': line,
                    'technologies': []  # Could extract technologies from description
                }
                projects.append(project)
        
        return projects[:10]  # Limit to 10 projects
    
    def extract_certifications(self, text: str) -> List[str]:
        """Extract certifications"""
        certifications = []
        
        # Common certification patterns
        cert_patterns = [
            r'certified\s+\w+\s+\w+',
            r'\w+\s+certified',
            r'aws\s+\w+',
            r'microsoft\s+\w+',
            r'google\s+\w+',
            r'oracle\s+\w+',
            r'cisco\s+\w+',
            r'comptia\s+\w+',
            r'pmp',
            r'scrum\s+master',
            r'agile\s+\w+'
        ]
        
        # Find certifications section
        cert_section = self._extract_section(text, 'certifications')
        if not cert_section:
            cert_section = text
        
        for pattern in cert_patterns:
            matches = re.findall(pattern, cert_section, re.IGNORECASE)
            certifications.extend([match.title() for match in matches])
        
        return list(set(certifications))[:10]  # Remove duplicates and limit
    
    def extract_languages(self, text: str) -> List[str]:
        """Extract languages"""
        languages = []
        
        # Common languages
        common_languages = [
            'english', 'spanish', 'french', 'german', 'chinese', 'japanese',
            'korean', 'arabic', 'hindi', 'portuguese', 'russian', 'italian'
        ]
        
        text_lower = text.lower()
        
        for language in common_languages:
            if language in text_lower:
                languages.append(language.title())
        
        return list(set(languages))
    
    def extract_summary(self, text: str) -> str:
        """Extract professional summary"""
        summary_section = self._extract_section(text, 'summary')
        if summary_section:
            return summary_section[:500]  # Limit length
        
        # If no summary section, take first paragraph
        paragraphs = text.split('\n\n')
        if paragraphs:
            first_para = paragraphs[0].strip()
            if len(first_para) > 50 and len(first_para) < 500:
                return first_para
        
        return ""
    
    def extract_achievements(self, text: str) -> List[str]:
        """Extract achievements and accomplishments"""
        achievements = []
        
        # Achievement indicators
        achievement_patterns = [
            r'achieved\s+[^.]+',
            r'improved\s+[^.]+',
            r'increased\s+[^.]+',
            r'reduced\s+[^.]+',
            r'led\s+[^.]+',
            r'managed\s+[^.]+',
            r'developed\s+[^.]+',
            r'implemented\s+[^.]+',
            r'created\s+[^.]+',
            r'designed\s+[^.]+',
            r'awarded\s+[^.]+',
            r'recognized\s+[^.]+'
        ]
        
        for pattern in achievement_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if len(match) > 20 and len(match) < 200:  # Filter by length
                    achievements.append(match.strip().capitalize())
        
        return list(set(achievements))[:15]  # Remove duplicates and limit
    
    def _extract_section(self, text: str, section_name: str) -> str:
        """Extract specific section from text"""
        section_patterns = {
            'experience': r'(experience|work\s*history|employment|professional\s*experience)',
            'education': r'(education|academic|qualifications|degrees)',
            'skills': r'(skills|technical\s*skills|competencies|expertise)',
            'projects': r'(projects|portfolio|achievements)',
            'certifications': r'(certifications?|certificates?|credentials)',
            'summary': r'(summary|profile|objective|about)'
        }
        
        if section_name not in section_patterns:
            return ""
        
        pattern = section_patterns[section_name]
        text_lower = text.lower()
        
        # Find section start
        matches = list(re.finditer(pattern, text_lower))
        if not matches:
            return ""
        
        start = matches[0].start()
        
        # Find section end (next section or end of text)
        next_sections = []
        for other_section, other_pattern in section_patterns.items():
            if other_section != section_name:
                other_matches = list(re.finditer(other_pattern, text_lower))
                for match in other_matches:
                    if match.start() > start:
                        next_sections.append(match.start())
        
        end = min(next_sections) if next_sections else len(text)
        
        return text[start:end].strip()


if __name__ == "__main__":
    sample_resume_text = """
    John Doe
    Email: johndoe@example.com
    Phone: (123) 456-7890
    LinkedIn: linkedin.com/in/johndoe
    GitHub: github.com/johndoe
    Location: San Francisco, CA

    SUMMARY
    Software engineer with 5+ years of experience in developing backend systems.

    SKILLS
    Python, Django, REST APIs, PostgreSQL, AWS, Docker, Kubernetes

    EXPERIENCE
    Software Engineer at ABC Corp (2019 - Present)
    - Developed scalable microservices.
    - Improved API response time by 30%.

    EDUCATION
    Bachelor of Science in Computer Science, XYZ University, 2015

    PROJECTS
    Inventory Management System - Built using Django and PostgreSQL.

    CERTIFICATIONS
    AWS Certified Solutions Architect

    LANGUAGES
    English, Spanish

    ACHIEVEMENTS
    Awarded Employee of the Month for 3 consecutive quarters.
    Reduced system downtime by 25%.
    """

    parser = ResumeParser()
    result = parser.parse_resume(sample_resume_text)

    # Print parsed output
    for key, value in result.items():
        print(f"\n=== {key.upper()} ===")
        print(value if value else "None")
