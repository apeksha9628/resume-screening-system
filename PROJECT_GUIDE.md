# AI-Powered Resume Screening System

## Overview

This is a complete Streamlit-based AI-powered resume screening system that provides automated ATS (Applicant Tracking System) scoring with improvement suggestions. The application uses TF-IDF analysis and advanced NLP processing to evaluate resume-job description matches and provide actionable feedback to users. The system is fully functional and ready for production use.

## Project Status: COMPLETED ✓

The system has been successfully built and deployed with all core features operational:
- Multi-page web application with professional UI
- Resume analysis using TF-IDF and NLP processing
- Comprehensive ATS scoring with 6 weighted factors
- Detailed improvement suggestions for resume optimization
- Analytics dashboard with visualizations
- Bulk processing capabilities
- Support for PDF, DOCX, and TXT file uploads

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

The application follows a modular architecture with clear separation of concerns:

- **Frontend**: Streamlit web interface for user interaction
- **ML Models**: BERT analyzer for semantic similarity and TF-IDF matcher for keyword analysis
- **Text Processing**: Advanced NLP processing using spaCy and NLTK
- **Scoring System**: Multi-factor ATS scoring algorithm
- **File Handling**: Support for PDF, DOCX, and TXT file formats

The system is designed as a monolithic application with component-based organization, making it suitable for single-user deployment while maintaining code modularity.

## Key Components

### Models (`models/`)
- **BERTAnalyzer**: Uses sentence transformers for semantic similarity analysis between resumes and job descriptions
- **TFIDFMatcher**: Implements keyword matching using TF-IDF vectorization with n-gram support

### Processors (`processors/`)
- **ResumeParser**: Extracts structured information from resumes (contact info, skills, experience, education)
- **TextProcessor**: Handles advanced text processing using NLP libraries

### Scoring (`scoring/`)
- **ATSScorer**: Comprehensive scoring system with weighted factors (skills, experience, education, keywords, semantics, format)
- **ImprovementGenerator**: Generates personalized suggestions for resume improvement

### Utilities (`utils/`)
- **FileHandler**: Manages file upload and text extraction from multiple formats

### Data (`data/`)
- **Sample Job Descriptions**: Predefined job descriptions for testing
- **Skills Taxonomy**: Comprehensive categorization of technical and soft skills

## Data Flow

1. **File Upload**: Users upload resume files (PDF/DOCX/TXT) through Streamlit interface
2. **Text Extraction**: FileHandler extracts raw text from uploaded files
3. **Text Processing**: ResumeParser and TextProcessor clean and structure the text
4. **Analysis**: BERT and TF-IDF models analyze similarity with job descriptions
5. **Scoring**: ATSScorer calculates weighted scores across multiple dimensions
6. **Recommendations**: ImprovementGenerator provides actionable suggestions
7. **Visualization**: Results displayed through Streamlit with Plotly charts

## External Dependencies

### Core ML/NLP Libraries
- **transformers**: BERT model loading and inference
- **sentence-transformers**: Optimized sentence embeddings
- **scikit-learn**: TF-IDF vectorization and cosine similarity
- **spacy**: Advanced NLP processing
- **nltk**: Text processing utilities

### File Processing
- **PyPDF2**: PDF text extraction
- **python-docx**: DOCX file processing

### Web Interface
- **streamlit**: Web application framework
- **plotly**: Interactive data visualization
- **pandas**: Data manipulation

### Additional Dependencies
- **numpy**: Numerical computations
- **torch**: PyTorch for deep learning models

## Deployment Strategy

The application is designed for single-instance deployment using Streamlit's built-in server. Key deployment considerations:

### Resource Management
- Models are cached using Streamlit's `@st.cache_resource` decorator to prevent reloading
- Session state management for maintaining user data across interactions
- Lightweight model selection (MiniLM) for efficient resource usage

### Scalability Considerations
- Stateless design allows for easy horizontal scaling if needed
- File processing is handled in-memory to avoid disk I/O bottlenecks
- Modular architecture supports easy component replacement or optimization

### Error Handling
- Graceful fallbacks for missing NLP models
- Comprehensive exception handling with user-friendly error messages
- Optional dependency loading with fallback mechanisms

The system prioritizes ease of deployment and user experience while maintaining analytical accuracy through multi-model approaches and comprehensive scoring algorithms.