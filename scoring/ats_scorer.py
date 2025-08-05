
import numpy as np
import streamlit as st
from typing import Dict, List
import re
from collections import Counter

class ATSScorer:

    def __init__(self):
        """Initialize ATS scorer with weights"""
        self.weights = {
            'skills_score': 0.25,      # 25% - Skills matching
            'experience_score': 0.20,  # 20% - Experience relevance
            'education_score': 0.15,   # 15% - Education matching
            'keyword_score': 0.20,     # 20% - Keyword density
            'semantic_score': 0.15,    # 15% - Semantic similarity
            'format_score': 0.05       # 5% - Resume format quality
        }
    
    def calculate_comprehensive_score(self, resume_text: str, job_description: str, 
                                    bert_analyzer, tfidf_matcher) -> Dict:
        """Calculate comprehensive ATS score"""
        try:
            scores = {}
            
            # Skills matching score
            scores['skills_score'] = self.calculate_skills_score(resume_text, job_description)
            
            # Experience relevance score
            scores['experience_score'] = self.calculate_experience_score(resume_text, job_description)
            
            # Education matching score
            scores['education_score'] = self.calculate_education_score(resume_text, job_description)
            
            # Keyword density score
            scores['keyword_score'] = tfidf_matcher.calculate_keyword_similarity(resume_text, job_description)
            
            # Semantic similarity score
            scores['semantic_score'] = bert_analyzer.calculate_semantic_similarity(resume_text, job_description)
            
            # Format quality score
            scores['format_score'] = self.calculate_format_score(resume_text)
            
            # Calculate overall weighted score
            overall_score = sum(scores[key] * self.weights[key] for key in scores.keys())
            scores['overall_score'] = min(100, max(0, overall_score))
            
            # Additional detailed scores
            scores['detailed_analysis'] = self.get_detailed_analysis(resume_text, job_description, scores)
            
            return scores
            
        except Exception as e:
            st.error(f"Error in comprehensive scoring: {str(e)}")
            # Return default scores
            return {
                'skills_score': 0.0,
                'experience_score': 0.0,
                'education_score': 0.0,
                'keyword_score': 0.0,
                'semantic_score': 0.0,
                'format_score': 50.0,
                'overall_score': 0.0,
                'detailed_analysis': {}
            }
    
    def calculate_skills_score(self, resume_text: str, job_description: str) -> float:
        """Calculate skills matching score"""
        try:
            # Extract skills from both texts
            resume_skills = self._extract_skills_from_text(resume_text)
            job_skills = self._extract_skills_from_text(job_description)
            
            if not job_skills:
                return 50.0  # Neutral score if no job skills found
            
            # Calculate exact matches
            matched_skills = set(skill.lower() for skill in resume_skills) & set(skill.lower() for skill in job_skills)
            exact_match_score = (len(matched_skills) / len(job_skills)) * 100
            
            # Calculate partial matches
            partial_matches = 0
            for job_skill in job_skills:
                job_skill_lower = job_skill.lower()
                for resume_skill in resume_skills:
                    resume_skill_lower = resume_skill.lower()
                    if job_skill_lower not in [s.lower() for s in matched_skills]:
                        if self._is_partial_match(job_skill_lower, resume_skill_lower):
                            partial_matches += 1
                            break
            
            partial_match_score = (partial_matches / len(job_skills)) * 50  # Partial matches worth 50%
            
            total_score = min(100, exact_match_score + partial_match_score)
            return total_score
            
        except Exception as e:
            st.error(f"Error in skills scoring: {str(e)}")
            return 0.0
    
    def calculate_experience_score(self, resume_text: str, job_description: str) -> float:
        """Calculate experience relevance score"""
        try:
            # Extract years of experience
            resume_years = self._extract_years_of_experience(resume_text)
            required_years = self._extract_required_experience(job_description)
            
            # Extract experience domains
            resume_domains = self._extract_experience_domains(resume_text)
            job_domains = self._extract_experience_domains(job_description)
            
            # Score based on years of experience
            years_score = 0
            if required_years > 0:
                if resume_years >= required_years:
                    years_score = 100
                elif resume_years >= required_years * 0.8:
                    years_score = 80
                elif resume_years >= required_years * 0.6:
                    years_score = 60
                else:
                    years_score = (resume_years / required_years) * 60
            else:
                years_score = 70  # Neutral score if no specific requirement
            
            # Score based on domain relevance
            domain_score = 0
            if job_domains:
                matched_domains = set(domain.lower() for domain in resume_domains) & set(domain.lower() for domain in job_domains)
                domain_score = (len(matched_domains) / len(job_domains)) * 100
            else:
                domain_score = 50  # Neutral score
            
            # Combine scores (60% years, 40% domains)
            final_score = (years_score * 0.6) + (domain_score * 0.4)
            return min(100, max(0, final_score))
            
        except Exception as e:
            st.error(f"Error in experience scoring: {str(e)}")
            return 50.0
    
    def calculate_education_score(self, resume_text: str, job_description: str) -> float:
        """Calculate education matching score"""
        try:
            # Extract education information
            resume_education = self._extract_education_info(resume_text)
            required_education = self._extract_required_education(job_description)
            
            if not required_education:
                return 70.0  # Neutral score if no specific requirement
            
            score = 0
            
            # Check degree level matching
            resume_degree_level = self._get_degree_level(resume_education)
            required_degree_level = self._get_degree_level(required_education)
            
            if resume_degree_level >= required_degree_level:
                score += 70
            elif resume_degree_level >= required_degree_level - 1:
                score += 50
            else:
                score += 20
            
            # Check field of study matching
            resume_fields = self._extract_education_fields(resume_education)
            required_fields = self._extract_education_fields(required_education)
            
            if required_fields:
                field_matches = set(field.lower() for field in resume_fields) & set(field.lower() for field in required_fields)
                field_score = (len(field_matches) / len(required_fields)) * 30
                score += field_score
            
            return min(100, max(0, score))
            
        except Exception as e:
            st.error(f"Error in education scoring: {str(e)}")
            return 50.0
    
    def calculate_format_score(self, resume_text: str) -> float:
        """Calculate resume format quality score"""
        try:
            score = 0
            
            # Check for proper sections
            sections = ['experience', 'skills', 'education']
            section_patterns = {
                'experience': r'(experience|work\s*history|employment)',
                'skills': r'(skills|technical\s*skills|competencies)',
                'education': r'(education|academic|qualifications)'
            }
            
            found_sections = 0
            for section, pattern in section_patterns.items():
                if re.search(pattern, resume_text, re.IGNORECASE):
                    found_sections += 1
            
            score += (found_sections / len(sections)) * 30
            
            # Check for contact information
            contact_score = 0
            if re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', resume_text):
                contact_score += 10  # Email
            if re.search(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', resume_text):
                contact_score += 10  # Phone
            
            score += contact_score
            
            # Check for proper formatting indicators
            formatting_score = 0
            
            # Check for bullet points or structure
            if '•' in resume_text or '-' in resume_text:
                formatting_score += 10
            
            # Check for proper capitalization
            lines = resume_text.split('\n')
            properly_capitalized_lines = sum(1 for line in lines if line.strip() and line.strip()[0].isupper())
            if lines:
                cap_ratio = properly_capitalized_lines / len(lines)
                formatting_score += cap_ratio * 10
            
            # Check length (not too short, not too long)
            word_count = len(resume_text.split())
            if 200 <= word_count <= 1000:
                formatting_score += 20
            elif 100 <= word_count <= 1500:
                formatting_score += 15
            else:
                formatting_score += 5
            
            score += formatting_score
            
            return min(100, max(0, score))
            
        except Exception as e:
            st.error(f"Error in format scoring: {str(e)}")
            return 50.0
    
    def get_detailed_analysis(self, resume_text: str, job_description: str, scores: Dict) -> Dict:
        """Get detailed analysis breakdown"""
        analysis = {
            'strengths': [],
            'weaknesses': [],
            'recommendations': [],
            'keyword_analysis': {},
            'section_analysis': {}
        }
        
        try:
            # Identify strengths
            if scores['skills_score'] >= 80:
                analysis['strengths'].append("Strong skills alignment with job requirements")
            if scores['experience_score'] >= 80:
                analysis['strengths'].append("Relevant experience matches job expectations")
            if scores['semantic_score'] >= 70:
                analysis['strengths'].append("Good semantic match with job description")
            if scores['format_score'] >= 80:
                analysis['strengths'].append("Well-formatted and structured resume")
            
            # Identify weaknesses
            if scores['skills_score'] < 50:
                analysis['weaknesses'].append("Limited skills match with job requirements")
            if scores['experience_score'] < 50:
                analysis['weaknesses'].append("Experience may not fully align with job needs")
            if scores['keyword_score'] < 40:
                analysis['weaknesses'].append("Low keyword density matching job description")
            if scores['format_score'] < 60:
                analysis['weaknesses'].append("Resume formatting could be improved")
            
            # Generate recommendations
            if scores['skills_score'] < 70:
                analysis['recommendations'].append("Add more relevant technical skills mentioned in the job description")
            if scores['keyword_score'] < 60:
                analysis['recommendations'].append("Include more keywords from the job posting")
            if scores['semantic_score'] < 60:
                analysis['recommendations'].append("Align your experience descriptions more closely with job requirements")
            if scores['format_score'] < 70:
                analysis['recommendations'].append("Improve resume structure and formatting")
            
            # Keyword analysis
            analysis['keyword_analysis'] = self._analyze_keywords(resume_text, job_description)
            
            # Section analysis
            analysis['section_analysis'] = self._analyze_sections(resume_text)
            
            return analysis
            
        except Exception as e:
            st.error(f"Error in detailed analysis: {str(e)}")
            return analysis
    
    def _extract_skills_from_text(self, text: str) -> List[str]:
        """Extract skills from text"""
        # Common technical skills
        technical_skills = [
            'python', 'java', 'javascript', 'react', 'angular', 'vue', 'node.js',
            'django', 'flask', 'spring', 'aws', 'azure', 'docker', 'kubernetes',
            'git', 'sql', 'mongodb', 'postgresql', 'machine learning', 'ai',
            'data science', 'html', 'css', 'linux', 'windows', 'agile', 'scrum'
        ]
        
        found_skills = []
        text_lower = text.lower()
        
        for skill in technical_skills:
            if skill in text_lower:
                found_skills.append(skill)
        
        # Extract from skills section if present
        skills_match = re.search(r'skills?:(.+?)(?:\n\n|\n[A-Z]|$)', text, re.IGNORECASE | re.DOTALL)
        if skills_match:
            skills_section = skills_match.group(1)
            # Split by common separators
            section_skills = re.split(r'[,\n\•\-\|]', skills_section)
            for skill in section_skills:
                skill = skill.strip()
                if skill and len(skill) > 2 and len(skill) < 30:
                    found_skills.append(skill.lower())
        
        return list(set(found_skills))
    
    def _is_partial_match(self, skill1: str, skill2: str) -> bool:
        """Check if two skills are partially matching"""
        # Simple partial matching logic
        words1 = skill1.split()
        words2 = skill2.split()
        
        # Check if any word from skill1 is in skill2 or vice versa
        return any(word in skill2 for word in words1) or any(word in skill1 for word in words2)
    
    def _extract_years_of_experience(self, text: str) -> int:
        """Extract years of experience from resume"""
        # Look for patterns like "5 years", "3+ years", etc.
        patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
            r'(\d+)\+?\s*years?\s*in',
            r'over\s*(\d+)\s*years?',
            r'more\s*than\s*(\d+)\s*years?'
        ]
        
        years = []
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            years.extend([int(match) for match in matches])
        
        return max(years) if years else 0
    
    def _extract_required_experience(self, text: str) -> int:
        """Extract required years of experience from job description"""
        patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience\s*required',
            r'minimum\s*(\d+)\s*years?',
            r'at\s*least\s*(\d+)\s*years?',
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience'
        ]
        
        years = []
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            years.extend([int(match) for match in matches])
        
        return max(years) if years else 0
    
    def _extract_experience_domains(self, text: str) -> List[str]:
        """Extract experience domains/industries"""
        domains = [
            'software development', 'web development', 'data science', 'machine learning',
            'artificial intelligence', 'cybersecurity', 'cloud computing', 'devops',
            'mobile development', 'frontend', 'backend', 'full stack', 'database',
            'analytics', 'consulting', 'project management', 'product management'
        ]
        
        found_domains = []
        text_lower = text.lower()
        
        for domain in domains:
            if domain in text_lower:
                found_domains.append(domain)
        
        return found_domains
    
    def _extract_education_info(self, text: str) -> List[str]:
        """Extract education information"""
        education_patterns = [
            r'bachelor\'?s?\s+(?:degree\s+)?(?:in\s+)?(\w+(?:\s+\w+)*)',
            r'master\'?s?\s+(?:degree\s+)?(?:in\s+)?(\w+(?:\s+\w+)*)',
            r'phd\s+(?:in\s+)?(\w+(?:\s+\w+)*)',
            r'b\.?s\.?\s+(?:in\s+)?(\w+(?:\s+\w+)*)',
            r'm\.?s\.?\s+(?:in\s+)?(\w+(?:\s+\w+)*)'
        ]
        
        education = []
        for pattern in education_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            education.extend(matches)
        
        return education
    
    def _extract_required_education(self, text: str) -> List[str]:
        """Extract required education from job description"""
        return self._extract_education_info(text)  # Same logic for now
    
    def _get_degree_level(self, education_list: List[str]) -> int:
        """Get numerical degree level (0=none, 1=bachelor, 2=master, 3=phd)"""
        text = ' '.join(education_list).lower()
        
        if any(term in text for term in ['phd', 'doctorate']):
            return 3
        elif any(term in text for term in ['master', 'm.s', 'm.a']):
            return 2
        elif any(term in text for term in ['bachelor', 'b.s', 'b.a']):
            return 1
        else:
            return 0
    
    def _extract_education_fields(self, education_list: List[str]) -> List[str]:
        """Extract fields of study"""
        common_fields = [
            'computer science', 'engineering', 'mathematics', 'statistics',
            'physics', 'business', 'economics', 'psychology', 'biology',
            'chemistry', 'information technology', 'data science'
        ]
        
        found_fields = []
        text = ' '.join(education_list).lower()
        
        for field in common_fields:
            if field in text:
                found_fields.append(field)
        
        return found_fields
    
    def _analyze_keywords(self, resume_text: str, job_description: str) -> Dict:
        """Analyze keyword usage"""
        from models.tfidf_matcher import TFIDFMatcher
        
        tfidf = TFIDFMatcher()
        job_keywords = tfidf.extract_important_keywords(job_description, top_n=20)
        coverage = tfidf.analyze_keyword_coverage(resume_text, job_keywords)
        
        return {
            'total_keywords': len(job_keywords),
            'matched_keywords': len(coverage['matched_keywords']),
            'missing_keywords': coverage['missing_keywords'][:10],  # Top 10 missing
            'coverage_percentage': coverage['coverage_score']
        }
    
    def _analyze_sections(self, resume_text: str) -> Dict:
        """Analyze resume sections"""
        sections = {
            'contact': bool(re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', resume_text)),
            'experience': bool(re.search(r'experience|work\s*history', resume_text, re.IGNORECASE)),
            'education': bool(re.search(r'education|academic', resume_text, re.IGNORECASE)),
            'skills': bool(re.search(r'skills|competencies', resume_text, re.IGNORECASE)),
            'projects': bool(re.search(r'projects|portfolio', resume_text, re.IGNORECASE))
        }
        
        return {
            'sections_present': list(k for k, v in sections.items() if v),
            'sections_missing': list(k for k, v in sections.items() if not v),
            'completeness_score': (sum(sections.values()) / len(sections)) * 100
        }
if __name__ == "__main__":
    from models.bert_analyzer import BERTAnalyzer
    from models.tfidf_matcher import TFIDFMatcher

    # Sample test resume and job description
    resume = """
    Data Scientist with experience in Python, NLP, machine learning, and cloud technologies like AWS and Azure.
    Proficient in PyTorch, TensorFlow, and data visualization.
    Worked on several projects using BERT and transformers.
    Master's degree in Computer Science.
    """

    job_description = """
    We are looking for a Machine Learning Engineer with 3+ years of experience in NLP and deep learning.
    Required skills include Python, PyTorch, BERT, and experience with cloud platforms like AWS or Azure.
    Education required: Master’s in Computer Science or related field.
    """

    # Initialize all necessary components
    bert_analyzer = BERTAnalyzer()
    tfidf_matcher = TFIDFMatcher()
    scorer = ATSScorer()

    # Run the scoring function
    result = scorer.calculate_comprehensive_score(resume, job_description, bert_analyzer, tfidf_matcher)

    # Print the results
    print("✅ ATS Scoring Result:\n")
    for key, value in result.items():
        if isinstance(value, dict):
            print(f"{key}:")
            for sub_key, sub_value in value.items():
                print(f"  {sub_key}: {sub_value}")
        else:
            print(f"{key}: {value}")
