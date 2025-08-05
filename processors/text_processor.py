import re
import nltk
import spacy
import streamlit as st
from collections import Counter
from typing import Dict, List, Set
import string

class TextProcessor:

    def __init__(self):
        """Initialize text processor"""
        self.nlp = self._load_spacy_model()
        self._download_nltk_data()
    
    @st.cache_resource
    def _load_spacy_model(_self):
        """Load spaCy model with caching"""
        try:
            nlp = spacy.load("en_core_web_sm")
            return nlp
        except OSError:
            st.warning("spaCy English model not found. Some features may be limited.")
            return None
    
    def _download_nltk_data(self):
        """Download required NLTK data"""
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            try:
                nltk.download('punkt', quiet=True)
            except:
                pass
        
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            try:
                nltk.download('stopwords', quiet=True)
            except:
                pass
        
        try:
            nltk.data.find('taggers/averaged_perceptron_tagger')
        except LookupError:
            try:
                nltk.download('averaged_perceptron_tagger', quiet=True)
            except:
                pass
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        if not text:
            return ""
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep important punctuation
        text = re.sub(r'[^\w\s\.\,\-\(\)]', ' ', text)
        
        # Remove multiple spaces
        text = re.sub(r' +', ' ', text)
        
        return text.strip()
    
    def tokenize_text(self, text: str) -> List[str]:
        """Tokenize text into words"""
        try:
            from nltk.tokenize import word_tokenize
            tokens = word_tokenize(text.lower())
            # Filter out punctuation and short tokens
            tokens = [token for token in tokens if token not in string.punctuation and len(token) > 2]
            return tokens
        except:
            # Fallback to simple split
            return [word.lower().strip(string.punctuation) for word in text.split() if len(word) > 2]
    
    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        """Remove stopwords from tokens"""
        try:
            from nltk.corpus import stopwords
            stop_words = set(stopwords.words('english'))
            return [token for token in tokens if token not in stop_words]
        except:
            # Fallback stopwords list
            basic_stopwords = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'can', 'this', 'that', 'these', 'those'}
            return [token for token in tokens if token not in basic_stopwords]
    
    def extract_pos_tags(self, text: str) -> List[tuple]:
        """Extract part-of-speech tags"""
        try:
            from nltk import pos_tag
            tokens = self.tokenize_text(text)
            return pos_tag(tokens)
        except:
            return []
    
    def extract_entities(self, text: str) -> List[Dict]:
        """Extract named entities using spaCy"""
        if not self.nlp:
            return []
        
        try:
            doc = self.nlp(text)
            entities = []
            for ent in doc.ents:
                entities.append({
                    'text': ent.text,
                    'label': ent.label_,
                    'description': spacy.explain(ent.label_)
                })
            return entities
        except Exception as e:
            st.error(f"Error in entity extraction: {str(e)}")
            return []
    
    def process_resume(self, resume_text: str) -> Dict:
        """Process resume text and extract features"""
        try:
            # Clean text
            cleaned_text = self.clean_text(resume_text)
            
            # Tokenize
            tokens = self.tokenize_text(cleaned_text)
            
            # Remove stopwords
            filtered_tokens = self.remove_stopwords(tokens)
            
            # Extract entities
            entities = self.extract_entities(cleaned_text)
            
            # Calculate text statistics
            stats = self._calculate_text_stats(resume_text, tokens)
            
            # Extract technical terms
            technical_terms = self._extract_technical_terms(filtered_tokens)
            
            # Extract soft skills
            soft_skills = self._extract_soft_skills(cleaned_text)
            
            # Extract action verbs
            action_verbs = self._extract_action_verbs(cleaned_text)
            
            processed_data = {
                'cleaned_text': cleaned_text,
                'tokens': filtered_tokens,
                'entities': entities,
                'statistics': stats,
                'technical_terms': technical_terms,
                'soft_skills': soft_skills,
                'action_verbs': action_verbs,
                'readability_score': self._calculate_readability_score(cleaned_text)
            }
            
            return processed_data
            
        except Exception as e:
            st.error(f"Error in text processing: {str(e)}")
            return {}
    
    def analyze_job_description(self, job_text: str) -> Dict:
        """Analyze job description and extract requirements"""
        try:
            # Clean text
            cleaned_text = self.clean_text(job_text)
            
            # Extract requirements
            requirements = self._extract_requirements(cleaned_text)
            
            # Extract skills
            skills = self._extract_job_skills(cleaned_text)
            
            # Determine experience level
            experience_level = self._determine_experience_level(cleaned_text)
            
            # Extract education requirements
            education_requirements = self._extract_education_requirements(cleaned_text)
            
            # Extract responsibilities
            responsibilities = self._extract_responsibilities(cleaned_text)
            
            # Extract company information
            company_info = self._extract_company_info(cleaned_text)
            
            analysis = {
                'cleaned_text': cleaned_text,
                'requirements': requirements,
                'skills': skills,
                'experience_level': experience_level,
                'education_requirements': education_requirements,
                'responsibilities': responsibilities,
                'company_info': company_info,
                'priority_keywords': self._extract_priority_keywords(cleaned_text)
            }
            
            return analysis
            
        except Exception as e:
            st.error(f"Error in job description analysis: {str(e)}")
            return {}
    
    def _calculate_text_stats(self, text: str, tokens: List[str]) -> Dict:
        """Calculate text statistics"""
        stats = {
            'character_count': len(text),
            'word_count': len(text.split()),
            'sentence_count': len(re.split(r'[.!?]+', text)),
            'paragraph_count': len(text.split('\n\n')),
            'unique_words': len(set(tokens)),
            'average_word_length': sum(len(word) for word in tokens) / len(tokens) if tokens else 0,
            'lexical_diversity': len(set(tokens)) / len(tokens) if tokens else 0
        }
        return stats
    
    def _extract_technical_terms(self, tokens: List[str]) -> List[str]:
        """Extract technical terms from tokens"""
        # Technical terms patterns
        technical_indicators = [
            'api', 'framework', 'library', 'database', 'server', 'client',
            'algorithm', 'architecture', 'protocol', 'security', 'encryption',
            'automation', 'integration', 'optimization', 'scalability',
            'deployment', 'monitoring', 'testing', 'debugging', 'version'
        ]
        
        technical_terms = []
        for token in tokens:
            if any(indicator in token.lower() for indicator in technical_indicators):
                technical_terms.append(token)
            elif token.isupper() and len(token) > 2:  # Acronyms
                technical_terms.append(token)
            elif any(char.isdigit() for char in token) and any(char.isalpha() for char in token):  # Alphanumeric
                technical_terms.append(token)
        
        return list(set(technical_terms))
    
    def _extract_soft_skills(self, text: str) -> List[str]:
        """Extract soft skills from text"""
        soft_skills_keywords = [
            'leadership', 'communication', 'teamwork', 'problem solving',
            'analytical thinking', 'creativity', 'adaptability', 'time management',
            'project management', 'collaboration', 'critical thinking',
            'decision making', 'conflict resolution', 'mentoring',
            'presentation', 'negotiation', 'customer service', 'attention to detail'
        ]
        
        text_lower = text.lower()
        found_skills = []
        
        for skill in soft_skills_keywords:
            if skill in text_lower:
                found_skills.append(skill.title())
        
        return found_skills
    
    def _extract_action_verbs(self, text: str) -> List[str]:
        """Extract action verbs from text"""
        action_verbs = [
            'achieved', 'developed', 'implemented', 'managed', 'led', 'created',
            'designed', 'built', 'improved', 'optimized', 'delivered', 'executed',
            'coordinated', 'supervised', 'trained', 'mentored', 'analyzed',
            'researched', 'collaborated', 'contributed', 'initiated', 'established',
            'maintained', 'resolved', 'troubleshot', 'automated', 'streamlined'
        ]
        
        text_lower = text.lower()
        found_verbs = []
        
        for verb in action_verbs:
            if verb in text_lower:
                found_verbs.append(verb.capitalize())
        
        return list(set(found_verbs))
    
    def _calculate_readability_score(self, text: str) -> float:
        """Calculate simple readability score"""
        if not text:
            return 0.0
        
        # Simple readability based on average sentence and word length
        sentences = re.split(r'[.!?]+', text)
        words = text.split()
        
        if not sentences or not words:
            return 0.0
        
        avg_sentence_length = len(words) / len(sentences)
        avg_word_length = sum(len(word) for word in words) / len(words)
        
        # Simple scoring (higher is better readability)
        readability = max(0, 100 - (avg_sentence_length * 2) - (avg_word_length * 10))
        return min(100, readability)
    
    def _extract_requirements(self, text: str) -> List[str]:
        """Extract requirements from job description"""
        requirements = []
        
        # Look for requirements sections
        req_patterns = [
            r'requirements?:([^:]+?)(?:responsibilities?:|qualifications?:|$)',
            r'qualifications?:([^:]+?)(?:requirements?:|responsibilities?:|$)',
            r'must have:([^:]+?)(?:requirements?:|responsibilities?:|$)'
        ]
        
        for pattern in req_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE | re.DOTALL)
            for match in matches:
                # Split by bullet points or new lines
                reqs = re.split(r'[\n\•\-]', match)
                for req in reqs:
                    req = req.strip()
                    if req and len(req) > 10:
                        requirements.append(req)
        
        return requirements[:15]  # Limit to 15 requirements
    
    def _extract_job_skills(self, text: str) -> List[str]:
        """Extract skills from job description"""
        skills = []
        
        # Technical skills patterns
        technical_skills = [
            'python', 'java', 'javascript', 'react', 'angular', 'node.js',
            'aws', 'azure', 'docker', 'kubernetes', 'sql', 'mongodb',
            'machine learning', 'data science', 'artificial intelligence',
            'git', 'jenkins', 'agile', 'scrum', 'devops'
        ]
        
        text_lower = text.lower()
        
        for skill in technical_skills:
            if skill in text_lower:
                skills.append(skill.title())
        
        # Extract from skills section if present
        skills_section = re.search(r'skills?:([^:]+?)(?:\n\n|$)', text, re.IGNORECASE | re.DOTALL)
        if skills_section:
            section_text = skills_section.group(1)
            section_skills = re.split(r'[,\n\•\-]', section_text)
            for skill in section_skills:
                skill = skill.strip()
                if skill and len(skill) > 2 and len(skill) < 50:
                    skills.append(skill.title())
        
        return list(set(skills))[:30]  # Remove duplicates and limit

    def _determine_experience_level(self, text: str) -> str:
        text_lower = text.lower()

        if re.search(r'\b(fresher|0[\+]?|no experience|entry[- ]level)\b', text_lower):
            return 'Fresher'
        elif re.search(r'\b(1|2)[\+]?[\s\-]*years?', text_lower):
            return 'Junior'
        elif re.search(r'\b(3|4|5)[\+]?[\s\-]*years?', text_lower):
            return 'Mid-level'
        elif re.search(r'\b(6|7|8|9|10)[\+]?[\s\-]*years?|senior|lead|principal', text_lower):
            return 'Senior'
        else:
            return 'Not specified'

    def _extract_education_requirements(self, text: str) -> List[str]:
        """Extract education requirements"""
        education_requirements = []
        
        education_patterns = [
            r'bachelor\'?s?\s+degree',
            r'master\'?s?\s+degree',
            r'phd',
            r'doctorate',
            r'b\.?s\.?',
            r'm\.?s\.?',
            r'computer science',
            r'engineering',
            r'mathematics',
            r'statistics'
        ]
        
        text_lower = text.lower()
        
        for pattern in education_patterns:
            matches = re.findall(pattern, text_lower)
            for match in matches:
                education_requirements.append(match.title())
        
        return list(set(education_requirements))
    
    def _extract_responsibilities(self, text: str) -> List[str]:
        """Extract job responsibilities"""
        responsibilities = []
        
        # Look for responsibilities section
        resp_patterns = [
            r'responsibilities?:([^:]+?)(?:requirements?:|qualifications?:|$)',
            r'duties:([^:]+?)(?:requirements?:|qualifications?:|$)',
            r'role:([^:]+?)(?:requirements?:|qualifications?:|$)'
        ]
        
        for pattern in resp_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE | re.DOTALL)
            for match in matches:
                # Split by bullet points or new lines
                resps = re.split(r'[\n\•\-]', match)
                for resp in resps:
                    resp = resp.strip()
                    if resp and len(resp) > 10:
                        responsibilities.append(resp)
        
        return responsibilities[:10]  # Limit to 10 responsibilities
    
    def _extract_company_info(self, text: str) -> Dict:
        """Extract company information"""
        company_info = {}
        
        # Extract company size indicators
        if any(term in text.lower() for term in ['startup', 'small company', 'growing company']):
            company_info['size'] = 'Small'
        elif any(term in text.lower() for term in ['enterprise', 'fortune 500', 'large company']):
            company_info['size'] = 'Large'
        else:
            company_info['size'] = 'Unknown'
        
        # Extract industry indicators
        industries = ['technology', 'healthcare', 'finance', 'education', 'retail', 'manufacturing']
        for industry in industries:
            if industry in text.lower():
                company_info['industry'] = industry.title()
                break
        
        return company_info

    
    def _extract_priority_keywords(self, text: str) -> List[str]:
        """Extract priority keywords that appear frequently"""
        # Clean and tokenize
        tokens = self.tokenize_text(text)
        filtered_tokens = self.remove_stopwords(tokens)
        
        # Count frequency
        word_freq = Counter(filtered_tokens)
        
        # Get most common words (excluding very common ones)
        common_words = word_freq.most_common(20)
        priority_keywords = [word for word, freq in common_words if freq > 1 and len(word) > 3]
        
        return priority_keywords[:15]  # Top 15 priority keywords
if __name__ == "__main__":
    sample_resume = """
    John Doe is a software engineer with 5+ years of experience in backend development. 
    Skilled in Python, Django, and RESTful API development. Strong communication and leadership abilities. 
    Managed projects using Agile methodologies. Holds a Bachelor's degree in Computer Science.
    """

    sample_job = """
    Job Title: Senior Backend Developer  
    Company: Tech Solutions Inc  
    Location: Remote  
    Requirements:  
    - 5+ years of experience in software engineering  
    - Proficiency in Python and Django  
    - Experience with RESTful APIs and microservices  
    - Excellent communication skills  
    - Bachelor's degree in Computer Science or related field  
    Responsibilities:  
    - Design, develop, and maintain scalable backend systems  
    - Collaborate with cross-functional teams  
    - Participate in code reviews and mentor junior developers  
    """

    processor = TextProcessor()

    print("\n=== Resume Processing ===")
    resume_result = processor.process_resume(sample_resume)
    for key, value in resume_result.items():
        print(f"\n{key.upper()}:\n{value}")

    print("\n=== Job Description Analysis ===")
    job_result = processor.analyze_job_description(sample_job)
    for key, value in job_result.items():
        print(f"\n{key.upper()}:\n{value}")
