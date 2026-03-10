# Streamlit interactive resume for Cathy Yu
# Single-file runnable Streamlit app
# Comments explain sections and interactions

import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(page_title="Cathy Yu — Resume", layout="wide", initial_sidebar_state="expanded")

# -------------------------
# Sidebar controls (widgets)
# -------------------------
st.sidebar.title("Resume Controls")

# Section selector (interactive widget #1)
section = st.sidebar.selectbox("Jump to section", ("About", "Education", "Experience", "Skills", "Languages"))

# Minimum skill proficiency slider (interactive widget #2)
min_proficiency = st.sidebar.slider("Minimum skill proficiency", 0, 100, 40)

# Experience roles multiselect (interactive widget #3)
experience_options = [
    "Investment Analyst",
    "Finance Associate",
    "Financial Analyst Intern",
    "Teaching Assistant",
    "AI Practitioner",
    "Volunteer Coordinator",
    "Volunteer",
    "Server",
]
# Default select all available roles
selected_experiences = st.sidebar.multiselect("Show experience roles", experience_options, default=experience_options)

# Chart type radio (interactive widget #4)
chart_type = st.sidebar.radio("Skill chart type", ("Bar (vertical)", "Bar (horizontal)"))

# Toggle contact details
show_contact = st.sidebar.checkbox("Show contact details", value=True)

# -------------------------
# Resume data (pandas tables)
# -------------------------
# Skills table with proficiency percentage (used for the table and the chart)
skills_data = [
    ("Excel", 95),
    ("VBA", 80),
    ("Pivot Tables", 92),
    ("SQL", 85),
    ("Figma", 60),
    ("Python", 88),
    ("PowerPoint", 90),
    ("Word", 90),
    ("SharePoint", 70),
    ("Teams", 80),
    ("Data Analysis", 89),
    ("Report Generation", 86),
    ("Research", 82),
    ("Event Planning", 75),
]

skills_df = pd.DataFrame(skills_data, columns=["Skill", "Proficiency"]) 

# Languages table
languages_df = pd.DataFrame({
    "Language": ["English", "Mandarin"],
    "Proficiency": ["Fluent", "Native"]
})

# Education info
education = {
    "University": "University of Toronto Rotman",
    "Degree": "Master of Management Analytics",
    "Program": "Management Analytics, Finance Specialist & Economics Major",
    "CGPA": "3.62 / 4.00"
}

# About / profile summary (personalized)
profile_summary = (
    "Cathy Yu is a Master student at University of Toronto Rotman pursuing a Master of Management Analytics "
    "with a Finance specialization and Economics major. Aspiring risk manager with strong quantitative "
    "and analytical skills, experienced in investment analysis, finance operations, volunteer coordination, "
    "and client-facing service roles. Cathy is responsible, organized, and team-oriented with strong "
    "time management and multitasking abilities."
)

# Experience details
experience_details = {
    "Investment Analyst": {
        "Organization": "Equity Research Group",
        "Dates": "2024 - Present",
        "Description": "Performed investment analysis, built financial models, and prepared research reports supporting portfolio decisions."
    },
    "Financial Analyst Intern": {
        "Organization": "Capital Markets Intern",
        "Dates": "May 2023 - July 2023",
        "Description": "Supported financial analysis, prepared valuation support materials, and assisted in data collection for quarterly reports."
    },
    "Teaching Assistant": {
        "Organization": "University of Toronto Rotman",
        "Dates": "Sept 2023 - Present",
        "Description": "Assist course instructors with grading, lead tutorial sessions, and provide student support for analytics coursework."
    },
    "AI Practitioner": {
        "Organization": "AI Lab / Projects",
        "Dates": "Jan 2026 - Present",
        "Description": "Develop and apply AI/ML solutions for data analysis projects, prototype models, and evaluate model performance."
    },
    "Finance Associate": {
        "Organization": "Corporate Finance Team",
        "Dates": "2022 - 2023",
        "Description": "Supported month-end reporting, reconciliations, and improvements to reporting processes using Excel and SQL."
    },
    "Volunteer Coordinator": {
        "Organization": "Community Organization",
        "Dates": "2021 - 2022",
        "Description": "Coordinated volunteers, organized events, and managed logistics to ensure program success."
    },
    "Volunteer": {
        "Organization": "Local Shelter",
        "Dates": "2019 - 2021",
        "Description": "Provided community assistance, managed administrative tasks, and helped run outreach events."
    },
    "Server": {
        "Organization": "Hospitality (Part-time)",
        "Dates": "2018 - 2020",
        "Description": "Delivered high-quality customer service in fast-paced environments; developed teamwork and time management skills."
    }
}

