import streamlit as st
import yaml
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import anthropic
from typing import Dict, List

# Page config
st.set_page_config(
    page_title="DevOps Career Dashboard",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar Navigation
st.sidebar.title("🚀 DevOps Dashboard")
page = st.sidebar.selectbox(
    "Navigate to:",
    ["🏠 Overview", "📊 Skills Matrix", "🎯 Job Matcher", "📜 Certifications", "📝 Reference Generator"]
)

# Load data function (mock structure)
@st.cache_data
def load_data():
    return {
        'projects': yaml.safe_load(open('projects.yaml', 'r')),
        'skills': yaml.safe_load(open('skills.yaml', 'r')),
        'certifications': yaml.safe_load(open('certifications.yaml', 'r'))
    }

# Skills radar chart
def create_skills_radar(skills_data):
    categories = list(skills_data.keys())
    values = [skills_data[cat]['level'] for cat in categories]
    
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=categories,
        fill='toself',
        name='Current Level',
        line_color='rgb(0, 123, 255)'
    ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10]
            )),
        showlegend=True,
        title="Skills Radar Chart",
        height=500
    )
    return fig

# Main App Logic
if page == "🏠 Overview":
    st.title("🚀 DevOps Career Dashboard")
    st.markdown("### Welcome to your Personal DevOps Assistant!")
    
    # Key Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="💼 Projects Completed",
            value="12",
            delta="3 this year"
        )
    
    with col2:
        st.metric(
            label="🛠️ Technologies Mastered",
            value="45+",
            delta="8 new this year"
        )
    
    with col3:
        st.metric(
            label="🏆 Certifications",
            value="7",
            delta="2 pending"
        )
    
    with col4:
        st.metric(
            label="📈 Market Relevance",
            value="92%",
            delta="↗️ Trending up"
        )
    
    # Recent Activity
    st.markdown("### 📅 Recent Activity")
    recent_activities = [
        {"date": "2024-09-15", "activity": "Applied to ArgoCD Multi-tenant Project", "status": "✅ Submitted"},
        {"date": "2024-09-10", "activity": "Completed Crossplane implementation", "status": "🚀 Deployed"},
        {"date": "2024-09-05", "activity": "Updated Kubernetes skills assessment", "status": "📊 Level 9/10"}
    ]
    
    for activity in recent_activities:
        with st.expander(f"{activity['date']} - {activity['activity']}"):
            st.write(f"**Status:** {activity['status']}")

elif page == "📊 Skills Matrix":
    st.title("📊 Skills Matrix & Analysis")
    
    # Skills categories tabs
    tab1, tab2, tab3, tab4 = st.tabs(["🎯 Overview", "☁️ Cloud Platforms", "🛠️ DevOps Tools", "💻 Programming"])
    
    with tab1:
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Mock skills data
            skills_data = {
                'Kubernetes': {'level': 9, 'experience_years': 3, 'trend': 'hot'},
                'Terraform': {'level': 8, 'experience_years': 4, 'trend': 'stable'},
                'Python': {'level': 8, 'experience_years': 5, 'trend': 'hot'},
                'ArgoCD': {'level': 7, 'experience_years': 2, 'trend': 'rising'},
                'Docker': {'level': 9, 'experience_years': 4, 'trend': 'stable'},
                'GitLab CI/CD': {'level': 8, 'experience_years': 3, 'trend': 'stable'},
                'Prometheus': {'level': 7, 'experience_years': 2, 'trend': 'hot'},
                'Crossplane': {'level': 8, 'experience_years': 1, 'trend': 'emerging'}
            }
            
            fig = create_skills_radar(skills_data)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("### 🔥 Hot Skills")
            for skill, data in skills_data.items():
                if data['trend'] == 'hot':
                    st.success(f"**{skill}** - Level {data['level']}/10")
                elif data['trend'] == 'emerging':
                    st.info(f"**{skill}** - Level {data['level']}/10")
            
            st.markdown("### 📈 Recommendations")
            st.warning("**OpenTofu** - High demand in Germany")
            st.info("**Istio** - Service Mesh trending")
            st.info("**Helm** - Increase to Level 9")
    
    with tab2:
        st.markdown("### ☁️ Cloud Platform Expertise")
        
        cloud_skills = pd.DataFrame({
            'Platform': ['Google Cloud', 'AWS', 'Azure', 'Multi-Cloud'],
            'Experience': [9, 7, 5, 8],
            'Certifications': [2, 1, 0, 0],
            'Market Demand (DE)': [85, 90, 80, 95]
        })
        
        fig = px.bar(cloud_skills, x='Platform', y=['Experience', 'Market Demand (DE)'], 
                     title="Cloud Platform Skills vs Market Demand", barmode='group')
        st.plotly_chart(fig, use_container_width=True)

