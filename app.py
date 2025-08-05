import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

from models.bert_analyzer import BERTAnalyzer
from models.tfidf_matcher import TFIDFMatcher
from processors.resume_parser import ResumeParser
from processors.text_processor import TextProcessor
from scoring.ats_scorer import ATSScorer
from scoring.improvement_generator import ImprovementGenerator
from utils.file_handlers import FileHandler
from data.sample_job_descriptions import SAMPLE_JOB_DESCRIPTIONS
import spacy

try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    from spacy.cli import download
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

# Page configuration
st.set_page_config(
    page_title="AI-Powered Resume Screening System",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'processed_resumes' not in st.session_state:
    st.session_state.processed_resumes = []
if 'current_job_description' not in st.session_state:
    st.session_state.current_job_description = ""

# Initialize components
@st.cache_resource
def load_models():
    """Load and cache ML models"""
    bert_analyzer = BERTAnalyzer()
    tfidf_matcher = TFIDFMatcher()
    text_processor = TextProcessor()
    ats_scorer = ATSScorer()
    improvement_generator = ImprovementGenerator()
    return bert_analyzer, tfidf_matcher, text_processor, ats_scorer, improvement_generator

def main():
    st.title("🤖 AI-Powered Resume Screening System")
    st.markdown("### Automated ATS Score Calculation with Improvement Suggestions")
    
    # Load models
    bert_analyzer, tfidf_matcher, text_processor, ats_scorer, improvement_generator = load_models()
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a page", [
        "📋 Job Description Setup", 
        "📄 Resume Upload & Analysis", 
        "📊 Dashboard & Analytics",
        "📈 Bulk Processing"
    ])
    
    if page == "📋 Job Description Setup":
        job_description_page()
    elif page == "📄 Resume Upload & Analysis":
        resume_analysis_page(bert_analyzer, tfidf_matcher, text_processor, ats_scorer, improvement_generator)
    elif page == "📊 Dashboard & Analytics":
        dashboard_page()
    elif page == "📈 Bulk Processing":
        bulk_processing_page(bert_analyzer, tfidf_matcher, text_processor, ats_scorer, improvement_generator)

def job_description_page():
    """Job Description Setup Page"""
    st.header("📋 Job Description Setup")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Enter Job Description")

        # 🔧 Fix: Initialize sample_jd_selector if missing
        if 'sample_jd_selector' not in st.session_state:
            st.session_state.sample_jd_selector = "Custom"


        # Sample job descriptions
        st.selectbox(
            "Choose a sample job description (optional)",
            ["Custom"] + list(SAMPLE_JOB_DESCRIPTIONS.keys()),
            key="sample_jd_selector"
        )
        
        if st.session_state.sample_jd_selector != "Custom":
            st.session_state.current_job_description = SAMPLE_JOB_DESCRIPTIONS[st.session_state.sample_jd_selector]
        
        job_description = st.text_area(
            "Job Description",
            value=st.session_state.current_job_description,
            height=400,
            help="Enter the complete job description including requirements, qualifications, and responsibilities"
        )
        
        if st.button("💾 Save Job Description", type="primary"):
            if job_description.strip():
                st.session_state.current_job_description = job_description
                st.success("✅ Job description saved successfully!")
            else:
                st.error("❌ Please enter a job description")
    
    with col2:
        st.subheader("Job Analysis Preview")
        if job_description:
            text_processor = TextProcessor()
            analysis = text_processor.analyze_job_description(job_description)
            
            st.metric("Required Skills", len(analysis['skills']))
            st.metric("Experience Level", analysis['experience_level'])
            st.metric("Education Requirements", len(analysis['education_requirements']))
            
            with st.expander("📝 Extracted Skills"):
                for skill in analysis['skills'][:10]:  # Show top 10
                    st.write(f"• {skill}")
            
            with st.expander("🎓 Education Requirements"):
                for edu in analysis['education_requirements']:
                    st.write(f"• {edu}")