# -------------------------
# Header / top of page
# -------------------------
st.title("Cathy Yu")
st.subheader("Master Student | Finance | Economics | Aspiring Risk Manager")

# Two-column quick facts layout (responsive)
left_col, right_col = st.columns([2, 1])
with left_col:
    st.markdown("**Profile**")
    st.write(profile_summary)
with right_col:
    st.markdown("**Quick Facts**")
    st.write(f"**University:** {education['University']}")
    st.write(f"**Degree:** {education['Degree']}")
    st.write(f"**Program:** {education['Program']}")
    st.write(f"**CGPA:** {education['CGPA']}")
    st.write("**Goal:** Work in risk management")

    if show_contact:
        st.markdown("**Contact**")
        st.write("Email: cathy.yu@example.com")
        st.write("LinkedIn: linkedin.com/in/cathy-yu")
        st.write("Location: Toronto, ON")

# -------------------------
# Section content
# -------------------------
# ABOUT
if section == "About":
    st.header("About")
    st.write(profile_summary)
    st.markdown("**Strengths**")
    st.write("- Responsible\n- Organized\n- Team-oriented\n- Strong time management\n- Multitasking")

# EDUCATION
if section == "Education":
    st.header("Education")
    st.write("**University of Toronto Rotman**")
    st.write(f"{education['Degree']} — {education['Program']}")
    st.write(f"CGPA: {education['CGPA']}")
    st.markdown("Relevant coursework: Financial Risk Management, Econometrics, Data Mining, Financial Modelling")

    # Education skills/coursework table: shows course or area and key skills learned
    st.subheader("Relevant Coursework & Skills")
    edu_skills_data = [
        ("Financial Risk Management", "Risk analysis, credit risk basics, scenario analysis"),
        ("Econometrics", "Statistical modeling, regression, hypothesis testing"),
        ("Data Mining", "Feature engineering, clustering, data preprocessing"),
        ("Financial Modelling", "DCF, sensitivity analysis, model validation")
    ]
    edu_skills_df = pd.DataFrame(edu_skills_data, columns=["Course / Area", "Key Skills"])
    st.table(edu_skills_df)

