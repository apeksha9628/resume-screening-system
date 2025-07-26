# PyCharm Setup Guide for Resume Screening System

## Step-by-Step Installation for PyCharm

### 1. Download Project Files

**From Replit:**
1. Click the **three dots (⋯)** menu in Replit
2. Select **Download as ZIP**
3. Extract the ZIP file to your desired location
4. Rename the folder to `resume-screening-system`

**Manual Download (if needed):**
- Download each file individually and recreate the folder structure

### 2. Open Project in PyCharm

1. **Launch PyCharm IDE**
2. **File → Open**
3. **Select your project folder** (`resume-screening-system`)
4. **Click OK**

### 3. Create Virtual Environment

1. **File → Settings** (or PyCharm → Preferences on Mac)
2. **Project → Python Interpreter**
3. **Click the gear icon ⚙️ → Add**
4. **Select "Virtualenv Environment"**
5. **Choose "New environment"**
6. **Base interpreter**: Select your Python 3.8+ installation
7. **Location**: Keep default or choose custom location
8. **Click OK**

### 4. Install Dependencies

**Option A: Using PyCharm Terminal**
1. **View → Tool Windows → Terminal**
2. Copy and paste each command:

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

**Option B: Using setup_requirements.txt**
```bash
pip install -r setup_requirements.txt
```

### 5. Download NLP Models

In PyCharm Terminal, run:
```bash
python -m spacy download en_core_web_sm
```

### 6. Run the Application

**Method 1: Terminal Command**
```bash
streamlit run app.py
```

**Method 2: Create Run Configuration**
1. **Run → Edit Configurations**
2. **Click + → Python**
3. **Name**: Resume Screening App
4. **Script path**: Select `app.py`
5. **Parameters**: Add these parameters in separate lines:
   ```
   -m
   streamlit
   run
   app.py
   ```
6. **Click OK**
7. **Run → Run 'Resume Screening App'**

### 7. Access the Application

- **Open browser** and go to: `http://localhost:8501`
- The application will automatically open in your default browser

## Project Structure in PyCharm

```
resume-screening-system/
├── app.py                           # Main application file
├── README.md                        # Project documentation
├── setup_requirements.txt           # Dependencies list
├── SETUP_GUIDE.md                  # This guide
├── .streamlit/
│   └── config.toml                 # Streamlit settings
├── models/                         # AI/ML models
│   ├── bert_analyzer.py
│   └── tfidf_matcher.py
├── processors/                     # Text processing
│   ├── resume_parser.py
│   └── text_processor.py
├── scoring/                        # Scoring algorithms
│   ├── ats_scorer.py
│   └── improvement_generator.py
├── utils/                          # Utility functions
│   └── file_handlers.py
└── data/                           # Data and templates
    ├── skills_taxonomy.py
    └── sample_job_descriptions.py
```

## Troubleshooting Common Issues

### Issue 1: Import Errors
**Problem**: `ModuleNotFoundError` when running
**Solution**: 
- Check virtual environment is activated
- Reinstall missing packages: `pip install [package-name]`

### Issue 2: spaCy Model Not Found
**Problem**: `OSError: [E050] Can't find model 'en_core_web_sm'`
**Solution**: 
```bash
python -m spacy download en_core_web_sm
```

### Issue 3: Port Already in Use
**Problem**: `Port 8501 is already in use`
**Solution**: 
```bash
streamlit run app.py --server.port 8502
```

### Issue 4: File Upload Not Working
**Problem**: Cannot upload PDF/DOCX files
**Solution**: 
- Check file permissions
- Ensure file size is under 200MB
- Try with different file formats

### Issue 5: Virtual Environment Issues
**Problem**: Packages not found after installation
**Solution**: 
1. **File → Settings → Project → Python Interpreter**
2. **Verify correct interpreter is selected**
3. **Reinstall packages if needed**

## Testing the Application

### Quick Test Checklist:
1. ✅ **Application starts** without errors
2. ✅ **Job Setup page** loads with sample descriptions
3. ✅ **Resume Analysis page** accepts file uploads
4. ✅ **Dashboard** shows analytics interface
5. ✅ **Bulk Processing** page is accessible

### Sample Test Files:
Create simple test files to verify functionality:

**test_resume.txt**:
```
John Doe
Software Engineer
Email: john@email.com
Phone: (555) 123-4567

Skills: Python, Machine Learning, Data Analysis
Experience: 3 years in software development
Education: Bachelor's in Computer Science
```

## Development Tips for PyCharm

### Useful PyCharm Features:
1. **Code completion** for Python functions
2. **Debugging** with breakpoints in your code
3. **Version control** integration (Git)
4. **Terminal** for running commands
5. **File tree** for easy navigation

### Recommended PyCharm Plugins:
- **Requirements** - for managing dependencies
- **Streamlit** - syntax highlighting for Streamlit apps

### Keyboard Shortcuts:
- **Ctrl+Shift+F10** (Win/Linux) or **Cmd+Shift+R** (Mac): Run current file
- **Ctrl+/** (Win/Linux) or **Cmd+/** (Mac): Comment/uncomment
- **Ctrl+D** (Win/Linux) or **Cmd+D** (Mac): Duplicate line

---

**You're now ready to develop and run the Resume Screening System in PyCharm!** 

The application provides a complete AI-powered solution for automated resume screening with professional-grade features.