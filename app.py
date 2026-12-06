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
        "WI": [43.7844, -88.7879], "WY": [43.0759, -107.2903]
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


df_programs = load_data()

if "saved_list" not in st.session_state:
    st.session_state.saved_list = []

st.title("Pharmacy Residency Match Analyzer")
st.caption(
    "Clinical Program Match & Strategic Evaluation Engine (ASHP Network)"
)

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
    "Binghamton