# EXPERIENCE
if section == "Experience":
    st.header("Experience")
    st.write("Use the sidebar multiselect to filter which roles to show.")
    # Create a DataFrame summary of selected experiences for the table
    exp_rows = []
    for role in selected_experiences:
        d = experience_details.get(role, {})
        exp_rows.append({
            "Role": role,
            "Organization": d.get("Organization", ""),
            "Dates": d.get("Dates", ""),
            "Summary": d.get("Description", "")
        })
    exp_df = pd.DataFrame(exp_rows)

    # Show the table of experiences
    st.subheader("Experience Table")
    st.dataframe(exp_df)

    # Experience Timeline — HTML/CSS infographic (replaces Plotly timeline)
    st.subheader("Experience Timeline")
    # Build a JSON-safe list of timeline items from selected experiences
    timeline_items = []
    # color palette for roles (fallback if role not in map)
    color_map = {
        "Investment Analyst": "#2E86AB",
        "Finance Associate": "#F39C12",
        "Financial Analyst Intern": "#8E44AD",
        "Teaching Assistant": "#27AE60",
        "AI Practitioner": "#E74C3C",
        "Volunteer Coordinator": "#3498DB",
        "Volunteer": "#95A5A6",
        "Server": "#34495E",
    }

    # bullets mapping for visual timeline details
    bullets_map = {
        "Investment Analyst": [
            "Financial modeling (DCF, comparables)",
            "Investment research and report generation",
            "Data analysis using Excel and SQL",
        ],
        "Finance Associate": [
            "Month-end reporting and reconciliations",
            "Process improvement with Excel and SharePoint",
            "Prepared internal finance deliverables",
        ],
        "Financial Analyst Intern": [
            "Supported financial analysis and valuations",
            "Prepared materials for quarterly reports",
            "Assisted data collection and cleanup",
        ],
        "Teaching Assistant": [
            "Led tutorial sessions and office hours",
            "Graded assignments and provided feedback",
            "Supported student learning for analytics courses",
        ],
        "AI Practitioner": [
            "Built and validated ML prototypes",
            "Performed feature engineering and evaluation",
            "Collaborated on data-driven projects",
        ],
        "Volunteer Coordinator": [
            "Managed volunteer schedules and training",
            "Planned and executed community events",
            "Handled logistics and communication",
        ],
        "Volunteer": [
            "Community outreach and support",
            "Administrative assistance",
        ],
        "Server": [
            "Provided customer service in fast-paced settings",
            "Coordinated with team to deliver service",
        ],
    }

    # Build timeline_items preserving order and alternating sides
    for i, role in enumerate(selected_experiences):
        info = experience_details.get(role, {})
        date = info.get("Dates", "")
        title = role
        org = info.get("Organization", "")
        color = color_map.get(role, "#2E86AB")
        bullets = bullets_map.get(role, [info.get("Description", "")])
        side = "top" if i % 2 == 0 else "bottom"
        timeline_items.append({
            "date": date,
            "title": title,
            "org": org,
            "side": side,
            "color": color,
            "bullets": bullets,
        })

    # Render the HTML/CSS timeline (grid-based layout to avoid overlaps)
    with st.container():
        css = """
        <style>
        .timeline-wrapper{position:relative;padding:60px 40px 100px 40px;margin:10px 0 40px 0;width:100%}
        .timeline-line{position:absolute;left:5%;right:5%;top:50%;height:4px;background:#eee;border-radius:2px;z-index:1}
        .timeline-grid{display:grid;grid-auto-flow:column;align-items:center;justify-items:center;gap:36px;width:90%;margin:0 auto;position:relative}
        .grid-cell{display:grid;grid-template-rows:1fr auto 1fr;align-items:center;justify-items:center;position:relative;min-height:260px}
        .top-slot{display:flex;align-items:flex-end;justify-content:center;padding-bottom:8px}
        .center-slot{display:flex;align-items:center;justify-content:center;position:relative}
        .bottom-slot{display:flex;align-items:flex-start;justify-content:center;padding-top:8px}
        .milestone{width:18px;height:18px;border-radius:4px;z-index:4;box-shadow:0 2px 6px rgba(0,0,0,0.12)}
        .connector-up,.connector-down{position:absolute;left:50%;width:3px;background:linear-gradient(rgba(0,0,0,0.12), rgba(0,0,0,0.05));transform:translateX(-50%);z-index:2}
        .connector-up{bottom:50%;height:64px}
        .connector-down{top:50%;height:64px}
        .card{background:#fff;padding:12px;border-radius:8px;box-shadow:0 8px 24px rgba(0,0,0,0.06);width:240px;max-width:85%;z-index:5}
        .card h4{margin:0 0 6px 0;font-size:15px}
        .card .org{font-weight:600;color:#666;font-size:13px}
        .card .date{font-weight:700;font-size:12px;margin-bottom:6px;color:#fff;padding:4px 8px;border-radius:4px;display:inline-block}
        .card ul{margin:6px 0 0 18px;padding:0;color:#222}
        @media (max-width:1000px){
            .timeline-wrapper{padding:40px 12px 80px 12px}
            .grid-cell{min-height:220px}
            .card{width:180px}
            .connector-up,.connector-down{height:48px}
        }
        </style>
        """

        # Build HTML using a responsive CSS grid to evenly space items and avoid overlap
        n = len(timeline_items)
        html = '<div class="timeline-wrapper">'
        html += '<div class="timeline-line"></div>'
        html += f'<div class="timeline-grid" style="grid-template-columns: repeat({n}, 1fr);">'

        for item in timeline_items:
            side = item.get('side', 'top')
            color = item.get('color', '#2E86AB')
            bullets_html = ''.join([f"<li>{b}</li>" for b in item['bullets']])
            # build cell
            cell = '<div class="grid-cell">'
            # top slot
            if side == 'top':
                cell += f"<div class='top-slot'><div class='card top'><h4 style='color:{color};'>{item['title']} <span class='org'>- {item['org']}</span></h4><div class='date' style='background:{color};'>{item['date']}</div><ul>{bullets_html}</ul></div></div>"
                cell += f"<div class='center-slot'><div class='connector-down' style='background:{color};'></div><div class='milestone' style='background:{color};'></div></div>"
                cell += '<div class="bottom-slot"></div>'
            else:
                cell += '<div class="top-slot"></div>'
                cell += f"<div class='center-slot'><div class='milestone' style='background:{color};'></div><div class='connector-up' style='background:{color};'></div></div>"
                cell += f"<div class='bottom-slot'><div class='card bottom'><h4 style='color:{color};'>{item['title']} <span class='org'>- {item['org']}</span></h4><div class='date' style='background:{color};'>{item['date']}</div><ul>{bullets_html}</ul></div></div>"

            cell += '</div>'
            html += cell

        html += '</div>'
        html += '</div>'

        st.markdown(css + html, unsafe_allow_html=True)

    # Detailed expanders beneath the table
    st.subheader("Details")
    for role in selected_experiences:
        info = experience_details.get(role)
        if info:
            with st.expander(f"{role} — {info['Organization']} ({info['Dates']})"):
                st.write(info["Description"])
                if role == "Investment Analyst":
                    st.write("- Financial modeling (DCF, comparables)\n- Investment research and report generation\n- Data analysis using Excel and SQL")
                elif role == "Finance Associate":
                    st.write("- Month-end reporting\n- Reconciliations\n- Process improvement using Excel and SharePoint")
                elif role == "Volunteer Coordinator":
                    st.write("- Volunteer scheduling and training\n- Event planning and execution")
                elif role == "Volunteer":
                    st.write("- Community outreach and support\n- Administrative assistance")
                elif role == "Server":
                    st.write("- Customer service\n- Team collaboration in high-volume operations")

