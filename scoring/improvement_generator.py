import streamlit as st
from typing import Dict, List
import re
import random

class ImprovementGenerator:
    """Generate personalized improvement suggestions for resumes"""
    
    def __init__(self):
        """Initialize improvement generator"""
        self.suggestion_types = [
            'skills_improvement',
            'keyword_optimization', 
            'format_enhancement',
            'content_strengthening',
            'experience_highlighting',
            'education_positioning'
        ]
    
    def generate_suggestions(self, resume_text: str, job_description: str, scores: Dict) -> Dict[str, List[str]]:
        """Generate comprehensive improvement suggestions"""
        try:
            suggestions = {}
            
            # Skills improvement suggestions
            suggestions['skills_improvement'] = self._generate_skills_suggestions(
                resume_text, job_description, scores.get('skills_score', 0)
            )
            
            # Keyword optimization suggestions
            suggestions['keyword_optimization'] = self._generate_keyword_suggestions(
                resume_text, job_description, scores.get('keyword_score', 0)
            )
            
            # Format enhancement suggestions
            suggestions['format_enhancement'] = self._generate_format_suggestions(
                resume_text, scores.get('format_score', 0)
            )
            
            # Content strengthening suggestions
            suggestions['content_strengthening'] = self._generate_content_suggestions(
                resume_text, job_description, scores.get('semantic_score', 0)
            )
            
            # Experience highlighting suggestions
            suggestions['experience_highlighting'] = self._generate_experience_suggestions(
                resume_text, job_description, scores.get('experience_score', 0)
            )
            
            # Education positioning suggestions
            suggestions['education_positioning'] = self._generate_education_suggestions(
                resume_text, job_description, scores.get('education_score', 0)
            )
            
            # Overall priority suggestions
            suggestions['priority_actions'] = self._generate_priority_suggestions(scores)
            
            return suggestions
            
        except Exception as e:
            st.error(f"Error generating suggestions: {str(e)}")
            return {category: [] for category in self.suggestion_types + ['priority_actions']}
    
    def _generate_skills_suggestions(self, resume_text: str, job_description: str, skills_score: float) -> List[str]:
        """Generate skills-related suggestions"""
        suggestions = []
        
        try:
            # Extract missing skills
            from models.tfidf_matcher import TFIDFMatcher
            tfidf = TFIDFMatcher()
            
            # Get job skills
            job_skills = self._extract_job_skills(job_description)
            resume_skills = self._extract_resume_skills(resume_text)
            
            missing_skills = set(skill.lower() for skill in job_skills) - set(skill.lower() for skill in resume_skills)
            
            if skills_score < 70:
                if missing_skills:
                    # Specific missing skills
                    priority_skills = list(missing_skills)[:5]  # Top 5 missing skills
                    suggestions.append(f"Add these critical skills to your resume: {', '.join(priority_skills)}")
                    
                    # Skill development suggestions
                    for skill in priority_skills[:3]:
                        suggestions.append(f"Consider taking online courses or getting certified in {skill}")
                
                # General skills improvement
                suggestions.append("Create a dedicated 'Technical Skills' section if not present")
                suggestions.append("Group skills by category (Programming Languages, Frameworks, Tools, etc.)")
                suggestions.append("Include proficiency levels for your key skills (Expert, Proficient, Familiar)")
                
            elif skills_score < 85:
                suggestions.append("Add more specific technical skills mentioned in the job description")
                suggestions.append("Include version numbers or specific tools you've used (e.g., Python 3.x, React 18)")
                
            # Industry-specific suggestions
            if 'data science' in job_description.lower() or 'machine learning' in job_description.lower():
                if not any(skill in resume_text.lower() for skill in ['python', 'r', 'sql', 'pandas', 'numpy']):
                    suggestions.append("Add data science tools like Python, R, SQL, pandas, or numpy")
                    
            if 'web development' in job_description.lower() or 'frontend' in job_description.lower():
                if not any(skill in resume_text.lower() for skill in ['html', 'css', 'javascript', 'react', 'angular']):
                    suggestions.append("Include web development technologies like HTML, CSS, JavaScript, or modern frameworks")
            
            # Soft skills suggestions
            soft_skills_in_job = self._extract_soft_skills_from_job(job_description)
            if soft_skills_in_job and not any(skill in resume_text.lower() for skill in soft_skills_in_job):
                suggestions.append(f"Highlight soft skills like {', '.join(soft_skills_in_job[:3])}")
            
        except Exception as e:
            suggestions.append("Review and update your skills section to better match job requirements")
        
        return suggestions[:8]  # Limit to 8 suggestions
    
    def _generate_keyword_suggestions(self, resume_text: str, job_description: str, keyword_score: float) -> List[str]:
        """Generate keyword optimization suggestions"""
        suggestions = []
        
        try:
            from models.tfidf_matcher import TFIDFMatcher
            tfidf = TFIDFMatcher()
            
            # Find missing critical keywords
            missing_keywords = tfidf.find_missing_critical_keywords(resume_text, job_description)
            
            if keyword_score < 60:
                if missing_keywords:
                    top_missing = [kw['keyword'] for kw in missing_keywords[:5]]
                    suggestions.append(f"Include these important keywords: {', '.join(top_missing)}")
                
                suggestions.append("Use exact phrases from the job description in your experience descriptions")
                suggestions.append("Mirror the language and terminology used in the job posting")
                suggestions.append("Include industry-specific acronyms and technical terms")
                
            elif keyword_score < 80:
                suggestions.append("Optimize keyword density by naturally incorporating job-related terms")
                suggestions.append("Use synonyms and variations of key terms throughout your resume")
            
            # Specific keyword placement advice
            suggestions.append("Place important keywords in your professional summary")
            suggestions.append("Include keywords in your job titles and descriptions where relevant")
            suggestions.append("Add keywords to your skills section and project descriptions")
            
            # ATS optimization
            if keyword_score < 70:
                suggestions.append("Use standard section headings (Experience, Skills, Education)")
                suggestions.append("Avoid headers/footers that might confuse ATS systems")
                suggestions.append("Use common fonts and avoid complex formatting")
            
        except Exception as e:
            suggestions.append("Optimize your resume with more keywords from the job description")
        
        return suggestions[:6]  # Limit to 6 suggestions
    
    def _generate_format_suggestions(self, resume_text: str, format_score: float) -> List[str]:
        """Generate format enhancement suggestions"""
        suggestions = []
        
        try:
            if format_score < 70:
                # Check for missing sections
                if not re.search(r'experience|work\s*history', resume_text, re.IGNORECASE):
                    suggestions.append("Add a clear 'Professional Experience' or 'Work History' section")
                
                if not re.search(r'skills|competencies', resume_text, re.IGNORECASE):
                    suggestions.append("Include a dedicated 'Skills' or 'Technical Skills' section")
                
                if not re.search(r'education|academic', resume_text, re.IGNORECASE):
                    suggestions.append("Add an 'Education' section with your degrees and certifications")
                
                # Contact information
                if not re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', resume_text):
                    suggestions.append("Include your email address in the contact section")
                
                if not re.search(r'\d{3}[-.]?\d{3}[-.]?\d{4}', resume_text):
                    suggestions.append("Add your phone number for easy contact")
                
                # Formatting improvements
                suggestions.append("Use bullet points to make your achievements easy to scan")
                suggestions.append("Ensure consistent formatting throughout (fonts, spacing, alignment)")
                suggestions.append("Use clear section headers to organize your content")
                
            elif format_score < 85:
                suggestions.append("Consider using action verbs to start your bullet points")
                suggestions.append("Ensure proper spacing between sections for better readability")
            
            # Length recommendations
            word_count = len(resume_text.split())
            if word_count < 200:
                suggestions.append("Expand your resume content - it appears too brief for most positions")
            elif word_count > 1000:
                suggestions.append("Consider condensing your resume - aim for 1-2 pages for most positions")
            
            # Professional presentation
            suggestions.append("Use a clean, professional font (Arial, Calibri, or Times New Roman)")
            suggestions.append("Maintain consistent margins and formatting throughout")
            suggestions.append("Save and submit your resume as a PDF to preserve formatting")
            
        except Exception as e:
            suggestions.append("Improve your resume formatting for better readability and ATS compatibility")
        
        return suggestions[:7]  # Limit to 7 suggestions
    
    def _generate_content_suggestions(self, resume_text: str, job_description: str, semantic_score: float) -> List[str]:
        """Generate content strengthening suggestions"""
        suggestions = []
        
        try:
            if semantic_score < 60:
                suggestions.append("Rewrite your experience descriptions to better align with job requirements")
                suggestions.append("Use similar language and phrasing as found in the job description")
                suggestions.append("Focus on achievements that directly relate to the target role")
                
            elif semantic_score < 80:
                suggestions.append("Strengthen the connection between your experience and job requirements")
                suggestions.append("Add more specific examples that demonstrate relevant skills")
            
            # Action verb suggestions
            weak_verbs = ['worked on', 'was responsible for', 'helped with', 'involved in']
            strong_verbs = ['developed', 'implemented', 'managed', 'led', 'created', 'optimized', 'achieved']
            
            text_lower = resume_text.lower()
            if any(weak_verb in text_lower for weak_verb in weak_verbs):
                suggestions.append(f"Replace weak phrases with strong action verbs like: {', '.join(strong_verbs[:4])}")
            
            # Quantification suggestions
            if not re.search(r'\d+%|\$\d+|\d+\s*(users|customers|projects|teams)', resume_text):
                suggestions.append("Add quantifiable achievements (percentages, dollar amounts, team sizes)")
                suggestions.append("Include metrics that demonstrate your impact and results")
            
            # Project descriptions
            if 'projects' in resume_text.lower():
                suggestions.append("Describe the business impact and technical challenges of your projects")
                suggestions.append("Include technologies used and your specific role in each project")
            
            # Professional summary
            if not re.search(r'summary|profile|objective', resume_text, re.IGNORECASE):
                suggestions.append("Add a professional summary at the top highlighting your key qualifications")
            
            # Industry alignment
            suggestions.append("Tailor your experience descriptions to emphasize relevant industry experience")
            suggestions.append("Highlight achievements that are most relevant to the target position")
            
        except Exception as e:
            suggestions.append("Strengthen your content to better match the job requirements")
        
        return suggestions[:6]  # Limit to 6 suggestions
    
    def _generate_experience_suggestions(self, resume_text: str, job_description: str, experience_score: float) -> List[str]:
        """Generate experience highlighting suggestions"""
        suggestions = []
        
        try:
            if experience_score < 60:
                # Check for experience relevance
                suggestions.append("Emphasize experience that directly relates to the job requirements")
                suggestions.append("Reorganize your experience to highlight the most relevant roles first")
                suggestions.append("Add more details about your responsibilities in relevant positions")
                
                # Years of experience
                required_years = self._extract_required_years(job_description)
                if required_years > 0:
                    suggestions.append(f"Clearly highlight if you meet the {required_years}+ years experience requirement")
            
            elif experience_score < 80:
                suggestions.append("Provide more specific examples of your relevant work experience")
                suggestions.append("Connect your past roles more clearly to the target position")
            
            # Leadership and impact
            if not any(term in resume_text.lower() for term in ['led', 'managed', 'supervised', 'mentored']):
                suggestions.append("Highlight any leadership experience or team management roles")
            
            # Industry experience
            job_industry = self._identify_job_industry(job_description)
            if job_industry and job_industry not in resume_text.lower():
                suggestions.append(f"Emphasize any {job_industry} industry experience you have")
            
            # Career progression
            suggestions.append("Show career progression and increasing responsibilities in your roles")
            suggestions.append("Highlight promotions or expanded responsibilities over time")
            
            # Remote work experience
            if 'remote' in job_description.lower() and 'remote' not in resume_text.lower():
                suggestions.append("Mention any remote work experience if relevant to the position")
            
        except Exception as e:
            suggestions.append("Better highlight your relevant work experience")
        
        return suggestions[:5]  # Limit to 5 suggestions
    
    def _generate_education_suggestions(self, resume_text: str, job_description: str, education_score: float) -> List[str]:
        """Generate education positioning suggestions"""
        suggestions = []
        
        try:
            if education_score < 60:
                # Check for education requirements
                if re.search(r'bachelor|degree|university', job_description, re.IGNORECASE):
                    if not re.search(r'bachelor|degree|university', resume_text, re.IGNORECASE):
                        suggestions.append("Clearly list your educational background including degrees earned")
                
                # Relevant coursework
                suggestions.append("Include relevant coursework if it aligns with job requirements")
                suggestions.append("Mention any academic projects related to the target role")
                
            elif education_score < 80:
                suggestions.append("Position your education to better highlight its relevance to the role")
            
            # Certifications
            if not re.search(r'certification|certified|certificate', resume_text, re.IGNORECASE):
                suggestions.append("Add any professional certifications or credentials you have earned")
                suggestions.append("Include relevant online courses or professional development")
            
            # GPA and honors
            if re.search(r'recent graduate|entry.level', job_description, re.IGNORECASE):
                suggestions.append("Include GPA if 3.5 or higher, and any academic honors")
                suggestions.append("Highlight relevant student organizations or leadership roles")
            
            # Continuous learning
            suggestions.append("Show commitment to continuous learning through courses or certifications")
            
        except Exception as e:
            suggestions.append("Better position your educational background")
        
        return suggestions[:4]  # Limit to 4 suggestions
    
    def _generate_priority_suggestions(self, scores: Dict) -> List[str]:
        """Generate priority improvement actions based on scores"""
        priority_suggestions = []
        
        try:
            # Find the lowest scoring areas
            score_areas = {
                'skills_score': 'skills alignment',
                'experience_score': 'experience relevance', 
                'education_score': 'education positioning',
                'keyword_score': 'keyword optimization',
                'semantic_score': 'content alignment',
                'format_score': 'resume formatting'
            }
            
            # Sort by score (lowest first)
            sorted_scores = sorted([(k, v) for k, v in scores.items() if k in score_areas], 
                                 key=lambda x: x[1])
            
            # Priority actions for lowest scores
            for score_key, score_value in sorted_scores[:3]:  # Top 3 priorities
                area = score_areas[score_key]
                if score_value < 50:
                    priority_suggestions.append(f"🔴 CRITICAL: Immediately improve {area} (current score: {score_value:.0f}%)")
                elif score_value < 70:
                    priority_suggestions.append(f"🟡 HIGH: Focus on improving {area} (current score: {score_value:.0f}%)")
            
            # Overall suggestions based on total score
            overall_score = scores.get('overall_score', 0)
            if overall_score < 40:
                priority_suggestions.append("🔴 Major resume overhaul needed - consider professional resume writing help")
            elif overall_score < 60:
                priority_suggestions.append("🟡 Significant improvements needed across multiple areas")
            elif overall_score < 80:
                priority_suggestions.append("🟢 Good foundation - focus on fine-tuning and optimization")
            
            # Quick wins
            if scores.get('format_score', 0) < 70:
                priority_suggestions.append("✅ Quick Win: Fix formatting issues for immediate improvement")
            if scores.get('keyword_score', 0) < 60:
                priority_suggestions.append("✅ Quick Win: Add more job-relevant keywords")
            
        except Exception as e:
            priority_suggestions.append("Focus on the areas with the lowest scores first")
        
        return priority_suggestions[:6]  # Limit to 6 priority suggestions
    
    # Helper methods
    def _extract_job_skills(self, job_description: str) -> List[str]:
        """Extract skills from job description"""
        # Common technical skills
        technical_skills = [
            'python', 'java', 'javascript', 'react', 'angular', 'vue', 'node.js',
            'django', 'flask', 'spring', 'aws', 'azure', 'docker', 'kubernetes',
            'git', 'sql', 'mongodb', 'postgresql', 'machine learning', 'ai'
        ]
        
        found_skills = []
        text_lower = job_description.lower()
        
        for skill in technical_skills:
            if skill in text_lower:
                found_skills.append(skill)
        
        return found_skills
    
    def _extract_resume_skills(self, resume_text: str) -> List[str]:
        """Extract skills from resume"""
        return self._extract_job_skills(resume_text)  # Same logic
    
    def _extract_soft_skills_from_job(self, job_description: str) -> List[str]:
        """Extract soft skills mentioned in job description"""
        soft_skills = [
            'leadership', 'communication', 'teamwork', 'problem solving',
            'analytical thinking', 'creativity', 'adaptability', 'collaboration'
        ]
        
        found_skills = []
        text_lower = job_description.lower()
        
        for skill in soft_skills:
            if skill in text_lower:
                found_skills.append(skill)
        
        return found_skills
    
    def _extract_required_years(self, job_description: str) -> int:
        """Extract required years of experience"""
        patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
            r'minimum\s*(\d+)\s*years?',
            r'at\s*least\s*(\d+)\s*years?'
        ]
        
        years = []
        for pattern in patterns:
            matches = re.findall(pattern, job_description, re.IGNORECASE)
            years.extend([int(match) for match in matches])
        
        return max(years) if years else 0
    
    def _identify_job_industry(self, job_description: str) -> str:
        """Identify the industry from job description"""
        industries = {
            'technology': ['software', 'tech', 'it', 'computer', 'digital'],
            'healthcare': ['health', 'medical', 'hospital', 'clinical'],
            'finance': ['financial', 'banking', 'investment', 'fintech'],
            'consulting': ['consulting', 'advisory', 'strategy'],
            'education': ['education', 'teaching', 'academic', 'university']
        }
        
        text_lower = job_description.lower()
        
        for industry, keywords in industries.items():
            if any(keyword in text_lower for keyword in keywords):
                return industry
        
        return None
