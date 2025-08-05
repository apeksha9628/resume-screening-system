import os
import numpy as np
import streamlit as st
from sklearn.metrics.pairwise import cosine_similarity

try:
    from transformers import AutoTokenizer, AutoModel
    import torch
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False

try:
    from sentence_transformers import SentenceTransformer
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError:
    SENTENCE_TRANSFORMERS_AVAILABLE = False

if not TRANSFORMERS_AVAILABLE and not SENTENCE_TRANSFORMERS_AVAILABLE:
    st.info("ℹ️ Using TF-IDF analysis. For enhanced semantic analysis, advanced ML libraries can be installed separately.")

class BERTAnalyzer:
    """BERT-based semantic analysis for resume-job matching"""
    
    def __init__(self, model_name='sentence-transformers/all-MiniLM-L6-v2'):
        """Initialize BERT analyzer with a lightweight sentence transformer model"""
        self.model_name = model_name
        self.tokenizer = None
        self.model = None
        self._load_model()
    
    @st.cache_resource
    def _load_model(_self):
        """Load BERT model and tokenizer with caching"""
        if SENTENCE_TRANSFORMERS_AVAILABLE:
            try:
                from sentence_transformers import SentenceTransformer
                _self.model = SentenceTransformer(_self.model_name)
                return _self.model
            except Exception as e:
                st.warning(f"Failed to load sentence transformer: {e}")
        
        if TRANSFORMERS_AVAILABLE:
            try:
                # Fallback to transformers library
                _self.tokenizer = AutoTokenizer.from_pretrained(_self.model_name)
                _self.model = AutoModel.from_pretrained(_self.model_name)
                return _self.model
            except Exception as e:
                st.warning(f"Failed to load transformer model: {e}")
        
        # If no ML libraries available, return None
        _self.model = None
        return None
    
    def get_embeddings(self, texts):
        """Get BERT embeddings for texts"""
        if self.model is None:
            # Return simple embeddings based on text length and complexity
            embeddings = []
            for text in texts:
                # Create deterministic embeddings based on text features
                words = text.lower().split()
                embedding = np.zeros(384)
                for i, word in enumerate(words[:384]):
                    embedding[i % 384] += hash(word) % 10 / 10.0
                embeddings.append(embedding)
            return np.array(embeddings)
            
        if hasattr(self.model, 'encode'):
            # Using sentence-transformers
            embeddings = self.model.encode(texts, convert_to_tensor=True)
            return embeddings.cpu().numpy()
        else:
            # Using transformers library
            embeddings = []
            for text in texts:
                inputs = self.tokenizer(text, return_tensors="pt", 
                                      truncation=True, padding=True, max_length=512)
                with torch.no_grad():
                    outputs = self.model(**inputs)
                    # Use mean pooling
                    embedding = outputs.last_hidden_state.mean(dim=1)
                    embeddings.append(embedding.numpy())
            return np.vstack(embeddings)
    
    def calculate_semantic_similarity(self, resume_text, job_description):
        """Calculate semantic similarity between resume and job description"""
        try:
            if self.model is None:
                # Fallback to simple text similarity
                from models.tfidf_matcher import TFIDFMatcher
                tfidf = TFIDFMatcher()
                return tfidf.calculate_keyword_similarity(resume_text, job_description)
            
            # Split texts into chunks if too long
            resume_chunks = self._chunk_text(resume_text)
            job_chunks = self._chunk_text(job_description)
            
            # Get embeddings
            resume_embeddings = self.get_embeddings(resume_chunks)
            job_embeddings = self.get_embeddings(job_chunks)
            
            # Calculate average embeddings
            resume_avg = np.mean(resume_embeddings, axis=0).reshape(1, -1)
            job_avg = np.mean(job_embeddings, axis=0).reshape(1, -1)
            
            # Calculate cosine similarity
            similarity = cosine_similarity(resume_avg, job_avg)[0][0]
            
            # Convert to percentage
            return max(0, min(100, similarity * 100))
            
        except Exception as e:
            st.error(f"Error in semantic similarity calculation: {str(e)}")
            return 0.0
    
    def analyze_skills_semantic_match(self, resume_skills, job_skills):
        """Analyze semantic similarity between resume and job skills"""
        if not resume_skills or not job_skills:
            return 0.0
        
        try:
            # Get embeddings for skills
            resume_embeddings = self.get_embeddings(resume_skills)
            job_embeddings = self.get_embeddings(job_skills)
            
            # Calculate similarity matrix
            similarity_matrix = cosine_similarity(resume_embeddings, job_embeddings)
            
            # Find best matches for each job skill
            max_similarities = np.max(similarity_matrix, axis=0)
            
            # Calculate average similarity
            avg_similarity = np.mean(max_similarities)
            
            return max(0, min(100, avg_similarity * 100))
            
        except Exception as e:
            st.error(f"Error in skills semantic analysis: {str(e)}")
            return 0.0
    
    def extract_key_concepts(self, text):
        """Extract key concepts from text using BERT embeddings"""
        try:
            sentences = self._split_into_sentences(text)
            if not sentences:
                return []
            
            # Get embeddings for sentences
            embeddings = self.get_embeddings(sentences)
            
            # Simple concept extraction based on sentence importance
            doc_embedding = np.mean(embeddings, axis=0)
            sentence_scores = cosine_similarity(embeddings, doc_embedding.reshape(1, -1)).flatten()
            top_indices = np.argsort(sentence_scores)[-5:]  # Top 5 sentences
            
            key_concepts = [sentences[i] for i in top_indices]
            return key_concepts
            
        except Exception as e:
            st.error(f"Error in concept extraction: {str(e)}")
            return []
    
    def _chunk_text(self, text, max_length=500):
        """Split text into chunks for processing"""
        words = text.split()
        chunks = []
        current_chunk = []
        current_length = 0
        
        for word in words:
            if current_length + len(word) > max_length and current_chunk:
                chunks.append(' '.join(current_chunk))
                current_chunk = [word]
                current_length = len(word)
            else:
                current_chunk.append(word)
                current_length += len(word) + 1  # +1 for space
        
        if current_chunk:
            chunks.append(' '.join(current_chunk))
        
        return chunks if chunks else [text]
    
    def _split_into_sentences(self, text):
        """Split text into sentences"""
        import re
        sentences = re.split(r'[.!?]+', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def analyze_context_relevance(self, resume_text, job_description):
        """Analyze how well the resume context matches job requirements"""
        try:
            # Extract key sections from resume
            resume_sections = self._extract_resume_sections(resume_text)
            job_sections = self._extract_job_sections(job_description)
            
            relevance_scores = {}
            
            for job_section, job_content in job_sections.items():
                if job_section in resume_sections:
                    similarity = self.calculate_semantic_similarity(
                        resume_sections[job_section], job_content
                    )
                    relevance_scores[job_section] = similarity
                else:
                    relevance_scores[job_section] = 0.0
            
            return relevance_scores
            
        except Exception as e:
            st.error(f"Error in context relevance analysis: {str(e)}")
            return {}
    
    def _extract_resume_sections(self, text):
        """Extract different sections from resume text"""
        sections = {}
        
        # Simple section extraction based on common headers
        section_patterns = {
            'experience': r'(experience|work history|employment|professional experience)',
            'skills': r'(skills|technical skills|competencies|expertise)',
            'education': r'(education|academic|qualifications|degrees)',
            'projects': r'(projects|portfolio|achievements)'
        }
        
        text_lower = text.lower()
        
        for section, pattern in section_patterns.items():
            import re
            matches = list(re.finditer(pattern, text_lower))
            if matches:
                start = matches[0].start()
                # Find next section or end of text
                next_starts = [m.start() for s, p in section_patterns.items() 
                              for m in re.finditer(p, text_lower) 
                              if m.start() > start and s != section]
                end = min(next_starts) if next_starts else len(text)
                sections[section] = text[start:end]
        
        return sections
    
    def _extract_job_sections(self, text):
        """Extract different sections from job description"""
        sections = {}
        
        # Simple section extraction for job descriptions
        section_patterns = {
            'requirements': r'(requirements|qualifications|must have|required)',
            'responsibilities': r'(responsibilities|duties|role|job description)',
            'skills': r'(skills|technical|competencies|expertise)',
            'experience': r'(experience|background|years of experience)'
        }
        
        text_lower = text.lower()
        
        for section, pattern in section_patterns.items():
            import re
            matches = list(re.finditer(pattern, text_lower))
            if matches:
                start = matches[0].start()
                # Find next section or end of text
                next_starts = [m.start() for s, p in section_patterns.items() 
                              for m in re.finditer(p, text_lower) 
                              if m.start() > start and s != section]
                end = min(next_starts) if next_starts else len(text)
                sections[section] = text[start:end]
        
        return sections
if __name__ == "__main__":

    resume_text = """
    Experienced Data Scientist with a strong background in NLP, deep learning, and PyTorch.
    Hands-on with transformers, BERT, and cloud platforms like Azure and AWS.
    """

    job_description = """
    We are looking for an NLP engineer skilled in BERT, deep learning, PyTorch, and experience
    working with cloud infrastructure such as AWS or Azure. Understanding of Transformers is required.
    """

    analyzer = BERTAnalyzer()
    similarity_score = analyzer.calculate_semantic_similarity(resume_text, job_description)
    print(f"Semantic Similarity Score: {similarity_score} %")

    semantic_match=analyzer.analyze_skills_semantic_match(resume_text, job_description)
    print(f"Semantic Match Score: {semantic_match} %")