# SKILLS
if section == "Skills":
    st.header("Skills")
    st.write("Interactive skills table and proficiency chart. Adjust the minimum proficiency using the sidebar slider.")

    # Filter skills by slider
    filtered_skills = skills_df[skills_df["Proficiency"] >= min_proficiency].sort_values("Proficiency", ascending=False)

    # Skills table
    st.subheader("Skills Table")
    st.table(filtered_skills.reset_index(drop=True))

    # Chart for skill proficiency
    st.subheader("Skill Proficiency Chart")
    if filtered_skills.empty:
        st.info("No skills meet the selected minimum proficiency. Lower the slider to see skills.")
    else:
        if chart_type == "Bar (vertical)":
            fig = px.bar(
                filtered_skills,
                x="Skill",
                y="Proficiency",
                color="Proficiency",
                color_continuous_scale="Blues",
                labels={"Proficiency": "Proficiency (%)"},
                height=450
            )
        else:  # horizontal
            fig = px.bar(
                filtered_skills,
                x="Proficiency",
                y="Skill",
                orientation="h",
                color="Proficiency",
                color_continuous_scale="Blues",
                labels={"Proficiency": "Proficiency (%)"},
                height=450
            )
        fig.update_layout(margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig, use_container_width=True)

# LANGUAGES
if section == "Languages":
    st.header("Languages")
    st.write("Languages and proficiencies.")
    st.table(languages_df)

# Footer with downloadable resume (plain text)
st.markdown("---")
left, right = st.columns([3, 1])
with left:
    st.write("Thank you for viewing my interactive resume.")
with right:
    resume_text = f"""Cathy Yu
Master of Management Analytics — University of Toronto Rotman
CGPA: {education['CGPA']}
Email: cathy.yu@example.com
LinkedIn: linkedin.com/in/cathy-yu
"""
    st.download_button("Download mini-resume", data=resume_text, file_name="Cathy_Yu_resume.txt", mime="text/plain")
