import io
import os
import re
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Pharmacy Residency Match Analyzer", page_icon="💊", layout="wide"
)

# --- MODERN POLISHED NEUTRAL PALETTE CSS WITH FULL TEXT WRAPPING & DROPDOWN FIXES ---
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');

    :root {
        --background-color: #FAF6F0;
        --secondary-background: #FFFFFF;
        --text-color: #5C4E43;
        --border-color: #E3D5C9;
        --primary-color: #C8AD93;
    }

    .stApp {
        background-color: #FAF6F0 !important;
        color: #5C4E43 !important;
        font-family: 'Plus Jakarta Sans', sans-serif;
        word-wrap: break-word !important;
        overflow-wrap: break-word !important;
    }

    [data-testid="stSidebar"] {
        background-color: #F4EDE4 !important;
        border-right: 1px solid #E3D5C9 !important;
        color: #5C4E43 !important;
        box-shadow: 2px 0 10px rgba(0,0,0,0.01);
        word-wrap: break-word !important;
        overflow-wrap: break-word !important;
    }

    [data-testid="stSidebar"] label, [data-testid="stSidebar"] .stMarkdown, [data-testid="stSidebar"] span, [data-testid="stSidebar"] div {
        color: #5C4E43 !important;
        word-wrap: break-word !important;
        overflow-wrap: break-word !important;
    }

    .stTextInput input, .stSlider, .stTextArea textarea {
        background-color: #FFFFFF !important;
        color: #5C4E43 !important;
        border: 1px solid #D9C8B9 !important;
        border-radius: 10px !important;
        padding: 8px !important;
    }

    .stSelectbox div[data-baseweb="select"] {
        background-color: #FFFFFF !important;
        color: #5C4E43 !important;
        border: 1px solid #D9C8B9 !important;
        border-radius: 10px !important;
    }

    div[data-baseweb="popover"] div, div[data-baseweb="menu"] div, span[data-baseweb="tag"] {
        white-space: normal !important;
        word-break: break-word !important;
        overflow-wrap: break-word !important;
    }

    div[data-testid="stMetric"] {
        background: #FFFFFF !important;
        padding: 20px;
        border-radius: 16px;
        border: 1px solid #E3D5C9 !important;
        box-shadow: 0 4px 6px -1px rgba(92, 78, 67, 0.03), 0 2px 4px -1px rgba(92, 78, 67, 0.02);
    }

    div[data-testid="stMetric"] label, div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #5C4E43 !important;
    }

    .stButton button {
        background-color: #C8AD93 !important;
        color: #FFFFFF !important;
        border: none;
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 10px 20px !important;
        transition: all 0.2s ease-in-out;
        white-space: normal !important;
        word-break: break-word !important;
    }
    .stButton button:hover {
        background-color: #B59A80 !important;
        color: #FFFFFF !important;
        box-shadow: 0 6px 15px rgba(200, 173, 147, 0.25);
        transform: translateY(-1px);
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: transparent;
        padding-bottom: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #F4EDE4 !important;
        border-radius: 10px !important;
        color: #8C7A6B !important;
        border: 1px solid #E3D5C9 !important;
        padding: 12px 18px !important;
        font-weight: 600;
        box-shadow: 0 1px 3px rgba(92, 78, 67, 0.02);
    }
    .stTabs [aria-selected="true"] {
        background-color: #C8AD93 !important;
        color: #FFFFFF !important;
        border: 1px solid #C8AD93 !important;
        box-shadow: 0 4px 12px rgba(200, 173, 147, 0.25) !important;
    }

    .stAlert {
        background-color: #F4EDE4 !important;
        border: 1px solid #E3D5C9 !important;
        color: #5C4E43 !important;
        border-radius: 12px !important;
        box-shadow: 0 2px 4px rgba(92, 78, 67, 0.01);
        word-wrap: break-word !important;
        overflow-wrap: break-word !important;
    }

    p, span, label, h1, h2, h3, h4, h5, h6, li, div {
        color: #5C4E43;
        word-wrap: break-word !important;
        overflow-wrap: break-word !important;
    }

    .wrapped-box {
        background-color: #FFFFFF;
        border: 2px solid #C8AD93;
        padding: 15px;
        border-radius: 12px;
        font-weight: bold;
        color: #5C4E43;
        margin-bottom: 15px;
        box-shadow: 0 2px 6px rgba(92, 78, 67, 0.04);
        word-wrap: break-word !important;
        overflow-wrap: break-word !important;
        white-space: normal !important;
    }
    .highlight-fit {
        background-color: #F4EDE4;
        border: 2px solid #C8AD93;
        padding: 12px;
        border-radius: 10px;
        font-weight: bold;
        color: #5C4E43;
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 15px;
        word-wrap: break-word !important;
        overflow-wrap: break-word !important;
    }

    .rpd-score-box {
        background: linear-gradient(135deg, #4A3B32 0%, #2D231C 100%) !important;
        border: 2px solid #D4B294 !important;
        padding: 16px !important;
        border-radius: 14px !important;
        text-align: center !important;
        box-shadow: 0 6px 16px rgba(45, 35, 28, 0.25) !important;
        margin-bottom: 12px !important;
    }
    .rpd-score-box h3, .rpd-score-box p, .rpd-score-box span {
        color: #FFF8F0 !important;
        margin: 0 !important;
    }
    .rpd-score-val {
        font-size: 1.8rem !important;
        font-weight: 800 !important;
        color: #F3E0D0 !important;
        letter-spacing: -0.5px;
    }

    .stDataFrame, .stDataFrame div, .stDataFrame table, .stDataFrame th, .stDataFrame td {
        word-wrap: break-word !important;
        overflow-wrap: break-word !important;
        white-space: normal !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_data():
    excel_path = "saved-programs-2026-08-07.xlsx"
    if not os.path.exists(excel_path):
        st.warning(
            f"Data file '{excel_path}' was not found in the working directory. "
            "Showing sample placeholder rows so the interface remains interactive."
        )
        sample_df = pd.DataFrame(
            [
                {
                    "Program Name": "UF Health Shands Hospital PGY1 Pharmacy",
                    "Location": "Gainesville, FL",
                    "Category": "PGY1 Pharmacy",
                    "Estimated Stipend": "$52,000",
                    "Total Beds": 1162,
                    "Application Deadline": "2027-01-05",
                    "Number of Positions": 12,
                    "Website": "https://ufhealth.org",
                    "Residency Description": "Large academic medical center with broad acute care, critical care, and ambulatory rotations.",
                    "Eligibility Requirements for Program": "PharmD degree from ACPE-accredited school, eligible for FL licensure.",
                },
                {
                    "Program Name": "Tampa General Hospital PGY1 Pharmacy",
                    "Location": "Tampa, FL",
                    "Category": "PGY1 Pharmacy",
                    "Estimated Stipend": "$54,000",
                    "Total Beds": 1041,
                    "Application Deadline": "2027-01-04",
                    "Number of Positions": 10,
                    "Website": "https://www.tgh.org",
                    "Residency Description": "Level I trauma and academic medical center offering longitudinal clinical and leadership experiences.",
                    "Eligibility Requirements for Program": "PharmD degree, PhORCAS application, interview required.",
                },
                {
                    "Program Name": "Lakeland Regional Health PGY1 Pharmacy",
                    "Location": "Lakeland, FL",
                    "Category": "PGY1 Pharmacy",
                    "Estimated Stipend": "$51,500",
                    "Total Beds": 890,
                    "Application Deadline": "2027-01-06",
                    "Number of Positions": 6,
                    "Website": "https://mylrh.org",
                    "Residency Description": "High-volume regional referral center with strong acute care, ED, and teaching opportunities.",
                    "Eligibility Requirements for Program": "PharmD degree, eligible for FL pharmacist licensure.",
                },
            ]
        )
        df = sample_df
    else:
        df = pd.read_excel(excel_path, sheet_name="Report")

    def extract_state(location):
        if pd.isna(location):
            return "Unknown"
        parts = str(location).split(",")
        if len(parts) >= 2:
            return parts[1].strip()
        return "Unknown"

    df["State_Code"] = df["Location"].apply(extract_state)
    df["Deadline_Display"] = (
        df["Application Deadline"]
        .astype(str)
        .str.replace("2025", "2027")
        .str.replace("2026", "2027")
    )

    state_coords = {
        "AL": [32.3182, -86.9023], "AK": [64.2008, -149.4937], "AZ": [34.0489, -111.0937],
        "AR": [35.2010, -91.8318], "CA": [36.7783, -119.4179], "CO": [39.5501, -105.7821],
        "CT": [41.6032, -73.0877], "DE": [39.3185, -75.5071], "FL": [27.6648, -81.5158],
        "GA": [32.1656, -82.9001], "HI": [19.8968, -155.5828], "ID": [44.0682, -114.7420],
        "IL": [40.6331, -89.3985], "IN": [40.2672, -86.1349], "IA": [41.8780, -93.0977],
        "KS": [39.0119, -98.4842], "KY": [37.8393, -84.2700], "LA": [30.9843, -91.9623],
        "ME": [45.2538, -69.4455], "MD": [39.0458, -76.6413], "MA": [42.4072, -71.3824],
        "MI": [44.3148, -85.6024], "MN": [46.7296, -94.6859], "MS": [32.3547, -89.3985],
        "MO": [37.9643, -91.8318], "MT": [46.8797, -110.3626], "NE": [41.4925, -99.9018],
        "NV": [38.8026, -116.4194], "NH": [43.1939, -71.5724], "NJ": [40.0583, -74.4057],
        "NM": [34.5199, -105.8701], "NY": [43.2994, -74.2179], "NC": [35.7596, -79.0193],
        "ND": [47.5515, -101.0020], "OH": [40.4173, -82.9071], "OK": [35.0078, -97.0929],
        "OR": [43.8041, -120.5542], "PA": [41.2033, -77.1945], "RI": [41.5801, -71.4774],
        "SC": [33.8361, -81.1637], "SD": [43.9695, -99.9018], "TN": [35.5175, -86.5804],
        "TX": [31.9686, -99.9018], "UT": [39.3200, -111.0937], "VT": [44.5588, -72.5778],
        "VA": [37.4316, -78.6569], "WA": [47.4371, -120.4472], "WV": [38.5976, -80.4549],
        "WI": [43.7844, -88.7879], "WY": [43.0759, -107.2903],
    }

    def get_lat(state):
        return state_coords.get(state, [37.0902, -95.7129])[0]

    def get_lon(state):
        return state_coords.get(state, [37.0902, -95.7129])[1]

    df["lat"] = df["State_Code"].apply(get_lat)
    df["lon"] = df["State_Code"].apply(get_lon)

    def ensure_valid_url(row):
        website = row.get("Website", "")
        if pd.notna(website) and str(website).strip() != "":
            return str(website).strip()
        prog_name = str(row.get("Program Name", "Pharmacy Residency"))
        query_encoded = prog_name.replace(" ", "+")
        return f"https://www.ashp.org/professional-development/residency-information/residency-directory?search={query_encoded}"

    df["Resolved_Website"] = df.apply(ensure_valid_url, axis=1)
    return df


def compute_program_fit(row, candidate_score):
    beds = row.get("Total Beds", 0)
    is_high_intensity = bool(
        (pd.notna(beds) and pd.to_numeric(beds, errors="coerce") > 500)
        or "University" in str(row.get("Program Name", ""))
        or "Academic" in str(row.get("Program Name", ""))
    )
    intensity_label = (
        "High Intensity (Academic / Large Health System)"
        if is_high_intensity
        else "Standard Intensity (Community / General)"
    )
    required_score = 80 if is_high_intensity else 65

    if candidate_score >= required_score + 10:
        fit_status = "Safety"
    elif candidate_score >= required_score:
        fit_status = "Target"
    else:
        fit_status = "Reach"

    return fit_status, intensity_label, required_score


def extract_uploaded_cv_text(uploaded_file):
    if uploaded_file is None:
        return ""
    file_name = uploaded_file.name.lower()
    raw_bytes = uploaded_file.getvalue()

    if file_name.endswith((".txt", ".md")):
        return raw_bytes.decode("utf-8", errors="ignore")

    if file_name.endswith(".pdf"):
        try:
            from pypdf import PdfReader

            reader = PdfReader(io.BytesIO(raw_bytes))
            return "\n".join(page.extract_text() or "" for page in reader.pages)
        except Exception:
            return re.sub(r"[^\x20-\x7E\n]", " ", raw_bytes.decode("latin-1", errors="ignore"))

    if file_name.endswith(".docx"):
        try:
            import docx

            document = docx.Document(io.BytesIO(raw_bytes))
            return "\n".join(p.text for p in document.paragraphs if p.text.strip())
        except Exception:
            return re.sub(r"[^\x20-\x7E\n]", " ", raw_bytes.decode("latin-1", errors="ignore"))

    return raw_bytes.decode("utf-8", errors="ignore")


df_programs = load_data()

if "saved_list" not in st.session_state:
    st.session_state.saved_list = []

st.title("Pharmacy Residency Match Analyzer")
st.caption("Clinical Program Match & Strategic Evaluation Engine (ASHP Network)")

# --- DESKTOP EXPERIENCE NOTICE ---
st.warning(
    "Optimal Experience Notice: For the best viewing experience and"
    " easiest navigation through program metrics and data tables, please view"
    " this platform on a laptop or desktop computer."
)

# --- PROFESSIONAL DISCLAIMER ---
st.info(
    "System Notice & Credits: This platform was created by **Fareed"
    " Rasul** as an architectural guide for residency pathways. "
    "\n\n"
    "⚠️ **Important Reference Disclaimer:** This tool is strictly provided for general reference and self-evaluation purposes only. It does not constitute an absolute admission or match guarantee. **All information, program requirements, deadlines, and criteria must be double-checked and verified via official accounts, official ASHP directories, and primary program websites.**"
    "\n\n"
    "Connect with Fareed:\n"
    "- TikTok: [@fareedrasul](https://www.tiktok.com/@fareedrasul)\n"
    "- Instagram: [@fareed_rasul](https://www.instagram.com/fareed_rasul)\n"
    "- Email: [fareedrasul69@gmail.com](mailto:fareedrasul69@gmail.com)"
)

# --- DATA PRIVACY DISCLAIMER ---
st.warning(
    "🔒 **Data Privacy Disclaimer:** Uploaded files are held in temporary memory only and deleted when you clear the upload or close your browser tab. CV content is processed by Google Gemini and is subject to Google's data policies. Please remove sensitive personal information before uploading."
)

pharmacy_schools = [
    "Other / International",
    "Albany College of Pharmacy and Health Sciences",
    "American University of Health Sciences",
    "Appalachian College of Pharmacy",
    "Auburn University",
    "Belmont University",
    "Binghamton University (SUNY)",
    "Butler University",
    "California Health Sciences University",
    "California Northstate University",
    "Campbell University",
    "Cedarville University",
    "Chapman University",
    "Chicago State University",
    "Concordia University Wisconsin",
    "Creighton University",
    "D'Youville University",
    "Drake University",
    "Duquesne University",
    "East Tennessee State University",
    "Fairleigh Dickinson University",
    "Ferris State University",
    "Florida Agricultural and Mechanical University",
    "Hampton University",
    "Harding University",
    "High Point University",
    "Howard University",
    "Husson University",
    "Idaho State University",
    "Keck Graduate Institute (KGI)",
    "Lake Erie College of Osteopathic Medicine (LECOM)",
    "Larkin University",
    "Lipscomb University",
    "Loma Linda University",
    "Long Island University (LIU Pharmacy)",
    "Manchester University",
    "Marshall University",
    "Massachusetts College of Pharmacy and Health Sciences (MCPHS)",
    "Mayo Clinic Alix School of Medicine / Pharmacy",
    "Medical University of South Carolina",
    "Mercer University",
    "Midwestern University (Arizona)",
    "Midwestern University (Illinois)",
    "Northeast Ohio Medical University (NEOMED)",
    "Northeastern University",
    "Northwest Nazarene University / Programs",
    "Nova Southeastern University",
    "Ohio Northern University",
    "Oregon State University",
    "Pacific University Oregon",
    "Palm Beach Atlantic University",
    "Philadelphia College of Osteopathic Medicine",
    "Presbyterian College",
    "Purdue University",
    "Regis University",
    "Roosevelt University",
    "Rosalind Franklin University",
    "Rutgers, The State University of New Jersey",
    "Samford University",
    "Shenandoah University",
    "South Dakota State University",
    "South University",
    "Southern Illinois University Edwardsville",
    "St. John Fisher University",
    "St. John's University",
    "St. Louis College of Pharmacy (UHSP)",
    "Temple University",
    "Texas A&M University",
    "Texas Tech University Health Sciences Center",
    "Thomas Jefferson University",
    "Touro College of Pharmacy (New York)",
    "Union University",
    "University of Arizona",
    "University of Arkansas for Medical Sciences",
    "University of Buffalo (SUNY)",
    "University of California, Irvine",
    "University of California, San Diego",
    "University of California, San Francisco",
    "University of Cincinnati",
    "University of Colorado",
    "University of Connecticut",
    "University of Findlay",
    "University of Florida",
    "University of Georgia",
    "University of Hawaii at Hilo",
    "University of Houston",
    "University of Idaho",
    "University of Illinois Chicago",
    "University of Iowa",
    "University of Kansas",
    "University of Kentucky",
    "University of Louisiana Monroe",
    "University of Maryland",
    "University of Massachusetts",
    "University of Michigan",
    "University of Minnesota",
    "University of Mississippi",
    "University of Missouri-Kansas City",
    "University of Montana",
    "University of Nebraska Medical Center",
    "University of New England",
    "University of New Mexico",
    "University of North Carolina at Chapel Hill",
    "University of North Dakota",
    "University of North Texas System",
    "University of Oklahoma",
    "University of the Pacific",
    "University of Pittsburgh",
    "University of Puerto Rico",
    "University of Rhode Island",
    "University of Saint Joseph",
    "University of South Carolina",
    "University of South Florida",
    "University of Southern California (USC)",
    "University of Tennessee Health Science Center",
    "University of Texas at Austin",
    "University of Toledo",
    "University of Utah",
    "University of Vermont",
    "University of Washington",
    "University of Wisconsin-Madison",
    "University of Wyoming",
    "VCU School of Pharmacy (Virginia Commonwealth)",
    "Washington State University",
    "Wayne State University",
    "Western New England University",
    "Western University of Health Sciences",
    "West Virginia University",
    "Wilkes University",
    "Wingate University",
    "Xavier University of Louisiana",
    "Yeshiva University",
]

high_pass_rate_schools = [
    "University of Florida",
    "University of Michigan",
    "University of Puerto Rico",
    "Husson University",
    "Idaho State University",
    "East Tennessee State University",
    "University of Oklahoma",
    "University of the Incarnate Word",
    "University of California, San Diego",
    "University of South Carolina",
    "University of Buffalo",
    "Ohio Northern University",
    "Union University",
    "University of Cincinnati",
    "University of Findlay",
    "Purdue University",
    "University of Utah",
    "University of Minnesota",
    "University of Washington",
    "Auburn University",
    "Duquesne University",
    "Ferris State University",
    "University of Kentucky",
    "Samford University",
    "Creighton University",
    "Drake University",
    "Rutgers, The State University of New Jersey",
]

# --- SIDEBAR NAVIGATION & USER PROFILE INPUTS ---
st.sidebar.title("Navigation & Profile")
sidebar_mode = st.sidebar.radio("Go To", ["Platform Tools", "📖 User Guide & Instructions"])

if sidebar_mode == "📖 User Guide & Instructions":
    st.header("User Guide & Instructions")
    st.markdown(
        """
    ### Welcome, Future Pharmacy Resident
    This platform serves as your comprehensive command center for navigating the ASHP residency match process, powered by empirically validated RPD survey data ($n=36$).

    #### Data Privacy Disclaimer
    Uploaded files are held in temporary memory only and deleted when you clear the upload or close your browser tab. CV content is processed by Google Gemini and is subject to Google's data policies. Please remove sensitive personal information before uploading.

    #### 1. Build Your Candidate Profile (Sidebar)
- Input your College of Pharmacy, PharmD GPA, Honor Society Memberships, Leadership Experience, Community Service, Research Background, Poster Presentation Level, Recommendation Letter Quality, and Work Experience.
- The system instantly computes your RPD-Validated Match Score out of 100.

    #### 2. Explore Platform Tools
- **Program Query:** Search specific health systems and view dynamic **Reach, Target, Safety** fits.
- **State & Track Filter:** Filter nationwide listings by state and clinical focus.
- **Interactive Map:** Visualize geographic cluster distributions across US residency sites.
- **Peer Cohort Analytics:** Compare your profile metrics against national averages.
- **CV Match Evaluator:** Upload your CV document to receive real-time automated feedback and keyword gap analysis.
- **Program Interview Hub:** Review official ASHP interview prep questions and structured behavioral responses.
- **Advanced LOI Generator:** Dynamically build customized Letters of Intent.
- **LOR Strategy & Guide:** Step-by-step framework to successfully secure a 'Highly Recommend' evaluation.

    ---
    *Created by Fareed Rasul.*
    """
    )
else:
    st.sidebar.markdown("---")
    st.sidebar.header("Candidate Profile")

    user_pharm_school = st.sidebar.selectbox("College of Pharmacy", pharmacy_schools)
    gpa = st.sidebar.slider("PharmD GPA", 2.00, 4.00, 3.50, 0.01)

    honor_society = st.sidebar.selectbox(
        "Participation in Honor Societies (PLS/Rho Chi)",
        [
            "None",
            "Member of One (Rho Chi OR PLS)",
            "Member of Both (Rho Chi AND PLS)",
            "Officer / Leadership Role in Rho Chi or PLS",
        ],
    )

    leadership = st.sidebar.selectbox(
        "Leadership Experience",
        ["None", "Local Committee / Member", "Local Officer", "Executive / Multi-Officer"],
    )

    community_service = st.sidebar.selectbox(
        "Community Service During Pharmacy School",
        [
            "Minimal / None",
            "Moderate Involvement (Local Events / Health Fairs)",
            "Extensive Involvement (Regular Volunteering / Board Lead)",
        ],
    )

    research = st.sidebar.selectbox("Research Participation", ["No", "Yes"])

    poster_level = st.sidebar.selectbox(
        "Poster Presentations",
        ["None", "Local", "State", "Regional", "National"],
    )

    lor_strength = st.sidebar.selectbox(
        "Quality of Letter of Recommendations",
        [
            "Highly recommend",
            "Recommend",
            "Recommend with reservations",
            "Do not recommend",
        ],
    )

    work_experience = st.sidebar.selectbox(
        "Work Experience",
        [
            "None / Minimal",
            "0 - 6 Months",
            "6 - 12 Months",
            "1 Year Plus Experience",
        ],
    )

    # --- EMPIRICALLY VALIDATED RPD LIKERT SCALE SCORING ALGORITHM (n=36) ---
    score = 0.0

    if lor_strength == "Highly recommend":
        score += 13.78
    elif lor_strength == "Recommend":
        score += 9.0
    elif lor_strength == "Recommend with reservations":
        score += 4.0
    else:
        score += 0.0

    if work_experience == "1 Year Plus Experience":
        score += 12.71
    elif work_experience == "6 - 12 Months":
        score += 9.5
    elif work_experience == "0 - 6 Months":
        score += 6.0
    else:
        score += 2.0

    if leadership == "Executive / Multi-Officer":
        score += 12.47
    elif leadership == "Local Officer":
        score += 8.5
    elif leadership == "Local Committee / Member":
        score += 5.0
    else:
        score += 2.0

    if research == "Yes":
        score += 11.45
    else:
        score += 2.0

    if poster_level == "National":
        score += 11.12
    elif poster_level == "Regional":
        score += 8.5
    elif poster_level == "State":
        score += 6.0
    elif poster_level == "Local":
        score += 3.5
    else:
        score += 0.0

    score += (gpa / 4.00) * 10.88

    if community_service == "Extensive Involvement (Regular Volunteering / Board Lead)":
        score += 9.96
    elif community_service == "Moderate Involvement (Local Events / Health Fairs)":
        score += 6.5
    else:
        score += 2.0

    is_high_tier_school = any(
        s.lower() in user_pharm_school.lower() for s in high_pass_rate_schools
    )
    if is_high_tier_school:
        score += 8.88
    else:
        score += 4.5

    if honor_society == "Officer / Leadership Role in Rho Chi or PLS":
        score += 8.79
    elif honor_society == "Member of Both (Rho Chi AND PLS)":
        score += 7.0
    elif honor_society == "Member of One (Rho Chi OR PLS)":
        score += 4.5
    else:
        score += 1.0

    score = min(score, 100.0)

    if score >= 80:
        status_text = "Status: Highly Competitive"
    elif score >= 65:
        status_text = "Status: Competitive Standard"
    else:
        status_text = "Status: Developing Profile"

    st.sidebar.markdown("---")
    st.sidebar.markdown(
        f"""
        <div class="rpd-score-box">
            <p style="font-size: 0.85rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 4px;">RPD-Validated Score</p>
            <div class="rpd-score-val">{score:.1f} <span style="font-size: 1rem; font-weight: 500;">/ 100</span></div>
            <p style="font-size: 0.95rem; font-weight: 700; margin-top: 6px;">{status_text}</p>
        </div>
    """,
        unsafe_allow_html=True,
    )
    st.sidebar.caption(f"Institution: {user_pharm_school}")

    st.sidebar.markdown("---")
    st.sidebar.subheader("Live Profile Recommendations")

    recommendations = []
    if user_pharm_school == "Other / International":
        recommendations.append(
            "• Institutional Context: Coming from an external or international program means leaning heavily on strong regional APPE rotations and establishing direct connections with program preceptors."
        )
    elif user_pharm_school != "":
        recommendations.append(
            "• Network Leverage: Leverage your institution's alumni network and established regional preceptor ties to gain familiarity and comfort during application reviews."
        )

    if gpa < 3.5:
        recommendations.append(
            "• GPA Elevation: Consider highlighting high grades in advanced therapeutics or securing strong APPE rotation evaluations to compensate for a sub-3.5 GPA."
        )
    if honor_society == "None" and gpa >= 3.5:
        recommendations.append(
            "• Honor Society Eligibility: With a strong GPA, check your academic standing for Rho Chi or PLS eligibility to add formal academic prestige to your application."
        )
    if leadership in ["None", "Local Committee / Member"]:
        recommendations.append(
            "• Leadership Growth: Stepping into an officer role within professional organizations strengthens your executive profile."
        )
    if community_service == "Minimal / None":
        recommendations.append(
            "• Community Service: Engaging in pharmacy-led health fairs or community outreach events demonstrates civic leadership and patient advocacy."
        )
    if research == "No":
        recommendations.append(
            "• Research Background: Participating in clinical research or case reports adds significant value to your profile."
        )
    if poster_level == "None":
        recommendations.append(
            "• Poster Presentations: Submitting a poster to a state or national convention highlights scientific communication skills."
        )
    if lor_strength in ["Recommend", "Recommend with reservations", "Do not recommend"]:
        recommendations.append(
            "• Recommendation Quality: Cultivate relationships with clinical preceptors early during APPE rotations to secure a 'Highly recommend' evaluation."
        )
    if work_experience in ["None / Minimal", "0 - 6 Months"]:
        recommendations.append(
            "• Work Experience: Accumulating longitudinal pharmacy practice experience (hospital or community) strengthens clinical readiness metrics."
        )

    if recommendations:
        for rec in recommendations:
            st.sidebar.markdown(rec)
    else:
        st.sidebar.markdown(
            "Optimal profile configuration achieved. Focus on interview prep and letter of intent customization."
        )

    st.sidebar.markdown("---")
    st.sidebar.subheader(f"Saved List ({len(st.session_state.saved_list)})")
    if st.session_state.saved_list:
        for saved_item in st.session_state.saved_list:
            st.sidebar.write(f"- {saved_item}")
        if st.sidebar.button("Clear Entire List"):
            st.session_state.saved_list = []
            st.rerun()
    else:
        st.sidebar.caption("No programs bookmarked.")


# --- MAIN TABS ---
if sidebar_mode == "Platform Tools":
    st.header("Exploration Matrix")

    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs(
        [
            "Program Query",
            "State & Track Filter",
            "Interactive Map",
            "Peer Cohort Analytics",
            "CV Match Evaluator",
            "Program Interview Hub",
            "Advanced LOI Generator",
            "LOR Strategy & Guide",
        ]
    )

    with tab1:
        search_query = st.text_input("Search Hospital or Program Name", "", key="t1_search")
        if search_query:
            res = df_programs[
                df_programs["Program Name"].str.contains(search_query, case=False, na=False)
            ]

            if not res.empty:
                st.markdown(f"### Results Found: **{len(res)}**")
                for idx, row in res.iterrows():
                    st.markdown("---")
                    st.subheader(row["Program Name"])

                    fit_status, intensity_label, _ = compute_program_fit(row, score)

                    st.markdown(
                        f"""
                        <div class="highlight-fit">
                            FIT STATUS: {fit_status.upper()}
                        </div>
                    """,
                        unsafe_allow_html=True,
                    )

                    col_candidate, col_school = st.columns(2)

                    with col_candidate:
                        st.markdown("#### Candidate Assessment")
                        st.write(f"**Your Match Score:** {score:.1f} / 100")

                    with col_school:
                        st.markdown("#### School Information & Tier")
                        st.write(f"**Location:** {row.get('Location', 'N/A')}")
                        st.write(f"**Category:** {row.get('Category', 'N/A')}")
                        st.write(f"**Stipend:** {row.get('Estimated Stipend', 'N/A')}")
                        st.info(f"**Intensity Tier:** {intensity_label}")

                    st.markdown("---")

                    if fit_status == "Safety":
                        match_def = "High probability of interview extension and successful match alignment given strong profile metrics relative to program demands."
                        rec_action = "**Recommendation:** Strongly consider applying; exceptional strategic fit for your background."
                    elif fit_status == "Target":
                        match_def = "Balanced alignment with historical cohort averages; highly competitive with solid application packaging."
                        rec_action = "**Recommendation:** Solid target choice. Ensure targeted tailoring of your letter of intent."
                    else:
                        match_def = "Significant variance from program score benchmarks; high barrier to entry without unique distinguishing attributes."
                        rec_action = "**Recommendation:** Reach choice. Treat with caution or prioritize higher-aligned safety/target options."

                    state_code = row.get("State_Code", "Unknown")
                    umpje_states = ["IL", "CO", "ID", "ND", "UT", "WA"]
                    if state_code in umpje_states:
                        exam_policy = f"State MPJE Required (Participates/Aligns with multi-state standard options or UMPJE frameworks where applicable for {state_code})."
                    else:
                        exam_policy = f"Dedicated State MPJE Required for {state_code} licensure."

                    st.markdown(
                        f"""
                        <div class="wrapped-box">
                            <p>Fit Status: {fit_status}</p>
                            <p>Likelihood Definition: {match_def}</p>
                            <p>Recommendation: {rec_action}</p>
                            <p>Licensure Policy: {exam_policy}</p>
                        </div>
                    """,
                        unsafe_allow_html=True,
                    )

                    st.write(
                        f"**Deadline:** {row.get('Deadline_Display', 'N/A')} | **Slots:** {row.get('Number of Positions', 'N/A')}"
                    )

                    resolved_link = row.get("Resolved_Website", "")
                    if pd.notna(resolved_link) and str(resolved_link).strip() != "":
                        st.markdown(
                            f"**Official Portal / Directory Link:** [Access Link]({resolved_link})"
                        )

                    prog_name_str = row["Program Name"]
                    if st.button("Save to Portfolio", key=f"save_t1_{idx}"):
                        if prog_name_str not in st.session_state.saved_list:
                            st.session_state.saved_list.append(prog_name_str)
                            st.success("Saved successfully.")
                            st.rerun()
                        else:
                            st.info("Already in portfolio.")

                    with st.expander("Inspect Requirements & Specifications"):
                        st.write(
                            "**Description:**",
                            row.get("Residency Description", "No description available."),
                        )
                        st.write(
                            "**Eligibility Requirements:**",
                            row.get(
                                "Eligibility Requirements for Program",
                                "No specific requirements listed.",
                            ),
                        )
            else:
                st.info("No records match query.")
        else:
            st.caption("Enter a hospital or program name above to evaluate fit.")

    with tab2:
        col_s1, col_s2, col_s3 = st.columns(3)
        with col_s1:
            states = ["All"] + sorted(df_programs["State_Code"].dropna().unique().tolist())
            selected_state = st.selectbox("Select State", states, key="t2_state")
        with col_s2:
            categories = ["All"] + sorted(
                df_programs["Category"].dropna().unique().tolist()
            )
            selected_cat = st.selectbox("Category", categories, key="t2_cat")
        with col_s3:
            fit_filter = st.selectbox(
                "Fit Tier Filter", ["All", "Safety", "Target", "Reach"], key="t2_fit"
            )

        filtered = df_programs.copy()
        if selected_state != "All":
            filtered = filtered[filtered["State_Code"] == selected_state]
        if selected_cat != "All":
            filtered = filtered[filtered["Category"] == selected_cat]

        if not filtered.empty:
            fit_pairs = filtered.apply(lambda r: compute_program_fit(r, score), axis=1)
            filtered = filtered.assign(
                Fit_Status=[p[0] for p in fit_pairs],
                Intensity_Tier=[p[1] for p in fit_pairs],
            )
            if fit_filter != "All":
                filtered = filtered[filtered["Fit_Status"] == fit_filter]

        st.markdown(f"### Matching Programs: **{len(filtered)}**")
        if not filtered.empty:
            display_cols = [
                c
                for c in [
                    "Program Name",
                    "Location",
                    "Category",
                    "Fit_Status",
                    "Intensity_Tier",
                    "Estimated Stipend",
                    "Deadline_Display",
                    "Number of Positions",
                ]
                if c in filtered.columns
            ]
            st.dataframe(filtered[display_cols], use_container_width=True, hide_index=True)

            prog_choices = filtered["Program Name"].tolist()
            chosen_prog = st.selectbox(
                "Select a program to bookmark", prog_choices, key="t2_bookmark_sel"
            )
            if st.button("Bookmark Selected Program", key="t2_bookmark_btn"):
                if chosen_prog not in st.session_state.saved_list:
                    st.session_state.saved_list.append(chosen_prog)
                    st.success(f"Saved '{chosen_prog}' to your portfolio.")
                    st.rerun()
                else:
                    st.info("Program is already in your saved list.")
        else:
            st.info("No programs match the current filter selection.")

    with tab3:
        st.subheader("Geographic Cluster Map")
        map_states = st.multiselect(
            "Filter Map by State (leave empty for all)",
            sorted(df_programs["State_Code"].dropna().unique().tolist()),
            key="t3_states",
        )
        map_df = df_programs.copy()
        if map_states:
            map_df = map_df[map_df["State_Code"].isin(map_states)]

        if not map_df.empty and {"lat", "lon"}.issubset(map_df.columns):
            st.map(map_df[["lat", "lon"]].dropna())
            state_counts = (
                map_df.groupby("State_Code", as_index=False)
                .size()
                .rename(columns={"State_Code": "State", "size": "Program Count"})
                .sort_values("Program Count", ascending=False)
            )
            st.dataframe(state_counts, use_container_width=True, hide_index=True)
        else:
            st.info("No coordinate data available for the selected filter.")

    with tab4:
        st.subheader("Peer Cohort Analytics")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Your Match Score", f"{score:.1f} / 100")
        c2.metric("Competitive Standard", "65.0 / 100")
        c3.metric("High-Intensity Benchmark", "80.0 / 100")
        c4.metric("Total Programs in Dataset", f"{len(df_programs):,}")

        fit_counts = {"Safety": 0, "Target": 0, "Reach": 0}
        for _, r in df_programs.iterrows():
            f_stat, _, _ = compute_program_fit(r, score)
            fit_counts[f_stat] += 1

        fit_df = pd.DataFrame(
            {
                "Fit Category": list(fit_counts.keys()),
                "Program Count": list(fit_counts.values()),
            }
        )
        st.markdown("#### Your Program Distribution Across Dataset")
        st.bar_chart(fit_df.set_index("Fit Category"))

        if "State_Code" in df_programs.columns:
            top_states = df_programs["State_Code"].value_counts().head(10)
            st.markdown("#### Top 10 States by Program Volume")
            st.bar_chart(top_states)

    with tab5:
        st.subheader("CV Match Evaluator")
        st.warning(
            "🔒 **Data Privacy Disclaimer:** Uploaded files are held in temporary memory only and deleted when you clear the upload or close your browser tab. CV content is processed by Google Gemini and is subject to Google's data policies. Please remove sensitive personal information before uploading."
        )

        cv_file = st.file_uploader(
            "Upload CV (PDF, DOCX, TXT, or MD)",
            type=["pdf", "docx", "txt", "md"],
            key="t5_cv_uploader",
        )
        target_focus = st.selectbox(
            "Target Clinical Focus",
            [
                "General Acute Care / PGY1",
                "Critical Care / Emergency Medicine",
                "Infectious Diseases / Antimicrobial Stewardship",
                "Ambulatory Care",
                "Health-System Administration & Leadership",
            ],
            key="t5_focus",
        )

        cv_text = extract_uploaded_cv_text(cv_file)
        if cv_text.strip():
            focus_keywords = {
                "General Acute Care / PGY1": [
                    "appe",
                    "pharmacokinetics",
                    "interdisciplinary",
                    "code blue",
                    "research",
                    "poster",
                    "preceptor",
                    "teaching",
                    "discharge",
                ],
                "Critical Care / Emergency Medicine": [
                    "icu",
                    "critical care",
                    "emergency",
                    "vasopressor",
                    "sepsis",
                    "acls",
                    "bls",
                    "trauma",
                    "sedation",
                ],
                "Infectious Diseases / Antimicrobial Stewardship": [
                    "stewardship",
                    "antimicrobial",
                    "microbiology",
                    "culture",
                    "vancomycin",
                    "infectious",
                    "id",
                    "empiric",
                ],
                "Ambulatory Care": [
                    "ambulatory",
                    "chronic",
                    "diabetes",
                    "hypertension",
                    "anticoagulation",
                    "collaborative",
                    "mtm",
                    "clinic",
                ],
                "Health-System Administration & Leadership": [
                    "leadership",
                    "formulary",
                    "quality",
                    "committee",
                    "budget",
                    "operations",
                    "workflow",
                    "policy",
                    "management",
                ],
            }
            keywords = focus_keywords.get(target_focus, [])
            lower_cv = cv_text.lower()
            matched = [kw for kw in keywords if kw in lower_cv]
            missing = [kw for kw in keywords if kw not in lower_cv]
            coverage_pct = (len(matched) / len(keywords) * 100.0) if keywords else 0.0

            m1, m2 = st.columns(2)
            m1.metric("Keyword Alignment", f"{coverage_pct:.0f}%")
            m2.metric("Extracted Character Count", f"{len(cv_text):,}")

            st.write("**Matched Focus Keywords:**", ", ".join(matched) if matched else "None detected")
            st.write("**Potential Keyword Gaps:**", ", ".join(missing) if missing else "Strong coverage")
        else:
            st.info("Upload a CV above to run keyword and alignment checks.")

    with tab6:
        st.subheader("Program Interview Hub")
        prep_bank = {
            "Tell me about yourself and why you want to pursue a residency.": (
                "Connect your foundational pharmacy training, a concrete clinical or leadership moment, "
                "and why structured post-graduate training bridges your current skills to independent practice."
            ),
            "Describe a clinical intervention or patient care challenge you handled on APPE.": (
                "Use STAR (Situation, Task, Action, Result): state the drug therapy problem, how you evaluated "
                "evidence/guidelines, how you communicated with the team, and the patient outcome."
            ),
            "Tell me about a time you experienced conflict or received tough feedback.": (
                "Own your role without defensiveness, describe the adjustment you made, and show how it "
                "improved team communication or patient care."
            ),
            "What questions do you have for our residency team?": (
                "Ask specific questions about rotation flexibility, longitudinal research/project mentorship, "
                "resident wellness, and how recent residents transitioned into PGY2 or clinical roles."
            ),
        }
        selected_q = st.selectbox(
            "Select an Interview Question", list(prep_bank.keys()), key="t6_q"
        )
        st.markdown(f"**Suggested Framework:** {prep_bank[selected_q]}")
        user_draft_ans = st.text_area(
            "Draft Your Response",
            placeholder="Outline your key points, metrics, and takeaways...",
            height=140,
            key="t6_ans",
        )
        if user_draft_ans.strip():
            word_count = len(user_draft_ans.split())
            st.caption(f"Draft length: {word_count} words (aim for roughly 120–220 words for a 60–90 second answer).")

    with tab7:
        st.subheader("Advanced LOI Generator")
        loi_program = st.text_input("Target Program Name", key="t7_prog")
        loi_rpd_or_track = st.text_input(
            "Program Track / Clinical Interest (e.g., PGY1 Acute Care)", key="t7_track"
        )
        loi_highlight = st.text_area(
            "Specific Program Detail or Rotation That Drew You In",
            height=90,
            key="t7_highlight",
        )

        if st.button("Generate Letter of Intent Draft", key="t7_gen"):
            prog_label = loi_program.strip() or "[Target Program Name]"
            track_label = loi_rpd_or_track.strip() or "PGY1 Pharmacy Residency"
            highlight_label = (
                loi_highlight.strip()
                or "your commitment to evidence-based multidisciplinary care and resident mentorship"
            )

            loi_text = (
                f"Dear Residency Selection Committee,\n\n"
                f"Please accept this letter as an expression of my strong interest in the {track_label} "
                f"program at {prog_label}. As a PharmD candidate at {user_pharm_school} with a current "
                f"GPA of {gpa:.2f} and an RPD-validated match readiness score of {score:.1f}/100, I am seeking "
                f"a rigorous training environment that builds clinical autonomy, scholarly rigor, and collaborative "
                f"practice.\n\n"
                f"Across pharmacy school, my experiences in leadership ({leadership}), research "
                f"({'active involvement' if research == 'Yes' else 'clinical project and evidence review'}), "
                f"poster presentations ({poster_level}), community service ({community_service}), and practice "
                f"experience ({work_experience}) have prepared me to contribute immediately as a dedicated resident.\n\n"
                f"{prog_label} stands out to me because of {highlight_label}. I welcome the opportunity to discuss "
                f"how my background and work ethic align with your program's mission.\n\n"
                f"Sincerely,\n"
                f"[Your Name], PharmD Candidate"
            )
            st.text_area("Generated LOI Draft", value=loi_text, height=320, key="t7_out")

    with tab8:
        st.subheader("LOR Strategy & Guide")
        st.markdown(
            """
        ### Securing a "Highly Recommend" Evaluation
        * **Ask early:** Request letters at least 4–6 weeks before PhORCAS deadlines, ideally right after a strong APPE rotation or project milestone.
        * **Confirm enthusiasm:** Ask directly if the preceptor feels they can write a *strong* or *highly recommend* letter—never settle for a lukewarm commitment.
        * **Provide a packet:** Share your CV, letter of intent draft, program list, and 3–4 specific wins or interventions you completed under their supervision.
        * **Balance your writers:** Pair clinical APPE preceptors who observed your patient workups with a research, longitudinal, or leadership mentor who speaks to follow-through and reliability.
        """
        )