def resume_analysis_page(bert_analyzer, tfidf_matcher, text_processor, ats_scorer, improvement_generator):
    """Resume Upload and Analysis Page"""
    st.header("📄 Resume Upload & Analysis")
    
    if not st.session_state.current_job_description:
        st.warning("⚠️ Please set up a job description first!")
        return
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Upload Resume")
        uploaded_file = st.file_uploader(
            "Choose a resume file",
            type=['pdf', 'docx', 'txt'],
            help="Supported formats: PDF, DOCX, TXT"
        )
        
        if uploaded_file is not None:
            with st.spinner("🔄 Processing resume..."):
                # Parse resume
                file_handler = FileHandler()
                resume_text = file_handler.extract_text(uploaded_file)
                
                if resume_text:
                    # Process resume
                    resume_data = text_processor.process_resume(resume_text)
                    
                    # Calculate scores
                    scores = ats_scorer.calculate_comprehensive_score(
                        resume_text, 
                        st.session_state.current_job_description,
                        bert_analyzer,
                        tfidf_matcher
                    )
                    
                    # Generate improvements
                    improvements = improvement_generator.generate_suggestions(
                        resume_text,
                        st.session_state.current_job_description,
                        scores
                    )
                    
                    # Store results
                    result = {
                        'filename': uploaded_file.name,
                        'timestamp': datetime.now(),
                        'resume_text': resume_text,
                        'resume_data': resume_data,
                        'scores': scores,
                        'improvements': improvements,
                        'decision': 'Selected' if scores['overall_score'] >= 70 else 'Rejected'
                    }
                    
                    # Add to session state
                    st.session_state.processed_resumes.append(result)
                    
                    st.success("✅ Resume processed successfully!")
                else:
                    st.error("❌ Failed to extract text from the resume")
    
    with col2:
        if st.session_state.processed_resumes:
            latest_result = st.session_state.processed_resumes[-1]
            display_resume_analysis(latest_result)

def display_resume_analysis(result):
    """Display detailed resume analysis"""
    st.subheader("📊 Analysis Results")
    
    # Overall decision
    decision_color = "green" if result['decision'] == 'Selected' else "red"
    st.markdown(f"### Decision: <span style='color: {decision_color}'>{result['decision']}</span>", 
                unsafe_allow_html=True)
    
    # Score breakdown
    scores = result['scores']
    
    # Create gauge chart for overall score
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = scores['overall_score'],
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "ATS Score"},
        delta = {'reference': 70},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 50], 'color': "lightgray"},
                {'range': [50, 70], 'color': "yellow"},
                {'range': [70, 100], 'color': "green"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 70
            }
        }
    ))
    fig.update_layout(height=300)
    st.plotly_chart(fig, use_container_width=True)
    
    # Detailed scores
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Skills Match", f"{scores['skills_score']:.1f}%")
        st.metric("Experience Match", f"{scores['experience_score']:.1f}%")
    with col2:
        st.metric("Education Match", f"{scores['education_score']:.1f}%")
        st.metric("Keywords Match", f"{scores['keyword_score']:.1f}%")
    with col3:
        st.metric("Semantic Similarity", f"{scores['semantic_score']:.1f}%")
        st.metric("Format Quality", f"{scores['format_score']:.1f}%")
    
    # Improvements section
    st.subheader("💡 Improvement Suggestions")
    improvements = result['improvements']
    
    for category, suggestions in improvements.items():
        if suggestions:
            with st.expander(f"📈 {category.replace('_', ' ').title()}"):
                for suggestion in suggestions:
                    st.write(f"• {suggestion}")

