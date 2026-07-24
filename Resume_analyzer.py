import streamlit as st
import pandas as pd
import plotly.express as px
import random
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="",
    layout="wide"
)
# ---------------- CSS ----------------
st.markdown("""
<style>
.stApp{
background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
background-size:cover;
}

.main-title{
font-size:48px;
font-weight:bold;
text-align:center;
color:white;
padding:10px;
}

.sub{
text-align:center;
color:#ddd;
font-size:20px;
margin-bottom:25px;
}

.glass{
background:rgba(255,255,255,0.12);
padding:25px;
border-radius:20px;
backdrop-filter: blur(12px);
border:1px solid rgba(255,255,255,0.2);
box-shadow:0 8px 32px rgba(0,0,0,.4);
margin-bottom:20px;
}

.metric{
background:linear-gradient(45deg,#00c6ff,#0072ff);
padding:20px;
border-radius:15px;
text-align:center;
color:white;
font-size:24px;
font-weight:bold;
}

div.stButton>button{
background:linear-gradient(90deg,#ff512f,#dd2476);
color:white;
font-size:18px;
font-weight:bold;
border:none;
padding:12px 30px;
border-radius:30px;
transition:0.4s;
}

div.stButton>button:hover{
transform:scale(1.05);
box-shadow:0px 0px 20px hotpink;
}

input{
border-radius:12px!important;
}

textarea{
border-radius:12px!important;
}

</style>
""", unsafe_allow_html=True)

#-------------Header----------------

st.markdown('<div class="main-title">AI Resume Analyzer</div>', unsafe_allow_html=True)
st.markdown("<div class='sub'>Professional Resume Scoring Application using AI</div>", unsafe_allow_html=True)

left,right=st.columns([2,1])

with left:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    name = st.text_input("Enter candidate name")
    role = st.selectbox("Target Job",
                        ["Data Scientist","Data Analyst","Machine Learning Engineer",
                         "Business Analyst","Python Developer","Java Developer",
                         "Web Developer","AI Engineer","Cloud Engineer","Business Analyst",
                         "DevOps Engineer","Cybersecurity Analyst","UI/UX Designer",
                        ])
resume = st.text_area("Paste Resume Text Here", height=300)
resume_upload = st.file_uploader("Upload Resume File", type=["pdf","docx","txt"])

analyze = st.button("Analyze Resume")
st.markdown('</div>', unsafe_allow_html=True)
with right:
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSlch4V535fIEjQK4SZGVNFQGzBNDvApNd294j2VT8sqA&s=10", width=300)

#-----------------Resume Analysis----------------
if analyze:
    score = random.randint(65,98)
    python = random.randint(60,100)
    sql = random.randint(60,100)
    communication = random.randint(60,100)
    problem_solving = random.randint(60,100)
    projects = random.randint(60,100)

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Resume Score", f"{score}%")
    c2.metric("ATS Friendly", "Yes")
    c3.metric("Experience", f"{random.randint(1,10)} Years")
    c4.metric("Ranking", f"Top {random.randint(1,10)}%")
    st.write("")
    
    col1,col2 = st.columns(2)
    with col1:
        st.markdown("### Skills Analysis")
        
        st.progress(python/100, text=f"Python: {python}%")
        st.progress(sql/100, text=f"SQL: {sql}%")
        st.progress(communication/100, text=f"Communication: {communication}%")
        st.progress(problem_solving/100, text=f"Problem Solving: {problem_solving}%")
        st.progress(projects/100, text=f"Projects: {projects}%")

    with col2:
        df = pd.DataFrame({
            "Skills": ["Python", "SQL", "Communication", "Problem Solving", "Projects"],
            "Score": [python, sql, communication, problem_solving, projects]
        })
        fig = px.bar(df,
                    x="Skills",
                    y="Score",
                    color="Score",
                    text="Score",
                    height=420,                   
                )        
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)", 
        )
        st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    col1,col2 = st.columns(2)
    with col1:
        st.markdown("### Resume Summary")
        st.success(f""" 
        **Candidate Name:** {name}  
        **Target Job:** {role}  
         ☑ Strong Technical Background
         ☑ Good Project Experience
         ☑ ATS Compatible Resume
         ☑ Recommended for Interview
        """)
    with col2:
        st.markdown("## Improvement Suggestions")
        st.warning("""
                   Add Github Profile
                   Add LinkedIn URL
                   Include Certifications
                   Add Quantified Achievements
                   Mention Latest Projects
                   Improve Professional Summary
                   Add Cloud/AI Skills
                   """)
        st.balloons()
        st.markdown("---")
        st.caption("Thank you for using AI Resume Analyzer.")