elif page == "🎯 Job Matcher":
    st.title("🎯 Intelligent Job Matcher")
    
    # Job requirements input
    st.markdown("### 📋 Paste Job Requirements")
    job_requirements = st.text_area(
        "Paste the job description here:",
        height=200,
        placeholder="Paste job requirements in German or English..."
    )
    
    if st.button("🔍 Analyze Match", type="primary"):
        if job_requirements:
            # Mock analysis
            with st.spinner("Analyzing requirements and matching with your profile..."):
                import time
                time.sleep(2)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📊 Match Analysis")
                match_score = 87
                st.metric("Overall Match Score", f"{match_score}%", "↗️ Strong Match")
                
                # Progress bars for different categories
                categories = {
                    "Must-Have Skills": 95,
                    "Preferred Skills": 82,
                    "Experience Level": 90,
                    "Industry Knowledge": 75
                }
                
                for category, score in categories.items():
                    st.write(f"**{category}**")
                    st.progress(score/100)
                    st.write(f"{score}%")
            
            with col2:
                st.markdown("### ✅ Strengths")
                st.success("✅ Kubernetes expertise matches perfectly")
                st.success("✅ ArgoCD experience (must-have)")
                st.success("✅ GitLab CI/CD (preferred)")
                st.success("✅ Python/Shell scripting")
                
                st.markdown("### ⚠️ Areas to Highlight")
                st.warning("⚠️ Emphasize OIDC authentication experience")
                st.warning("⚠️ Mention OpenShift transferability")
                st.info("💡 Highlight Crossplane as differentiator")
            
            # Auto-generated reference preview
            st.markdown("### 📝 Generated Reference Preview")
            with st.expander("See generated reference (click to expand)"):
                st.markdown("""
                **Multi-Cloud Platform Expansion & Architecture Standardization**
                
                Designed reusable Terraform modules for standardized AWS/GCP deployments in complex enterprise insurance environment, implemented GitHub Actions CI/CD pipelines with artifact caching and policy enforcement, deployed HashiCorp Vault for secrets management with fine-grained access controls...
                
                *[Generated based on your projects and job requirements]*
                """)

elif page == "📜 Certifications":
    st.title("📜 Certification Roadmap")
    
    # Current certifications
    st.markdown("### 🏆 Current Certifications")
    
    current_certs = [
        {"name": "Google Cloud Professional Cloud Architect", "date": "2023-05-15", "status": "Valid"},
        {"name": "AWS Solutions Architect Associate", "date": "2022-08-20", "status": "Valid"},
        {"name": "Certified Kubernetes Administrator (CKA)", "date": "2023-01-10", "status": "Valid"},
        {"name": "HashiCorp Terraform Associate", "date": "2022-11-05", "status": "Valid"}
    ]
    
    cert_df = pd.DataFrame(current_certs)
    st.dataframe(cert_df, use_container_width=True)
    
    # Recommendations
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Recommended Next Steps")
        recommendations = [
            {"cert": "Certified Kubernetes Security Specialist (CKS)", "priority": "High", "market_value": "95%"},
            {"cert": "Google Cloud Professional DevOps Engineer", "priority": "High", "market_value": "88%"},
            {"cert": "GitLab Certified CI/CD Specialist", "priority": "Medium", "market_value": "75%"},
            {"cert": "Prometheus Certified Associate", "priority": "Medium", "market_value": "70%"}
        ]
        
        for rec in recommendations:
            priority_color = "🔴" if rec["priority"] == "High" else "🟡"
            st.write(f"{priority_color} **{rec['cert']}**")
            st.write(f"   Market Value: {rec['market_value']} | Priority: {rec['priority']}")
    
    with col2:
        st.markdown("### 📈 German Market Analysis")
        
        # Mock market data
        market_data = pd.DataFrame({
            'Certification': ['CKS', 'GCP DevOps', 'GitLab CI/CD', 'Prometheus'],
            'Demand Score': [95, 88, 75, 70],
            'Avg Salary Boost': [15, 12, 8, 6]
        })
        
        fig = px.scatter(market_data, x='Demand Score', y='Avg Salary Boost', 
                        text='Certification', size='Demand Score',
                        title="Certification ROI Analysis (Germany)")
        fig.update_traces(textposition="top center")
        st.plotly_chart(fig, use_container_width=True)

elif page == "📝 Reference Generator":
    st.title("📝 AI Reference Generator")
    
    # Project selection
    st.markdown("### 🎯 Select Projects for Reference")
    
    projects = [
        "Multi-Cloud Platform Expansion",
        "Energy Sector Kubernetes Platform",
        "ClickOps to IaC Transformation",
        "Cloud Cost Optimization"
    ]
    
    selected_projects = st.multiselect(
        "Choose relevant projects:",
        projects,
        default=projects[:2]
    )
    
    # Language and format
    col1, col2 = st.columns(2)
    with col1:
        language = st.selectbox("Output Language:", ["German", "English"])
    with col2:
        format_type = st.selectbox("Reference Format:", ["Formal", "Technical", "Brief"])
    
    # Requirements input
    must_have = st.text_area("Must-have requirements:", placeholder="Enter must-have skills...")
    preferred = st.text_area("Preferred requirements:", placeholder="Enter preferred skills...")
    
    if st.button("🤖 Generate References", type="primary"):
        with st.spinner("Generating tailored references..."):
            time.sleep(3)
        
        st.success("✅ References generated successfully!")
        
        # Mock generated output
        st.markdown("### 📄 Generated References")
        with st.expander("Reference 1 - Multi-Cloud Platform"):
            st.markdown("""
            **Multi-Cloud Platform Expansion & Architecture Standardization**
            
            Designed reusable Terraform modules for standardized AWS/GCP deployments in complex enterprise insurance environment, implemented GitHub Actions CI/CD pipelines with artifact caching and policy enforcement...
            
            *[Full generated reference would appear here]*
            """)
        
        # Download button
        st.download_button(
            label="📥 Download References (DOCX)",
            data="mock_docx_content",
            file_name=f"references_{datetime.now().strftime('%Y%m%d')}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("### 🔧 Settings")
if st.sidebar.button("🔄 Refresh Data"):
    st.cache_data.clear()
    st.rerun()

st.sidebar.markdown("### 📊 Stats")
st.sidebar.metric("Profile Views", "142", "+12")
st.sidebar.metric("Application Success Rate", "73%", "+5%")