def dashboard_page():
    """Dashboard and Analytics Page"""
    st.header("📊 Dashboard & Analytics")
    
    if not st.session_state.processed_resumes:
        st.info("📭 No resumes processed yet. Upload some resumes to see analytics.")
        return
    
    # Create dataframe from processed resumes
    df_data = []
    for result in st.session_state.processed_resumes:
        row = {
            'Filename': result['filename'],
            'Timestamp': result['timestamp'],
            'Overall Score': result['scores']['overall_score'],
            'Decision': result['decision'],
            'Skills Score': result['scores']['skills_score'],
            'Experience Score': result['scores']['experience_score'],
            'Education Score': result['scores']['education_score'],
            'Keywords Score': result['scores']['keyword_score'],
            'Semantic Score': result['scores']['semantic_score'],
            'Format Score': result['scores']['format_score']
        }
        df_data.append(row)
    
    df = pd.DataFrame(df_data)
    
    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Resumes", len(df))
    with col2:
        selected_count = len(df[df['Decision'] == 'Selected'])
        st.metric("Selected", selected_count)
    with col3:
        rejected_count = len(df[df['Decision'] == 'Rejected'])
        st.metric("Rejected", rejected_count)
    with col4:
        avg_score = df['Overall Score'].mean()
        st.metric("Average Score", f"{avg_score:.1f}%")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Score distribution
        fig = px.histogram(df, x='Overall Score', nbins=20, title="Score Distribution")
        st.plotly_chart(fig, use_container_width=True)
        
        # Decision pie chart
        decision_counts = df['Decision'].value_counts()
        fig = px.pie(values=decision_counts.values, names=decision_counts.index, 
                     title="Selection Results")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Score categories comparison
        score_categories = ['Skills Score', 'Experience Score', 'Education Score', 
                          'Keywords Score', 'Semantic Score', 'Format Score']
        avg_scores = df[score_categories].mean()
        
        fig = px.bar(x=score_categories, y=avg_scores, title="Average Scores by Category")
        fig.update_layout(xaxis_tickangle=45)
        st.plotly_chart(fig, use_container_width=True)
        
        # Timeline of submissions
        df['Date'] = df['Timestamp'].dt.date
        daily_counts = df.groupby('Date').size().reset_index(name='Count')
        fig = px.line(daily_counts, x='Date', y='Count', title="Daily Resume Submissions")
        st.plotly_chart(fig, use_container_width=True)
    
    # Detailed table
    st.subheader("📋 Detailed Results")
    st.dataframe(df.drop('Timestamp', axis=1), use_container_width=True)

def bulk_processing_page(bert_analyzer, tfidf_matcher, text_processor, ats_scorer, improvement_generator):
    """Bulk Processing Page"""
    st.header("📈 Bulk Resume Processing")
    
    if not st.session_state.current_job_description:
        st.warning("⚠️ Please set up a job description first!")
        return
    
    st.subheader("Upload Multiple Resumes")
    uploaded_files = st.file_uploader(
        "Choose resume files",
        type=['pdf', 'docx', 'txt'],
        accept_multiple_files=True,
        help="Upload multiple resume files for batch processing"
    )
    
    if uploaded_files:
        if st.button("🚀 Process All Resumes", type="primary"):
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            file_handler = FileHandler()
            
            for i, uploaded_file in enumerate(uploaded_files):
                status_text.text(f"Processing {uploaded_file.name}...")
                
                try:
                    # Extract text
                    resume_text = file_handler.extract_text(uploaded_file)
                    
                    if resume_text:
                        # Process resume
                        resume_data = text_processor.process_resume(resume_text)
                        
                        # Calculate scores
                        scores = ats_scorer.calculate_comprehensive_score(
                            resume_text, 
                            st.session_state.current_job_description,
                            bert_analyzer,
                            tfidf_matcher
                        )
                        
                        # Generate improvements
                        improvements = improvement_generator.generate_suggestions(
                            resume_text,
                            st.session_state.current_job_description,
                            scores
                        )
                        
                        # Store results
                        result = {
                            'filename': uploaded_file.name,
                            'timestamp': datetime.now(),
                            'resume_text': resume_text,
                            'resume_data': resume_data,
                            'scores': scores,
                            'improvements': improvements,
                            'decision': 'Selected' if scores['overall_score'] >= 70 else 'Rejected'
                        }
                        
                        st.session_state.processed_resumes.append(result)
                    
                except Exception as e:
                    st.error(f"Error processing {uploaded_file.name}: {str(e)}")
                
                # Update progress
                progress_bar.progress((i + 1) / len(uploaded_files))
            
            status_text.text("✅ All resumes processed!")
            st.success(f"Successfully processed {len(uploaded_files)} resumes!")
            
            # Show summary
            if st.session_state.processed_resumes:
                recent_results = st.session_state.processed_resumes[-len(uploaded_files):]
                selected_count = sum(1 for r in recent_results if r['decision'] == 'Selected')
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Processed", len(uploaded_files))
                with col2:
                    st.metric("Selected", selected_count)
                with col3:
                    st.metric("Rejected", len(uploaded_files) - selected_count)

if __name__ == "__main__":
    main()
