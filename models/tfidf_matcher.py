import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import streamlit as st
import re
from collections import Counter

class TFIDFMatcher:
    """TF-IDF based keyword matching and analysis"""
    
    def __init__(self):
        """Initialize TF-IDF matcher"""
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 3),
            min_df=1,
            max_df=0.95
        )
        self.is_fitted = False
    
    def fit_transform(self, documents):
        """Fit TF-IDF vectorizer and transform documents"""
        try:
            tfidf_matrix = self.vectorizer.fit_transform(documents)
            self.is_fitted = True
            return tfidf_matrix
        except Exception as e:
            st.error(f"Error in TF-IDF fitting: {str(e)}")
            return None
    
    def transform(self, documents):
        """Transform documents using fitted vectorizer"""
        if not self.is_fitted:
            st.error("TF-IDF vectorizer not fitted yet!")
            return None
        
        try:
            return self.vectorizer.transform(documents)
        except Exception as e:
            st.error(f"Error in TF-IDF transformation: {str(e)}")
            return None
    
    def calculate_keyword_similarity(self, resume_text, job_description):
        """Calculate keyword similarity between resume and job description"""
        try:
            documents = [resume_text, job_description]
            tfidf_matrix = self.fit_transform(documents)
            
            if tfidf_matrix is None:
                return 0.0
            
            # Calculate cosine similarity
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            
            # Convert to percentage
            return max(0, min(100, similarity * 100))
            
        except Exception as e:
            st.error(f"Error in keyword similarity calculation: {str(e)}")
            return 0.0
    
    def extract_important_keywords(self, text, top_n=20):
        """Extract most important keywords from text using TF-IDF"""
        try:
            # Handle case where document is too short
            if len(text.split()) < 2:
                return []
            
            # Create a copy of vectorizer with adjusted parameters for single document
            single_doc_vectorizer = TfidfVectorizer(
                max_features=1000,
                stop_words='english',
                ngram_range=(1, 2),
                min_df=1,  # Allow single occurrence
                max_df=1.0  # Allow all frequencies
            )
            
            # Fit TF-IDF on the single document
            tfidf_matrix = single_doc_vectorizer.fit_transform([text])
            
            # Get feature names and scores
            feature_names = single_doc_vectorizer.get_feature_names_out()
            tfidf_scores = tfidf_matrix.toarray()[0]
            
            # Create keyword-score pairs
            keyword_scores = list(zip(feature_names, tfidf_scores))
            
            # Sort by TF-IDF score
            keyword_scores.sort(key=lambda x: x[1], reverse=True)
            
            # Return top keywords
            return [keyword for keyword, score in keyword_scores[:top_n] if score > 0]
            
        except Exception as e:
            st.error(f"Error in keyword extraction: {str(e)}")
            return []
    
    def analyze_keyword_coverage(self, resume_text, job_keywords):
        """Analyze how well resume covers job keywords"""
        if not job_keywords:
            return {'coverage_score': 0.0, 'matched_keywords': [], 'missing_keywords': job_keywords}
        
        try:
            resume_text_lower = resume_text.lower()
            matched_keywords = []
            missing_keywords = []
            
            for keyword in job_keywords:
                keyword_lower = keyword.lower()
                
                # Check for exact match or partial match
                if keyword_lower in resume_text_lower:
                    matched_keywords.append(keyword)
                else:
                    # Check for partial matches (for multi-word keywords)
                    words = keyword_lower.split()
                    if len(words) > 1:
                        if any(word in resume_text_lower for word in words):
                            matched_keywords.append(keyword)
                        else:
                            missing_keywords.append(keyword)
                    else:
                        missing_keywords.append(keyword)
            
            # Calculate coverage score
            coverage_score = (len(matched_keywords) / len(job_keywords)) * 100 if job_keywords else 0
            
            return {
                'coverage_score': coverage_score,
                'matched_keywords': matched_keywords,
                'missing_keywords': missing_keywords
            }
            
        except Exception as e:
            st.error(f"Error in keyword coverage analysis: {str(e)}")
            return {'coverage_score': 0.0, 'matched_keywords': [], 'missing_keywords': job_keywords}
    
    def extract_skills_keywords(self, text):
        """Extract skill-related keywords from text"""
        # Common skill patterns and keywords
        skill_patterns = [
            r'\b(?:python|java|javascript|c\+\+|c#|ruby|go|rust|swift|kotlin|scala|r|matlab|sql|html|css|php|perl|shell|bash)\b',
            r'\b(?:react|angular|vue|django|flask|spring|express|node\.js|laravel|rails|asp\.net)\b',
            r'\b(?:aws|azure|gcp|docker|kubernetes|jenkins|git|linux|windows|macos)\b',
            r'\b(?:machine learning|deep learning|ai|nlp|computer vision|data science|analytics)\b',
            r'\b(?:mongodb|postgresql|mysql|redis|elasticsearch|cassandra|oracle)\b',
            r'\b(?:tensorflow|pytorch|scikit-learn|pandas|numpy|matplotlib|seaborn)\b'
        ]
        
        skills = []
        text_lower = text.lower()
        
        for pattern in skill_patterns:
            matches = re.findall(pattern, text_lower, re.IGNORECASE)
            skills.extend(matches)
        
        # Also extract using TF-IDF for technical terms
        technical_keywords = self.extract_technical_keywords(text)
        skills.extend(technical_keywords)
        
        # Remove duplicates and return
        return list(set(skills))
    
    def extract_technical_keywords(self, text):
        """Extract technical keywords using TF-IDF and technical term patterns"""
        try:
            # Technical term patterns
            tech_patterns = [
                r'\b[A-Z]{2,}\b',  # Acronyms
                r'\b\w+\.js\b',    # JavaScript libraries
                r'\b\w+\.py\b',    # Python files
                r'\b\w+\+\+\b',    # C++, etc.
                r'\b[a-zA-Z]+SQL\b',  # SQL variants
                r'\b\w*[Aa]pi\w*\b',  # API related
                r'\b\w*[Cc]loud\w*\b',  # Cloud related
            ]
            
            technical_terms = []
            
            for pattern in tech_patterns:
                matches = re.findall(pattern, text)
                technical_terms.extend(matches)
            
            # Filter out common non-technical words
            non_technical = {'THE', 'AND', 'FOR', 'ARE', 'BUT', 'NOT', 'YOU', 'ALL', 'CAN', 'HER', 'WAS', 'ONE', 'OUR', 'HAD', 'BUT', 'WORDS', 'USE', 'EACH', 'WHICH', 'SHE', 'HOW', 'ITS', 'TWO', 'WHO', 'DID', 'YES', 'HIS', 'HAS', 'HAD'}
            
            technical_terms = [term for term in technical_terms if term.upper() not in non_technical and len(term) > 2]
            
            return list(set(technical_terms))
            
        except Exception as e:
            st.error(f"Error in technical keyword extraction: {str(e)}")
            return []
    
    def calculate_keyword_density(self, text, keywords):
        """Calculate keyword density in text"""
        if not keywords:
            return {}
        
        try:
            text_lower = text.lower()
            word_count = len(text.split())
            
            keyword_density = {}
            
            for keyword in keywords:
                keyword_lower = keyword.lower()
                count = text_lower.count(keyword_lower)
                density = (count / word_count) * 100 if word_count > 0 else 0
                keyword_density[keyword] = {
                    'count': count,
                    'density': density
                }
            
            return keyword_density
            
        except Exception as e:
            st.error(f"Error in keyword density calculation: {str(e)}")
            return {}
    
    def find_missing_critical_keywords(self, resume_text, job_description):
        """Find critical keywords from job description that are missing in resume"""
        try:
            # Extract keywords from job description
            job_keywords = self.extract_important_keywords(job_description, top_n=30)
            
            # Analyze coverage
            coverage_analysis = self.analyze_keyword_coverage(resume_text, job_keywords)
            
            # Identify critical missing keywords (high TF-IDF score in job description but missing in resume)
            job_tfidf = self.fit_transform([job_description])
            feature_names = self.vectorizer.get_feature_names_out()
            job_scores = job_tfidf.toarray()[0]
            
            # Get high-scoring keywords that are missing
            critical_missing = []
            for missing_keyword in coverage_analysis['missing_keywords']:
                if missing_keyword in feature_names:
                    idx = list(feature_names).index(missing_keyword)
                    if job_scores[idx] > 0.1:  # Threshold for critical keywords
                        critical_missing.append({
                            'keyword': missing_keyword,
                            'importance': job_scores[idx]
                        })
            
            # Sort by importance
            critical_missing.sort(key=lambda x: x['importance'], reverse=True)
            
            return critical_missing[:10]  # Top 10 critical missing keywords
            
        except Exception as e:
            st.error(f"Error in finding missing critical keywords: {str(e)}")
            return []
    
    def analyze_keyword_trends(self, resume_text, industry_keywords=None):
        """Analyze keyword trends and relevance"""
        if industry_keywords is None:
            industry_keywords = [
                'artificial intelligence', 'machine learning', 'data science', 'cloud computing',
                'cybersecurity', 'blockchain', 'iot', 'devops', 'agile', 'scrum',
                'microservices', 'containers', 'kubernetes', 'docker', 'ci/cd'
            ]
        
        try:
            coverage_analysis = self.analyze_keyword_coverage(resume_text, industry_keywords)
            
            trend_analysis = {
                'trending_keywords_present': coverage_analysis['matched_keywords'],
                'trending_keywords_missing': coverage_analysis['missing_keywords'],
                'trend_coverage_score': coverage_analysis['coverage_score'],
                'recommendation': self._get_trend_recommendation(coverage_analysis['coverage_score'])
            }
            
            return trend_analysis
            
        except Exception as e:
            st.error(f"Error in keyword trend analysis: {str(e)}")
            return {}
    
    def _get_trend_recommendation(self, coverage_score):
        """Get recommendation based on trend coverage score"""
        if coverage_score >= 70:
            return "Excellent! Your resume includes many trending industry keywords."
        elif coverage_score >= 50:
            return "Good coverage of industry trends. Consider adding a few more relevant keywords."
        elif coverage_score >= 30:
            return "Moderate coverage. Consider updating your resume with more current industry terms."
        else:
            return "Low coverage of trending keywords. Consider updating your skills and resume language."
