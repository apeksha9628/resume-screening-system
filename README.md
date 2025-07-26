# AI-Powered Resume Screening System

A complete Streamlit-based AI-powered resume screening system that provides automated ATS (Applicant Tracking System) scoring with improvement suggestions.

## Features

- **Multi-page web application** with professional UI
- **Resume analysis** using TF-IDF and advanced NLP processing
- **Comprehensive ATS scoring** with 6 weighted factors
- **Detailed improvement suggestions** for resume optimization
- **Analytics dashboard** with visualizations
- **Bulk processing** capabilities
- **File upload support** for PDF, DOCX, and TXT formats

## Project Structure

```
resume-screening-system/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── .streamlit/
│   └── config.toml            # Streamlit configuration
├── models/
│   ├── bert_analyzer.py       # BERT analysis (optional)
│   └── tfidf_matcher.py       # TF-IDF keyword matching
├── processors/
│   ├── resume_parser.py       # Resume text extraction
│   └── text_processor.py      # NLP text processing
├── scoring/
│   ├── ats_scorer.py          # ATS scoring algorithm
│   └── improvement_generator.py # Suggestion generation
├── utils/
│   └── file_handlers.py       # File upload handling
└── data/
    ├── skills_taxonomy.py     # Skills database
    └── sample_job_descriptions.py # Sample job templates
```

## Installation and Setup

### Prerequisites

- Python 3.8 or higher
- PyCharm IDE (Community or Professional)

### Step 1: Download Project Files

1. **Download all project files** from Replit to your local machine
2. **Create a new folder** on your computer (e.g., `resume-screening-system`)
3. **Copy all files** maintaining the folder structure shown above

### Step 2: Setup in PyCharm

1. **Open PyCharm**
2. **File → Open** and select your project folder
3. **Create a virtual environment**:
   - Go to **File → Settings → Project → Python Interpreter**
   - Click the gear icon → **Add**
   - Select **Virtualenv Environment → New Environment**
   - Click **OK**

### Step 3: Install Dependencies

1. **Open Terminal** in PyCharm (View → Tool Windows → Terminal)
2. **Install required packages**:
```bash
pip install streamlit
pip install pandas
pip install numpy
pip install scikit-learn
pip install nltk
pip install spacy
pip install plotly
pip install pypdf2
pip install python-docx
```

3. **Download spaCy English model**:
```bash
python -m spacy download en_core_web_sm
```

### Step 4: Run the Application

1. **In PyCharm Terminal**, navigate to your project folder
2. **Run the Streamlit app**:
```bash
streamlit run app.py
```

3. **Open your browser** and go to `http://localhost:8501`

## Usage Guide

### 1. Job Setup
- Select from sample job descriptions or create custom ones
- Define required skills, experience level, and education requirements

### 2. Resume Analysis
- Upload resume files (PDF, DOCX, or TXT)
- Get instant ATS scores with detailed breakdown
- View improvement suggestions categorized by area

### 3. Dashboard & Analytics
- Monitor processing statistics
- View score distributions and trends
- Analyze common skill gaps

### 4. Bulk Processing
- Upload multiple resumes at once
- Export results to CSV
- Compare candidates side by side

## Scoring System

The ATS scoring uses 6 weighted factors:

- **Skills Matching** (25%) - Relevance of candidate skills to job requirements
- **Experience Relevance** (20%) - Years and type of experience
- **Keyword Density** (20%) - Important keywords from job description
- **Semantic Similarity** (15%) - Overall content relevance
- **Education Matching** (15%) - Degree level and field alignment
- **Format Quality** (5%) - Resume structure and contact information

## Customization

### Adding New Job Templates
Edit `data/sample_job_descriptions.py` to add new job descriptions.

### Modifying Skills Database
Update `data/skills_taxonomy.py` to add industry-specific skills.

### Adjusting Scoring Weights
Modify the weights in `scoring/ats_scorer.py` to customize scoring priorities.

## Troubleshooting

### Common Issues

1. **Import errors**: Make sure all dependencies are installed in your virtual environment
2. **spaCy model not found**: Run `python -m spacy download en_core_web_sm`
3. **Port already in use**: Use `streamlit run app.py --server.port 8502` to change port
4. **File upload issues**: Check file permissions and supported formats (PDF, DOCX, TXT)

### Getting Help

- Check the console output for error messages
- Ensure all required files are in the correct folder structure
- Verify Python version compatibility (3.8+)

## Technical Architecture

- **Frontend**: Streamlit web framework
- **ML Models**: TF-IDF vectorization with scikit-learn
- **NLP Processing**: spaCy for text analysis and entity recognition
- **File Processing**: PyPDF2 for PDFs, python-docx for Word documents
- **Visualization**: Plotly for interactive charts

## License

This project is built for educational and professional use. Modify and extend as needed for your specific requirements.

---

**Ready to start screening resumes with AI!** 🚀