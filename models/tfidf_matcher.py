import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import streamlit as st
from processors.text_processor import TextProcessor


class TFIDFMatcher:
    """TF-IDF based keyword matching and analysis"""

    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            stop_words=None,  # Keep all domain-specific words
            ngram_range=(1, 2),  # Unigrams and bigrams (avoid overly sparse trigrams)
            min_df=1,  # Include even rare terms
            max_df=1.0,  # Allow frequent words (including domain ones)
            max_features=5000
        )
        self.is_fitted = False
        self.processor = TextProcessor()

    def fit_transform(self, documents):
        """Fit TF-IDF on list of documents and return matrix"""
        try:
            if len(documents) < 2:
                st.warning("TF-IDF skipped: Need at least 2 documents (resume + JD).")
                return None
            tfidf_matrix = self.vectorizer.fit_transform(documents)
            self.is_fitted = True
            return tfidf_matrix
        except Exception as e:
            st.error(f"Error in TF-IDF fitting: {str(e)}")
            return None

    def transform(self, documents):
        """Transform new documents using the fitted vectorizer"""
        if not self.is_fitted:
            st.error("TF-IDF vectorizer not fitted yet!")
            return None
        try:
            return self.vectorizer.transform(documents)
        except Exception as e:
            st.error(f"Error in TF-IDF transformation: {str(e)}")
            return None

    def calculate_keyword_similarity(self, resume_text, job_description):
        """Calculate keyword similarity between cleaned resume and job description"""
        try:
            # Step 1: Clean both texts using the shared TextProcessor

            resume_cleaned = self.processor.clean_text(resume_text)
            jd_cleaned = self.processor.clean_text(job_description)

            # Step 2: Fit and transform with TF-IDF
            documents = [resume_cleaned, jd_cleaned]
            tfidf_matrix = self.fit_transform(documents)

            if tfidf_matrix is None or tfidf_matrix.shape[1] == 0:
                st.warning("⚠️ TF-IDF matrix is empty — possibly no shared vocabulary.")
                return 0.0

            # Step 3: Compute cosine similarity
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            # Step 5: Return score
            return round(max(0, min(100, similarity * 100)), 2)

        except Exception as e:
            st.error(f"Error in keyword similarity calculation: {str(e)}")
            return 0.0
    def extract_important_keywords(self, text, top_n=20):
        """Extract top N keywords from a single document using TF-IDF"""
        try:
            if len(text.split()) < 2:
                return []

            temp_vectorizer = TfidfVectorizer(
                max_features=1000,
                stop_words='english',
                ngram_range=(1, 2),
                min_df=1,
                max_df=1.0
            )
            tfidf_matrix = temp_vectorizer.fit_transform([text])
            feature_names = temp_vectorizer.get_feature_names_out()
            scores = tfidf_matrix.toarray()[0]
            sorted_keywords = sorted(zip(feature_names, scores), key=lambda x: x[1], reverse=True)
            return [kw for kw, score in sorted_keywords[:top_n] if score > 0]
        except Exception as e:
            st.error(f"Error extracting important keywords: {str(e)}")
            return []

    def analyze_keyword_coverage(self, resume_text, job_keywords):
        """Check how many job keywords are found in the resume"""
        try:
            resume_lower = resume_text.lower()
            matched = []
            missing = []

            for keyword in job_keywords:
                keyword_lower = keyword.lower()
                if keyword_lower in resume_lower:
                    matched.append(keyword)
                else:
                    words = keyword_lower.split()
                    if len(words) > 1 and any(w in resume_lower for w in words):
                        matched.append(keyword)
                    else:
                        missing.append(keyword)

            coverage = (len(matched) / len(job_keywords)) * 100 if job_keywords else 0.0
            return {
                'coverage_score': round(coverage, 2),
                'matched_keywords': matched,
                'missing_keywords': missing
            }
        except Exception as e:
            st.error(f"Error in coverage analysis: {str(e)}")
            return {'coverage_score': 0.0, 'matched_keywords': [], 'missing_keywords': job_keywords}

    def extract_skills_keywords(self, text):
        """Extract technical/skills keywords from text using regex and TF-IDF"""
        try:
            skill_patterns = [
                r'\b(?:python|java|c\+\+|c#|javascript|sql|html|css|php|ruby|go|rust|swift|scala|matlab|bash|shell)\b',
                r'\b(?:react|angular|vue|django|flask|spring|node\.js|laravel|rails|express|asp\.net)\b',
                r'\b(?:aws|azure|gcp|docker|kubernetes|jenkins|git|linux|windows|macos)\b',
                r'\b(?:ml|ai|deep learning|data science|analytics|nlp|computer vision)\b',
                r'\b(?:mongodb|mysql|postgresql|redis|cassandra|oracle)\b',
                r'\b(?:tensorflow|pytorch|scikit-learn|pandas|numpy|matplotlib|seaborn)\b'
            ]

            skills = []
            text_lower = text.lower()
            for pattern in skill_patterns:
                skills.extend(re.findall(pattern, text_lower, re.IGNORECASE))

            skills = list(set(skills + self.extract_technical_keywords(text)))
            return skills
        except Exception as e:
            st.error(f"Error extracting skills: {str(e)}")
            return []

    def extract_technical_keywords(self, text):
        """Extract technical keywords from patterns like APIs, file extensions, acronyms"""
        try:
            patterns = [
                r'\b[A-Z]{2,}\b',
                r'\b\w+\.js\b',
                r'\b\w+\.py\b',
                r'\b\w+\+\+\b',
                r'\b[a-zA-Z]+SQL\b',
                r'\b\w*[Aa]pi\w*\b',
                r'\b\w*[Cc]loud\w*\b'
            ]

            technicals = []
            for pat in patterns:
                technicals.extend(re.findall(pat, text))

            common_words = {'THE', 'AND', 'FOR', 'ARE', 'BUT', 'NOT', 'YOU', 'ALL', 'CAN', 'HIS'}
            filtered = [kw for kw in technicals if kw.upper() not in common_words and len(kw) > 2]
            return list(set(filtered))
        except Exception as e:
            st.error(f"Error in technical keyword extraction: {str(e)}")
            return []

    def calculate_keyword_density(self, text, keywords):
        """Return keyword count and percentage usage in text"""
        try:
            if not keywords or len(text.strip()) == 0:
                return {}
            word_count = len(text.split())
            density = {}
            text_lower = text.lower()

            for kw in keywords:
                count = text_lower.count(kw.lower())
                density[kw] = {
                    'count': count,
                    'density': round((count / word_count) * 100, 2) if word_count > 0 else 0.0
                }
            return density
        except Exception as e:
            st.error(f"Error in keyword density calculation: {str(e)}")
            return {}

    def find_missing_critical_keywords(self, resume_text, job_description):
        """Find high-importance keywords in job description that are missing in resume"""
        try:
            job_keywords = self.extract_important_keywords(job_description, top_n=30)
            coverage = self.analyze_keyword_coverage(resume_text, job_keywords)

            temp_vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2), min_df=1, max_df=1.0)
            job_tfidf = temp_vectorizer.fit_transform([job_description])
            feature_names = temp_vectorizer.get_feature_names_out()
            job_scores = job_tfidf.toarray()[0]

            critical = []
            for kw in coverage['missing_keywords']:
                try:
                    idx = list(feature_names).index(kw)
                    if job_scores[idx] > 0.1:
                        critical.append({'keyword': kw, 'importance': round(job_scores[idx], 3)})
                except ValueError:
                    continue

            return sorted(critical, key=lambda x: x['importance'], reverse=True)[:10]
        except Exception as e:
            st.error(f"Error in finding missing critical keywords: {str(e)}")
            return []

    def analyze_keyword_trends(self, resume_text, industry_keywords=None):
        """Analyze presence of trending tech/industry keywords in resume"""
        try:
            if industry_keywords is None:
                industry_keywords = [
                    'artificial intelligence', 'machine learning', 'data science', 'cloud computing',
                    'cybersecurity', 'blockchain', 'iot', 'devops', 'agile', 'scrum',
                    'microservices', 'containers', 'kubernetes', 'docker', 'ci/cd'
                ]
            coverage = self.analyze_keyword_coverage(resume_text, industry_keywords)

            return {
                'trending_keywords_present': coverage['matched_keywords'],
                'trending_keywords_missing': coverage['missing_keywords'],
                'trend_coverage_score': coverage['coverage_score'],
                'recommendation': self._get_trend_recommendation(coverage['coverage_score'])
            }
        except Exception as e:
            st.error(f"Error in keyword trend analysis: {str(e)}")
            return {}

    def _get_trend_recommendation(self, score):
        """Textual feedback based on trend coverage"""
        if score >= 70:
            return "Excellent! Your resume includes many trending industry keywords."
        elif score >= 50:
            return "Good coverage. You might still add a few more current terms."
        elif score >= 30:
            return "Moderate coverage. Consider updating your resume with newer trends."
        else:
            return "Low coverage. Updating your resume with trending skills is strongly recommended."
if __name__ == "__main__":
    matcher = TFIDFMatcher()

    resume_text = """
    Data Scientist with experience in Python, SQL, ML, and cloud platforms like Azure.
    Skilled in pandas, scikit-learn, and data visualization with Power BI and Tableau.
    """

    job_description = """
    We are hiring a Data Analyst with skills in Python, data analysis, SQL, cloud tools (Azure or AWS),
    and visualization platforms like Tableau or Power BI. Machine Learning experience is a bonus.
    """

    score = matcher.calculate_keyword_similarity(resume_text, job_description)
    print(f"Keyword Similarity Score: {score} %")
