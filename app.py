import streamlit as st
import pickle
import pandas as pd
from PIL import Image
import base64
import time
from datetime import datetime
import numpy as np
import os
import requests
from languages import get_text, get_language_options

# Function to encode images to base64
def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# Initialize session state for language
if 'language' not in st.session_state:
    st.session_state.language = 'en'

global test
test = 'negetive'


# Base64 encoded images
LEAF_ICON = "data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA1MTIgNTEyIj48cGF0aCBmaWxsPSIjNENBRjUwIiBkPSJNNDgwIDEyOGMwIDEyMC04MCAyNDAtMTYwIDMyMHMtMTYwIDY0LTMyMCA2NEMwIDMyMCA2NCAxNjAgMTkyIDgwczIyNCAwIDI4OCA0NHoiLz48L3N2Zz4="
PLANT_ICON = "data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA1MTIgNTEyIj48cGF0aCBmaWxsPSIjNENBRjUwIiBkPSJNNjQgOTZINDQ4VjQxNkg2NFY5NloiLz48cGF0aCBmaWxsPSIjODFDNzg0IiBkPSJNMTI4IDE2MEgzODRWMzUySDEyOFYxNjBaIi8+PC9zdmc+"



# Theme configurations
THEMES = {
    "Green Forest": {
        "primary": "#2e7d32",
        "secondary": "#4caf50",
        "background": "#e8f5e9",
        "text": "#1b5e20"
    },
    "Ocean Blue": {
        "primary": "#1565c0",
        "secondary": "#42a5f5",
        "background": "#e3f2fd",
        "text": "#0d47a1"
    },
    "Sunset Orange": {
        "primary": "#d84315",
        "secondary": "#ff7043",
        "background": "#fff3e0",
        "text": "#bf360c"
    },
    "Purple Dream": {
        "primary": "#6a1b9a",
        "secondary": "#ab47bc",
        "background": "#f3e5f5",
        "text": "#4a148c"
    }
}

def apply_theme(theme_name):
    theme = THEMES[theme_name]
    background_style = theme['background']
    st.markdown(f"""
        <style>
        * {{ font-family: 'Poppins', sans-serif; }}
        .main {{ padding: 2rem; animation: fadeIn 1s ease-in; }}
        .stApp {{ background: {background_style} !important; }}
        .sidebar .sidebar-content {{ background: rgba(255, 255, 255, 0.95); }}
        .title {{ color: {theme['primary']}; text-align: center; font-size: 2.5rem; font-weight: 700; margin-bottom: 2rem; }}
        .card {{ background: rgba(255, 255, 255, 0.97); border-radius: 15px; box-shadow: 0 4px 8px rgba(100,100,100,0.07); margin-bottom: 1rem; transition: transform 0.2s; }}
        .card:hover {{ transform: translateY(-4px); box-shadow: 0 6px 16px rgba(76,175,80,0.12); }}
        </style>
    """, unsafe_allow_html=True)

# Page Configuration
st.set_page_config(
    page_title="Sustainable Agriculture Predictor",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced CSS with more animations
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main {
        padding: 2rem;
        animation: fadeIn 1s ease-in;
    }
    
    .title {
        background: linear-gradient(45deg, #2e7d32, #1b5e20);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 2rem;
        animation: slideDown 1s ease-out;
        position: relative;
    }
    
    .title::after {
        content: '';
        position: absolute;
        bottom: -10px;
        left: 50%;
        transform: translateX(-50%);
        width: 100px;
        height: 3px;
        background: linear-gradient(90deg, transparent, #2e7d32, transparent);
        animation: shimmer 2s infinite;
    }
    
    .subtitle {
        color: #1b5e20;
        text-align: center;
        font-size: 1.5rem;
        margin-bottom: 2rem;
        animation: fadeIn 1.5s ease-in;
    }
    
    .card {
        background: rgba(241, 248, 233, 0.9);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
        border: 1px solid rgba(76, 175, 80, 0.1);
        position: relative;
        overflow: hidden;
    }
    
    .card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(
            90deg,
            transparent,
            rgba(255, 255, 255, 0.2),
            transparent
        );
        transition: 0.5s;
    }
    
    .card:hover::before {
        left: 100%;
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 15px rgba(0, 0, 0, 0.2);
        border-color: rgba(76, 175, 80, 0.3);
    }
    
    .feature-card {
        background: linear-gradient(135deg, #4CAF50, #2E7D32);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .feature-card::after {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 60%);
        transform: rotate(45deg);
        animation: shimmerRotate 10s infinite linear;
    }
    
    .feature-card:hover {
        transform: scale(1.02) translateY(-3px);
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
    }
    
    .contact-form {
        max-width: 600px;
        margin: 0 auto;
        padding: 2rem;
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        position: relative;
        overflow: hidden;
    }
    
    .contact-form::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 5px;
        background: linear-gradient(90deg, #4CAF50, #2E7D32);
    }
    
    .stButton > button {
        background: linear-gradient(45deg, #2e7d32, #1b5e20);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }
    
    .stButton > button::after {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.2) 0%, transparent 60%);
        transform: rotate(45deg);
        transition: 0.5s;
    }
    
    .stButton > button:hover::after {
        transform: rotate(225deg);
    }
    
    .success-msg {
        padding: 1rem;
        background: #E8F5E9;
        border-left: 4px solid #2E7D32;
        border-radius: 4px;
        margin: 1rem 0;
        animation: slideIn 0.5s ease-out;
        position: relative;
        overflow: hidden;
    }
    
    .success-msg::after {
        content: '✓';
        position: absolute;
        right: 1rem;
        top: 50%;
        transform: translateY(-50%);
        font-size: 1.5rem;
        color: #2E7D32;
        animation: scaleIn 0.5s ease-out;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes slideDown {
        from { transform: translateY(-20px); opacity: 0; }
        to { transform: translateY(0); opacity: 1; }
    }
    
    @keyframes slideIn {
        from { transform: translateX(-20px); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    
    @keyframes shimmer {
        0% { transform: translateX(-50%) scaleX(0.5); opacity: 0; }
        50% { transform: translateX(-50%) scaleX(1); opacity: 1; }
        100% { transform: translateX(-50%) scaleX(0.5); opacity: 0; }
    }
    
    @keyframes shimmerRotate {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    
    @keyframes scaleIn {
        from { transform: translateY(-50%) scale(0); }
        to { transform: translateY(-50%) scale(1); }
    }
    
    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
        100% { transform: translateY(0px); }
    }
    
    .floating-icon {
        animation: float 3s ease-in-out infinite;
    }
    
    /* Enhanced Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #1b5e20 0%, #2e7d32 100%);
        position: relative;
        overflow: hidden;
    }
    
    .css-1d391kg::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: url('data:image/svg+xml;base64,${LEAF_ICON}') no-repeat center center;
        opacity: 0.1;
        animation: float 6s ease-in-out infinite;
    }
    
    .css-1d391kg .stRadio > label {
        color: white !important;
        position: relative;
        z-index: 1;
    }
    
    /* Input field styling */
    .stTextInput > div > div {
        border-radius: 10px;
        border: 1px solid rgba(76, 175, 80, 0.2);
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div:focus-within {
        border-color: #4CAF50;
        box-shadow: 0 0 0 2px rgba(76, 175, 80, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# Loading animation
def loading_animation():
    with st.spinner('Loading...'):
        time.sleep(1)


# ai assistant
def assistant():
    lang = st.session_state.language
    # Apply any pending input BEFORE rendering the widget so the text box updates
    if "pending_assistant_input" in st.session_state:
        st.session_state["assistant_input"] = st.session_state["pending_assistant_input"]
        del st.session_state["pending_assistant_input"]
    # Ensure chat history exists
    if "history" not in st.session_state:
        st.session_state["history"] = []
    
    # Render the text input field; its value comes from st.session_state["assistant_input"]
    user_input = st.text_input(get_text('ask_question', lang), key="assistant_input")
    # Only write back to session if something changed after user input
    if user_input != st.session_state.get("assistant_input", ""):
        st.session_state["assistant_input"] = user_input
    
    # Check for phrase input
    if "phrase_input" in st.session_state and st.session_state.phrase_input:
        user_input = st.session_state.phrase_input
        st.session_state.phrase_input = ""  # Clear after use

    # List of agriculture-related keywords (English and Kannada)
    AGRI_KEYWORDS = [
        "crop", "plant", "seed", "seedling", "germination", "sapling", "plantation", "transplanting", "plant density", "crop variety", "hybrid seeds", "genetically modified", "biofortification",
        "farming", "organic farming", "precision farming", "sustainable farming", "mixed farming", "mono-cropping", "crop rotation", "intercropping", "contour farming", "tillage", "no-till farming", "mulching", "cover cropping",
        "soil", "soil health", "soil testing", "soil fertility", "soil erosion", "soil structure", "soil pH", "salinity", "compost", "manure", "vermicompost", "biochar", "green manure", "irrigation", "drip irrigation", "sprinkler system", "canal irrigation", "rainwater harvesting", "waterlogging", "water table",
        "pest", "insect", "mite", "weed", "fungus", "bacteria", "viral disease", "crop disease", "blight", "rust", "wilt", "fungicide", "pesticide", "insecticide", "bio-pesticide", "pest management", "IPM",
        "fertilizer", "biofertilizer", "NPK", "micronutrients", "macronutrients", "urea", "potash", "phosphate", "foliar spray", "fertigation", "nutrient deficiency",
        "tractor", "plough", "harvester", "seed drill", "thresher", "agri-drone", "farm machinery", "automated irrigation", "sensor", "IoT in farming", "remote sensing", "agri app", "weather sensor", "soil sensor",
        "harvest", "harvesting", "crop yield", "storage", "cold storage", "warehouse", "supply chain", "post-harvest loss", "transportation", "grading", "packaging", "value addition",
        "farmer", "farm income", "subsidy", "crop insurance", "MSP", "market price", "mandi", "agri-loan", "kisan credit", "eNAM", "agri-policy", "farm bill",
        "livestock", "poultry", "dairy", "goat farming", "cattle", "buffalo", "fodder", "grazing", "animal feed", "veterinary", "milking", "silage",
        "horticulture", "floriculture", "sericulture", "apiculture", "aquaculture", "agroforestry", "greenhouse", "polyhouse", "nursery", "plant tissue culture", "hydroponics", "aeroponics",
        "ಬೆಳೆ", "ಸಸ್ಯ", "ಬೀಜ", "ಮೊಳಕೆ", "ಅಂಕುರಣ", "ಸಸಿ", "ತೋಟ", "ನೆಡುವಿಕೆ", "ಸಸ್ಯ ಸಾಂದ್ರತೆ", "ಬೆಳೆ ವಿಧ", "ಸಂಕರ ಬೀಜ", "ಜೆನೆಟಿಕ್", "ಜೈವಿಕ ಶಕ್ತಿ",
        "ಕೃಷಿ", "ಸಾವಯವ ಕೃಷಿ", "ನಿಖರ ಕೃಷಿ", "ಸುಸ್ಥಿರ ಕೃಷಿ", "ಮಿಶ್ರ ಕೃಷಿ", "ಏಕ ಬೆಳೆ", "ಬೆಳೆ ತಿರುಗಾಟ", "ಮಿಶ್ರ ಬೆಳೆ", "ಆಕಾರ ಕೃಷಿ", "ಉಳುವಿಕೆ", "ಶೂನ್ಯ ಉಳುವಿಕೆ", "ಮಲ್ಚಿಂಗ್", "ಕವರ್ ಬೆಳೆ",
        "ಮಣ್ಣು", "ಮಣ್ಣಿನ ಆರೋಗ್ಯ", "ಮಣ್ಣಿನ ಪರೀಕ್ಷೆ", "ಮಣ್ಣಿನ ಫಲವತ್ತತೆ", "ಮಣ್ಣಿನ ಸವಕಳಿ", "ಮಣ್ಣಿನ ರಚನೆ", "ಮಣ್ಣಿನ ಪಿಎಚ್", "ಉಪ್ಪು", "ಕಾಂಪೋಸ್ಟ್", "ಗೊಬ್ಬರ", "ವರ್ಮಿಕಾಂಪೋಸ್ಟ್", "ಬಯೋಚಾರ್", "ಹಸಿರು ಗೊಬ್ಬರ", "ನೀರಾವರಿ", "ಡ್ರಿಪ್ ನೀರಾವರಿ", "ಸ್ಪ್ರಿಂಕ್ಲರ್", "ಕಾಲುವೆ ನೀರಾವರಿ", "ಮಳೆ ನೀರು", "ನೀರು ತುಂಬುವಿಕೆ", "ನೀರಿನ ಮಟ್ಟ",
        "ಕೀಟ", "ಪ್ರಾಣಿ", "ಅಣು", "ಕಳೆ", "ಶಿಲೀಂಧ್ರ", "ಬ್ಯಾಕ್ಟೀರಿಯಾ", "ವೈರಸ್ ರೋಗ", "ಬೆಳೆ ರೋಗ", "ಬ್ಲೈಟ್", "ತುಕ್ಕು", "ಶುಷ್ಕತೆ", "ಶಿಲೀಂಧ್ರನಾಶಕ", "ಕೀಟನಾಶಕ", "ಇನ್ಸೆಕ್ಟಿಸೈಡ್", "ಜೈವಿಕ ಕೀಟನಾಶಕ", "ಕೀಟ ನಿರ್ವಹಣೆ", "ಐಪಿಎಂ",
        "ಗೊಬ್ಬರ", "ಜೈವಿಕ ಗೊಬ್ಬರ", "ಎನ್ಪಿಕೆ", "ಸೂಕ್ಷ್ಮ ಪೋಷಕಾಂಶ", "ಸ್ಥೂಲ ಪೋಷಕಾಂಶ", "ಯೂರಿಯಾ", "ಪೊಟ್ಯಾಸ್", "ಫಾಸ್ಫೇಟ್", "ಎಲೆ ಸಿಂಪಡಿಸುವಿಕೆ", "ಗೊಬ್ಬರ ನೀರಾವರಿ", "ಪೋಷಕಾಂಶ ಕೊರತೆ",
        "ಟ್ರ್ಯಾಕ್ಟರ್", "ಗಾಡಿ", "ಕೊಯ್ಯುವ ಯಂತ್ರ", "ಬೀಜ ಡ್ರಿಲ್", "ಕಣಜ", "ಕೃಷಿ ಡ್ರೋನ್", "ಕೃಷಿ ಯಂತ್ರ", "ಸ್ವಯಂಚಾಲಿತ ನೀರಾವರಿ", "ಸಂವೇದಕ", "ಕೃಷಿಯಲ್ಲಿ ಐಒಟಿ", "ದೂರ ಸಂವೇದನೆ", "ಕೃಷಿ ಅಪ್ಲಿಕೇಶನ್", "ಹವಾಮಾನ ಸಂವೇದಕ", "ಮಣ್ಣಿನ ಸಂವೇದಕ",
        "ಕೊಯ್ಲು", "ಕೊಯ್ಯುವಿಕೆ", "ಬೆಳೆ ಇಳುವರಿ", "ಸಂಗ್ರಹ", "ಶೀತ ಸಂಗ್ರಹ", "ಗೋದಾಮು", "ಸರಬರಾಜು ಸರಪಳಿ", "ಕೊಯ್ಲಿನ ನಂತರ ನಷ್ಟ", "ಸಾರಿಗೆ", "ಶ್ರೇಣೀಕರಣ", "ಪ್ಯಾಕೇಜಿಂಗ್", "ಮೌಲ್ಯ ಸೇರ್ಪಡೆ",
        "ರೈತ", "ಕೃಷಿ ಆದಾಯ", "ಸಬ್ಸಿಡಿ", "ಬೆಳೆ ವಿಮೆ", "ಎಂಎಸ್ಪಿ", "ಮಾರುಕಟ್ಟೆ ಬೆಲೆ", "ಮಂಡಿ", "ಕೃಷಿ ಸಾಲ", "ಕಿಸಾನ್ ಕ್ರೆಡಿಟ್", "ಇನಾಮ್", "ಕೃಷಿ ನೀತಿ", "ಕೃಷಿ ಬಿಲ್",
        "ಪಶುಸಂಗೋಪನೆ", "ಕೋಳಿ ಸಾಕಾಣಿಕೆ", "ಹಾಲು", "ಆಡು ಸಾಕಾಣಿಕೆ", "ಜಾನುವಾರು", "ಎಮ್ಮೆ", "ಪಶು ಆಹಾರ", "ಮೇಯಿಸುವಿಕೆ", "ಪ್ರಾಣಿ ಆಹಾರ", "ಪಶುವೈದ್ಯ", "ಹಾಲು ಕರೆಯುವಿಕೆ", "ಸಿಲೇಜ್",
        "ಹಾರ್ಟಿಕಲ್ಚರ್", "ಫ್ಲೋರಿಕಲ್ಚರ್", "ಸೆರಿಕಲ್ಚರ್", "ಅಪಿಕಲ್ಚರ್", "ಅಕ್ವಾಕಲ್ಚರ್", "ಅಗ್ರೋಫಾರೆಸ್ಟ್ರಿ", "ಗ್ರೀನ್ಹೌಸ್", "ಪಾಲಿಹೌಸ್", "ನರ್ಸರಿ", "ಸಸ್ಯ ಅಂಗಾಂಶ ಸಂಸ್ಕೃತಿ", "ಹೈಡ್ರೋಪೋನಿಕ್ಸ್", "ಏರೋಪೋನಿಕ್ಸ್"
    ]

    def is_agriculture_related(text):
        text = text.lower()
        return any(word in text for word in AGRI_KEYWORDS)

    # Quick Kannada Agriculture Phrases
    st.markdown("### 🚀 ತ್ವರಿತ ಪ್ರಶ್ನೆಗಳು (Quick Questions)")
    quick_phrases = [
        "ಮಣ್ಣಿನ ಫಲವತ್ತತೆ ಹೇಗೆ ಸುಧಾರಿಸಬಹುದು?",
        "ನೀರಾವರಿ ವಿಧಾನಗಳು ಯಾವುವು?",
        "ಕೀಟ ನಿಯಂತ್ರಣ ಹೇಗೆ ಮಾಡಬೇಕು?",
        "ಉತ್ತಮ ಬೆಳೆಗಳು ಯಾವುವು?",
        "ಗೊಬ್ಬರ ಬಳಕೆ ಹೇಗೆ?",
        "ಹವಾಮಾನ ಪ್ರಭಾವ ಏನು?"
    ]
    
    phrase_cols = st.columns(3)
    for i, phrase in enumerate(quick_phrases):
        with phrase_cols[i % 3]:
            if st.button(phrase, key=f"phrase_{i}", help="Click to use this question"):
                st.session_state["pending_assistant_input"] = phrase
                # NO rerun here

    # Collapsible Kannada Keyboard
    with st.expander("⌨️ ಕನ್ನಡ ಕೀಬೋರ್ಡ್ (Kannada Keyboard)", expanded=False):
        # Ensure main input is initialized
        if "assistant_input" not in st.session_state:
            st.session_state["assistant_input"] = ""
        
        # Compact Kannada keyboard layout
        kannada_keys = [
            ['ಅ', 'ಆ', 'ಇ', 'ಈ', 'ಉ', 'ಊ', 'ಋ', 'ಎ', 'ಏ', 'ಐ', 'ಒ', 'ಓ', 'ಔ'],
            ['ಕ', 'ಖ', 'ಗ', 'ಘ', 'ಙ', 'ಚ', 'ಛ', 'ಜ', 'ಝ', 'ಞ', 'ಟ', 'ಠ', 'ಡ'],
            ['ಢ', 'ಣ', 'ತ', 'ಥ', 'ದ', 'ಧ', 'ನ', 'ಪ', 'ಫ', 'ಬ', 'ಭ', 'ಮ', 'ಯ'],
            ['ರ', 'ಲ', 'ವ', 'ಶ', 'ಷ', 'ಸ', 'హ', 'ಳ', 'ೞ', 'ಱ', 'ಎಂ', 'ಎಃ'],
            ['್', 'ಾ', 'ಿ', 'ೀ', 'ು', 'ೂ', 'ೃ', 'ೆ', 'ೇ', 'ೈ', 'ೊ', 'ೋ', 'ೌ'],
            ['೧', '೨', '೩', '೪', '೫', '೬', '೭', '೮', '೯', '೦', ' ', '⌫', 'Enter']
        ]
        
        # Display compact keyboard (instant mode)
        for row in kannada_keys:
            cols = st.columns(len(row))
            for i, key in enumerate(row):
                with cols[i]:
                    if key == '⌫':
                        if st.button("⌫", key=f"key_{key}", help="Backspace"):
                            text = st.session_state.get("assistant_input", "")
                            if text:
                                st.session_state["pending_assistant_input"] = text[:-1]
                    elif key == 'Enter':
                        if st.button("↵", key=f"key_{key}", help="Enter"):
                            pass
                    elif key == ' ':
                        if st.button("Space", key=f"key_{key}", help="Space"):
                            text = st.session_state.get("assistant_input", "")
                            if not text.endswith(" "):
                                st.session_state["pending_assistant_input"] = text + " "
                    else:
                        if st.button(key, key=f"key_{key}", help=f"Add {key}"):
                            text = st.session_state.get("assistant_input", "")
                            st.session_state["pending_assistant_input"] = text + key
        
        # Optional clear button for the main input
        clr_col, _ = st.columns([1, 3])
        with clr_col:
            if st.button("Clear", key="clear_keyboard"):
                st.session_state["pending_assistant_input"] = ""

    # --- Handle pending_assistant_input rerun logic safely at the END ---
    # Removed obsolete rerun/state mutation block

    # Clear chat button
    if st.button("🗑️ Clear Chat", key="clear_chat"):
        st.session_state.history = []
        st.session_state.keyboard_input = ""
        st.rerun()

    # Process input only from text input or "Use This Text" button
    if user_input:
        if is_agriculture_related(user_input):
            # Add user input
            st.session_state.history.append(("You", user_input))
            # Get multilingual response
            response = get_agriculture_response(user_input, lang)
            st.session_state.history.append(("AgriBot", response))
        else:
            response = get_text('agriculture_only', lang)
            st.session_state.history.append(("AgriBot", response))

    # Display history (limit to last 10 for performance)
    if st.session_state.history:
        recent = st.session_state.history[-10:]
        for speaker, msg in recent:
            if speaker == "You":
                st.markdown(f"**👤 {speaker}**: {msg}")
            else:
                st.markdown(f"**🤖 {speaker}**: {msg}")
    else:
        st.info("💬 Start a conversation by asking about agriculture!")


# Home Page with enhanced features

def home():
    lang = st.session_state.language
    st.markdown(f"<h1 class='title'>{get_text('app_title', lang)}</h1>", unsafe_allow_html=True)
    st.markdown(f"<p class='subtitle'>{get_text('app_subtitle', lang)}</p>", unsafe_allow_html=True)
    
    # Animated statistics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            f"""
            <div class='feature-card'>
                <h3>{get_text('prediction_accuracy', lang)}</h3>
                <p>{get_text('prediction_accuracy_desc', lang)}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col2:
        st.markdown(
            f"""
            <div class='feature-card'>
                <h3>{get_text('farmers_helped', lang)}</h3>
                <p>{get_text('farmers_helped_desc', lang)}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col3:
        st.markdown(
            f"""
            <div class='feature-card'>
                <h3>{get_text('sustainable_practices', lang)}</h3>
                <p>{get_text('sustainable_practices_desc', lang)}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    # Add buttons inline on Home (Agricultural Tips left, Contact slightly right)
    col_left, spacer, col_right = st.columns([1, 0.3, 1])
    with col_left:
        if st.button(get_text('agricultural_tips', lang), key="home_agri_tips"):
            agricultural_tips()
    with col_right:
        if st.button(get_text('contact', lang), key="home_contact"):
            contact()
    
    # Main content
   
   
   
# Enhanced Model Prediction Page
def model_prediction():
    lang = st.session_state.language
    
    # Apply full page background
    apply_page_background()
    
    st.subheader(f"🌱 {get_text('crop_recommender_title', lang)}")
    
    # Soil parameters
    st.markdown("### 🌍 Soil Parameters")
    N = st.number_input(get_text('nitrogen', lang), 1,150) 
    P = st.number_input(get_text('phosphorus', lang), 5,150)
    K = st.number_input(get_text('potassium', lang), 0,200)
    ph = st.number_input(get_text('ph', lang), 0.0,7.0)
    
    # Environmental conditions
    st.markdown("### 🌤️ Environmental Conditions")
    temp = st.number_input(get_text('temperature', lang),0.0,60.0)
    humidity = st.number_input(get_text('humidity', lang), 10.0,100.0)
    rainfall = st.number_input(get_text('rainfall', lang),0.0,300.0)
    
    # Additional notes
    st.markdown("### 📝 Additional Notes (Optional)")
    additional_notes = st.text_area(
        "Add any additional information about your soil, climate, or farming conditions that might help with crop recommendation:",
        placeholder="e.g., Soil type: clay, Previous crops: rice, wheat, Special conditions: organic farming, etc.",
        height=100
    )

    loaded_model = pickle.load(open('model.pkl', 'rb'))

    feature_list = [N, P, K, temp, humidity, ph, rainfall]
    single_pred = np.array(feature_list).reshape(1,-1)

    if st.button(get_text('predict_button', lang)):
        prediction = loaded_model.predict(single_pred)
        st.write(f"**🌱 Recommended Crop:** {prediction.item().title()} {get_text('prediction_result', lang)}")
        
        # Display additional notes if provided
        if additional_notes:
            st.markdown("### 📝 Your Additional Notes:")
            st.info(additional_notes)

# Enhanced Agricultural Tips Page
def agricultural_tips():
    lang = st.session_state.language
    
    # Apply full page background
    apply_page_background()
    
    st.markdown(f"<h2 class='title'>{get_text('tips_title', lang)}</h2>", unsafe_allow_html=True)
    
    tips = [
        {
            "title": get_text('crop_rotation_title', lang),
            "content": get_text('crop_rotation_desc', lang),
            "icon": "🌱"
        },
        {
            "title": get_text('water_conservation_title', lang),
            "content": get_text('water_conservation_desc', lang),
            "icon": "💧"
        },
        {
            "title": get_text('pest_control_title', lang),
            "content": get_text('pest_control_desc', lang),
            "icon": "🐞"
        },
        {
            "title": get_text('soil_health_title', lang),
            "content": get_text('soil_health_desc', lang),
            "icon": "🌍"
        }
    ]
    
    for tip in tips:
        st.markdown(
            f"""
            <div class='feature-card'>
                <h3>{tip['icon']} {tip['title']}</h3>
                <p>{tip['content']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

# Enhanced Contact Page
def contact():
    lang = st.session_state.language
    st.markdown(f"<h2 class='title'>{get_text('contact_title', lang)}</h2>", unsafe_allow_html=True)
    
    st.markdown("""
        <style>
            .contact-container {
                max-width: 800px;
                margin: 0 auto;
                padding: 2rem;
            }
            .contact-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 2rem;
                margin-bottom: 2rem;
            }
            .contact-info {
                background: rgba(255, 255, 255, 0.95);
                padding: 1.5rem;
                border-radius: 15px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            }
            .contact-item {
                display: flex;
                align-items: center;
                margin-bottom: 1rem;
                padding: 0.5rem;
                border-radius: 8px;
                transition: all 0.3s ease;
            }
            .contact-item:hover {
                background: rgba(76, 175, 80, 0.1);
            }
            .contact-icon {
                font-size: 1.5rem;
                margin-right: 1rem;
                color: #2e7d32;
            }
            .social-links {
                display: flex;
                gap: 1rem;
                margin-top: 1rem;
            }
            .social-link {
                font-size: 1.5rem;
                color: #2e7d32;
                text-decoration: none;
                transition: all 0.3s ease;
            }
            .social-link:hover {
                transform: translateY(-3px);
                color: #1b5e20;
            }
        </style>
        <div class="contact-container">
            <div class="contact-grid">
                <div class="contact-info">
                    <h3>{get_text('get_in_touch', lang)}</h3>
                    <div class="contact-item">
                        <div class="contact-icon">👨‍💻</div>
                        <div>
                            <strong>{get_text('developer', lang)}</strong><br>
                            Mega Byte Minds
                        </div>
                    </div>
                    <div class="contact-item">
                        <div class="contact-icon">🏢</div>
                        <div>
                            <strong>{get_text('organization', lang)}</strong><br>
                            Mega Byte Minds Solutions
                        </div>
                    </div>
                    <div class="contact-item">
                        <div class="contact-icon">📧</div>
                        <div>
                            <strong>{get_text('email', lang)}</strong><br>
                            megabyteminds@gmail.com
                        </div>
                    </div>
                    <div class="contact-item">
                        <div class="contact-icon">🌐</div>
                        <div>
                            <strong>{get_text('website', lang)}</strong><br>
                            www.megabyteminds.com
                        </div>
                    </div>
                    <div class="social-links">
                        <a href="https://github.com/Darshan-hosur" class="social-link">Github</a>
                        <a href="https://www.linkedin.com/in/darshan-hosur-b642a2353?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app">Linkedin</a>
                        <a href="https://x.com/HosurDarshan" class="social-link">Twiter</a>
                    </div>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

def weather():
    lang = st.session_state.language
    
    # Apply full page background
    apply_page_background()
    
    # 🔑 Insert your OpenWeatherMap API key here
    API_KEY = "d205ac5eb45aab4018694fff2f428a95"  
    BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

    
    city = st.text_input(get_text('enter_city', lang), "Bengaluru")

    if st.button(get_text('get_weather', lang)):
        if city:
            params = {
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            }
            response = requests.get(BASE_URL, params=params)

            if response.status_code == 200:
                data = response.json()
                weather = data["weather"][0]["description"].title()
                temp = data["main"]["temp"]
                humidity = data["main"]["humidity"]
                wind_speed = data["wind"]["speed"]

                st.subheader(f"{get_text('weather_in', lang)} {city.title()}")
                st.metric(get_text('temperature_label', lang), f"{temp} °C")
                st.write(f"{get_text('condition', lang)}: {weather}")
                st.write(f"{get_text('humidity_label', lang)}: {humidity}%")
                st.write(f"{get_text('wind_speed', lang)}: {wind_speed} m/s")
            else:
                st.error(get_text('city_not_found', lang))
        else:
            st.warning(get_text('enter_city_warning', lang))





def schemes_and_subsidies():
    lang = st.session_state.language
    apply_page_background()
    st.markdown("<h2 class='title'>" + get_text('schemes', lang) + "</h2>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class='card'>
            <h3>{central}</h3>
            <ul>
                <li><a href='https://www.pmkisan.gov.in/' target='_blank'>PM-KISAN Direct Income Support</a></li>
                <li><a href='https://www.myscheme.gov.in/schemes/pmfby' target='_blank'>PMFBY Crop Insurance</a></li>
                <li><a href='https://www.enam.gov.in/web/' target='_blank'>e-NAM National Agriculture Market</a></li>
                <li><a href='https://ncdc.in/' target='_blank'>NCDC Cooperative Support</a></li>
            </ul>
        </div>
        <div class='card'>
            <h3>{loans}</h3>
            <ul>
                <li><a href='https://www.nabard.org/content1.aspx?id=23&catid=23&mid=530' target='_blank'>NABARD Refinance Schemes</a></li>
                <li><a href='https://sbi.bank.in/web/agri-rural/agriculture-banking/crop-loan' target='_blank'>SBI Kisan Credit Card</a></li>
            </ul>
        </div>
        <div class='card'>
            <h3>{how}</h3>
            <ol>
                <li>{s1}</li>
                <li>{s2}</li>
                <li>{s3}</li>
                <li>{s4}</li>
            </ol>
        </div>
        """.format(
            central=get_text('schemes_central_programs', lang),
            loans=get_text('schemes_loans_credit', lang),
            how=get_text('schemes_how_to_apply', lang),
            s1=get_text('schemes_how_to_apply_steps', lang)[0] if isinstance(get_text('schemes_how_to_apply_steps', lang), list) else "",
            s2=get_text('schemes_how_to_apply_steps', lang)[1] if isinstance(get_text('schemes_how_to_apply_steps', lang), list) else "",
            s3=get_text('schemes_how_to_apply_steps', lang)[2] if isinstance(get_text('schemes_how_to_apply_steps', lang), list) else "",
            s4=get_text('schemes_how_to_apply_steps', lang)[3] if isinstance(get_text('schemes_how_to_apply_steps', lang), list) else "",
        ),
        unsafe_allow_html=True,
    )

    with st.expander(get_text('schemes_subscribe', lang)):
        name = st.text_input(get_text('common_name', lang))
        phone = st.text_input(get_text('common_phone', lang))
        district = st.text_input(get_text('common_district_state', lang))
        if st.button(get_text('common_save', lang)):
            st.success(get_text('schemes_saved', lang))


def expense_profit_calculator():
    lang = st.session_state.language
    apply_page_background()
    st.markdown("<h2 class='title'>" + get_text('calculator', lang) + "</h2>", unsafe_allow_html=True)

    st.markdown("### " + get_text('calc_enter_costs', lang))
    col1, col2 = st.columns(2)
    with col1:
        seed_cost = st.number_input(get_text('calc_seed_cost', lang), min_value=0.0, value=0.0, step=100.0)
        fertilizer_cost = st.number_input(get_text('calc_fertilizer_cost', lang), min_value=0.0, value=0.0, step=100.0)
        pesticide_cost = st.number_input(get_text('calc_pesticide_cost', lang), min_value=0.0, value=0.0, step=100.0)
    with col2:
        labor_cost = st.number_input(get_text('calc_labor_cost', lang), min_value=0.0, value=0.0, step=100.0)
        irrigation_cost = st.number_input(get_text('calc_irrigation_cost', lang), min_value=0.0, value=0.0, step=100.0)
        other_cost = st.number_input(get_text('calc_other_cost', lang), min_value=0.0, value=0.0, step=100.0)

    st.markdown("### " + get_text('calc_yield_price', lang))
    c1, c2, c3 = st.columns(3)
    with c1:
        crop_name = st.text_input(get_text('calc_crop_name', lang), value="")
    with c2:
        expected_yield_quintal = st.number_input(get_text('calc_expected_yield', lang), min_value=0.0, value=10.0, step=0.5)
    with c3:
        selling_price_per_quintal = st.number_input(get_text('calc_selling_price', lang), min_value=0.0, value=2000.0, step=50.0)

    if st.button(get_text('calc_calculate', lang)):
        total_cost = seed_cost + fertilizer_cost + pesticide_cost + labor_cost + irrigation_cost + other_cost
        revenue = expected_yield_quintal * selling_price_per_quintal
        profit = revenue - total_cost
        margin = (profit / revenue * 100.0) if revenue > 0 else 0.0

        st.markdown(
            """
            <div class='feature-card'>
                <h3>{results}</h3>
            </div>
            """.format(results=get_text('calc_results', lang)),
            unsafe_allow_html=True,
        )
        st.metric(get_text('calc_total_cost', lang), f"{total_cost:,.0f}")
        st.metric(get_text('calc_revenue', lang), f"{revenue:,.0f}")
        st.metric(get_text('calc_profit', lang), f"{profit:,.0f}")
        st.metric(get_text('calc_margin', lang), f"{margin:.1f}")

        if crop_name:
            st.info(get_text('calc_estimated_for', lang).format(crop=crop_name, profit=f"{profit:,.0f}"))


def precision_farming_dashboard():
    lang = st.session_state.language
    apply_page_background()
    st.markdown("<h2 class='title'>" + get_text('precision_title', lang) + "</h2>", unsafe_allow_html=True)
    st.markdown(get_text('precision_desc', lang))

    # Image selection: gallery or upload
    gallery_files = []
    try:
        gallery_files = [f for f in os.listdir("image") if f.lower().endswith((".jpg", ".jpeg", ".png"))]
    except Exception:
        gallery_files = []

    col_top1, col_top2 = st.columns([2, 1])
    with col_top1:
        selected_gallery = st.selectbox("Select satellite image from gallery", ["--"] + gallery_files)
    with col_top2:
        uploaded = st.file_uploader("Or upload image", type=["jpg", "jpeg", "png"])

    colA, colB, colC = st.columns(3)
    with colA:
        field_size = st.number_input(get_text('precision_field_size', lang), min_value=0.1, value=1.0, step=0.1)
    with colB:
        grid_cells = st.slider(get_text('precision_grid', lang), min_value=5, max_value=30, value=10, step=1)
    with colC:
        generate = st.button(get_text('precision_generate', lang))

    import numpy as np
    import plotly.express as px

    def load_image_to_array():
        from PIL import Image as PILImage
        if uploaded is not None:
            img = PILImage.open(uploaded).convert("RGB")
            return np.asarray(img)
        if selected_gallery != "--":
            path = os.path.join("image", selected_gallery)
            img = PILImage.open(path).convert("RGB")
            return np.asarray(img)
        return None

    if generate:
        img_arr = load_image_to_array()
        if img_arr is None:
            st.warning("Please select or upload a satellite image.")
            return

        # Show the source image
        st.image(img_arr, caption="Selected Satellite Image", use_column_width=True)

        # Compute simple vegetation proxies from RGB
        arr = img_arr.astype(np.float32) / 255.0
        r = arr[:, :, 0]
        g = arr[:, :, 1]
        b = arr[:, :, 2]

        # Vegetation vigor proxy (G - R), normalized to [0,1]
        vigor = (g - r)
        vigor_norm = (vigor - vigor.min()) / (vigor.ptp() + 1e-6)

        # Heuristics per-pixel
        water_need_px = 1.0 - vigor_norm                 # low vigor => more water
        nutrient_need_px = 1.0 - np.clip(g, 0, 1)        # low green => more nutrients
        pest_risk_px = np.clip(r - g, 0, 1)              # red dominance => potential stress

        # Aggregate to grid
        h, w = vigor_norm.shape
        gy = np.linspace(0, h, grid_cells + 1, dtype=int)
        gx = np.linspace(0, w, grid_cells + 1, dtype=int)
        water = np.zeros((grid_cells, grid_cells), dtype=np.float32)
        nutrients = np.zeros_like(water)
        pest = np.zeros_like(water)
        for i in range(grid_cells):
            for j in range(grid_cells):
                block = (slice(gy[i], gy[i+1]), slice(gx[j], gx[j+1]))
                water[i, j] = float(water_need_px[block].mean())
                nutrients[i, j] = float(nutrient_need_px[block].mean())
                pest[i, j] = float(pest_risk_px[block].mean())

        layer = st.radio(get_text('precision_layers', lang), [
            get_text('precision_layer_water', lang),
            get_text('precision_layer_nutrients', lang),
            get_text('precision_layer_pest', lang),
        ], index=0)

        if layer == get_text('precision_layer_water', lang):
            data = water
            colorscale = 'Blues'
        elif layer == get_text('precision_layer_nutrients', lang):
            data = nutrients
            colorscale = 'Greens'
        else:
            data = pest
            colorscale = 'Reds'

        fig = px.imshow(data, color_continuous_scale=colorscale, origin='lower')
        fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), coloraxis_showscale=True)
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### " + get_text('precision_recommendations', lang))
        st.write("- " + get_text('precision_tip_water', lang))
        st.write("- " + get_text('precision_tip_nutrients', lang))
        st.write("- " + get_text('precision_tip_pest', lang))

def market_prices_page():
    lang = st.session_state.language
    
    # Apply full page background
    apply_page_background()
    
    import random
    crop_prices = {
        "Bangalore": {
            "Rice": (2800, 4300),  # Approximate price range for 2024
            "Wheat": (2400, 3800),
            "Maize": (2000, 3300),
            "Cotton": (3800, 5300),
            "Tomato": (1500, 2800),
            "Onion": (2200, 4400),
        },
        "Mumbai": {
            "Rice": (3000, 4600),
            "Wheat": (2500, 4000),
            "Maize": (2000, 3400),
            "Cotton": (3500, 5200),
            "Tomato": (1300, 2900),
            "Onion": (2000, 4200),
        },
        "Delhi": {
            "Rice": (3200, 5100),
            "Wheat": (2700, 4200),
            "Maize": (2100, 3600),
            "Cotton": (3500, 5200),
            "Tomato": (1600, 3100),
            "Onion": (2300, 4700),
        },
        "Chennai": {
            "Rice": (2500, 4000),
            "Wheat": (2300, 3700),
            "Maize": (2000, 3400),
            "Cotton": (3400, 5100),
            "Tomato": (1200, 2500),
            "Onion": (2000, 3800),
        },
        "Kolkata": {
            "Rice": (2800, 4300),
            "Wheat": (2600, 4100),
            "Maize": (1900, 3200),
            "Cotton": (3400, 5100),
            "Tomato": (1400, 2700),
            "Onion": (2100, 4400),
        },
        "Hyderabad": {
            "Rice": (2900, 4500),
            "Wheat": (2400, 3800),
            "Maize": (2000, 3300),
            "Cotton": (3600, 5300),
            "Tomato": (1400, 2800),
            "Onion": (2200, 4400),
        },
        "Ahmedabad": {
            "Rice": (2600, 4200),
            "Wheat": (2300, 3700),
            "Maize": (1900, 3300),
            "Cotton": (3400, 5000),
            "Tomato": (1300, 2500),
            "Onion": (2000, 4200),
        },
        "Lucknow": {
            "Rice": (3000, 4600),
            "Wheat": (2400, 3900),
            "Maize": (2000, 3400),
            "Cotton": (3400, 5100),
            "Tomato": (1500, 2700),
            "Onion": (2100, 4500),
        },
        "Pune": {
            "Rice": (2800, 4300),
            "Wheat": (2300, 3700),
            "Maize": (2000, 3200),
            "Cotton": (3500, 5200),
            "Tomato": (1300, 2600),
            "Onion": (2000, 4200),
        },
        "Jaipur": {
            "Rice": (3000, 4700),
            "Wheat": (2500, 4100),
            "Maize": (2000, 3300),
            "Cotton": (3500, 5300),
            "Tomato": (1400, 2700),
            "Onion": (2100, 4400),
        },
    }

    st.title(get_text('market_prices_title', lang))

    # Select city and crop from dropdowns
    city = st.selectbox(get_text('select_city', lang), list(crop_prices.keys()))
    crop = st.selectbox(get_text('select_crop', lang), list(crop_prices[city].keys()))



    def generate_price(min_price, max_price):
        return round(random.uniform(min_price, max_price), 2)

    # Function to generate random price between min and max
    if st.button(get_text('get_price', lang)):
        min_price, max_price = crop_prices[city][crop]
        price = generate_price(min_price, max_price)
        st.write(f"{get_text('price_for', lang)} {crop} {get_text('in', lang)} {city}: ₹{price} {get_text('per_quintal', lang)}")


def descussion():
    lang = st.session_state.language
    CSV_FILE = "discussion.csv"
    admin_log = 'negetive'

# Load the discussion posts from the CSV file
    def load_posts():
        if os.path.exists(CSV_FILE):
            return pd.read_csv(CSV_FILE)
        else:
            return pd.DataFrame(columns=["User", "Message"])

    # Save a new post to the CSV file
    def save_post(user, message):
        user = user.lower()
        message = message.lower()
        df = load_posts()
        new_post = pd.DataFrame([{"User": user, "Message": message}])
        df = pd.concat([df, new_post], ignore_index=True)
        df.to_csv(CSV_FILE, index=False)

        
        messages = [
        'what can i grow now',
        'my ph is 7.0',
        'how to test soil',
        'what is crop rotation',
        'how to increase yield',
        'how to treat leaf spots',
        'which crop needs less water',
        'how to store grains',
        'what is the mandi price of onion',
        'how to get subsidy',
        'my crop is not growing well',
        'suggest winter crops',
        'what is best time to sow paddy',
        'can i use cow dung as fertilizer',
        'how to contact local officer',
        'how to control weeds',
        'suggest crops for sandy soil',
        'what is organic farming',
        'what is NPK',
        'how to compost at home',
        'can i grow vegetables in pots',
        'how many days to grow tomato',
        'how to prevent crop diseases',
        'what is mulching',
        'which crop grows fast',
        'how to increase soil fertility',
        'suggest summer crops',
        'how to detect plant disease',
        'how to use neem oil',
        'what is green manure'
        ]

        response = [
        'please share your location and soil pH',
        'best crops are wheat, barley, and cabbage',
        'use a soil testing kit or visit nearby agri lab',
        'growing different crops in sequence to maintain soil health',
        'use quality seeds, proper irrigation, and balanced fertilizer',
        'use copper-based fungicide and remove affected leaves',
        'millets, mustard, and pulses need less water',
        'dry properly and store in airtight containers with neem leaves',
        'onion price is ₹20/kg in your area',
        'visit your agriculture office or apply through PM-KISAN portal',
        'please share crop type, symptoms, and photo if possible',
        'you can grow wheat, peas, carrots, and garlic',
        'June to July is ideal for sowing paddy in most regions',
        'yes, mix with soil and compost before applying',
        'visit krishi seva kendra or call toll-free 1800-180-1551',
        'use mulching, hand removal, or herbicides to control weeds',
        'you can grow groundnut, watermelon, and bajra in sandy soil',
        'organic farming avoids chemicals and uses natural compost and bio-fertilizers',
        'NPK stands for Nitrogen, Phosphorus, and Potassium — key nutrients for plant growth',
        'collect kitchen waste, dry leaves, and cow dung in a compost bin for 45–60 days',
        'yes, use large containers with good drainage and sunlight',
        'tomato takes 60–80 days to mature after transplanting',
        'use crop rotation, resistant seeds, and regular monitoring to prevent diseases',
        'mulching is covering soil with straw or plastic to retain moisture and control weeds',
        'radish, spinach, and fenugreek grow fast — ready in 30–40 days',
        'add compost, rotate crops, and avoid chemical overuse to improve fertility',
        'suggested crops for summer: brinjal, okra, sunflower, and cucumber',
        'upload an image of the affected plant to get disease diagnosis',
        'mix 5 ml neem oil in 1 liter of water and spray weekly on plants',
        'green manure is growing plants like sunhemp to plow back into soil for fertility'
        ]


        for i in range(0,len(messages)):
            if messages[i] == user_input:
                new_post = pd.DataFrame([{"User": 'bot', "Message": response[i]}])
                df = pd.concat([df, new_post], ignore_index=True)
                df.to_csv(CSV_FILE, index=False)

# Delete a specific post by index
    def delete_post(index):
        df = load_posts()
        df = df.drop(index).reset_index(drop=True)
        df.to_csv(CSV_FILE, index=False)
        st.success(get_text('message_deleted', lang))
        st.rerun()

    # Title for the discussion app
    st.title(get_text('discussion_title', lang))

    # Form to add a new message
    st.subheader(get_text('post_message', lang))
    user = st.text_input(get_text('your_name', lang))
    message = st.text_area(get_text('message', lang))

    if st.button(get_text('submit', lang)):
        st.write(message)
        if user and message:
            save_post(user, message)
            st.success(get_text('message_posted', lang))
            st.rerun()
    else:
        st.warning(get_text('enter_name_message', lang))

# Display all the messages
    st.subheader(get_text('discussion_messages', lang))

    df = load_posts()

    if df.empty:
        st.info(get_text('no_messages', lang))
    else:
        for i, row in df.iterrows():
            col1, col2 = st.columns([5, 1])
            with col1:
                st.write(f"**{row['User']}**: {row['Message']}")
            with col2:
                if st.button(get_text('delete', lang), key=f"delete_{i}"):
                    delete_post(i)
                    
                  


    st.markdown(get_text('faq_title', lang))

    # FAQ Data: (You can expand or load from a file/database if needed)
    faqs = [
        {
            "question": get_text('faq_1_q', lang),
            "answer": get_text('faq_1_a', lang)
        },
        {
            "question": get_text('faq_2_q', lang),
            "answer": get_text('faq_2_a', lang)
        },
        {
            "question": get_text('faq_3_q', lang),
            "answer": get_text('faq_3_a', lang)
        },
        {
            "question": get_text('faq_4_q', lang),
            "answer": get_text('faq_4_a', lang)
        },
        {
            "question": get_text('faq_5_q', lang),
            "answer": get_text('faq_5_a', lang)
        }
    ]

# Display each FAQ with expand/collapse
    for faq in faqs:
        with st.expander(faq["question"]):
            st.write(faq["answer"])



def pest_disease_detection():
    lang = st.session_state.language
    
    # Apply full page background
    apply_page_background()
    
    st.markdown(f"<h2 class='title'>🔬 {get_text('pest_disease_title', lang)}</h2>", unsafe_allow_html=True)
    st.markdown(f"<p class='subtitle'>{get_text('pest_disease_subtitle', lang)}</p>", unsafe_allow_html=True)
    
    # Disease and pest database with multilingual support
    def get_disease_database(language):
        if language == 'kn':
            return {
                "ಎಲೆ ಬ್ಲೈಟ್": {
                    "symptoms": ["ಎಲೆಗಳಲ್ಲಿ ಕಂದು ಚುಕ್ಕೆಗಳು", "ಎಲೆ ಅಂಚುಗಳ ಹಳದಿ ಬಣ್ಣ", "ಎಲೆ ಶುಷ್ಕತೆ", "ಕಪ್ಪು ಗಾಯಗಳು"],
                    "causes": "ಶಿಲೀಂಧ್ರ ಸೋಂಕು, ಹೆಚ್ಚಿನ ಆರ್ದ್ರತೆ, ಕೆಟ್ಟ ಗಾಳಿ ಸಂಚಲನೆ",
                    "remedies": [
                        "ಪ್ರಭಾವಿತ ಎಲೆಗಳನ್ನು ತಕ್ಷಣ ತೆಗೆದುಹಾಕಿ",
                        "ತಾಮ್ರ-ಆಧಾರಿತ ಶಿಲೀಂಧ್ರನಾಶಕ ಅನ್ವಯಿಸಿ",
                        "ಸಸ್ಯಗಳ ಸುತ್ತ ಗಾಳಿ ಸಂಚಲನೆಯನ್ನು ಸುಧಾರಿಸಿ",
                        "ಮೇಲಿನಿಂದ ನೀರಾವರಿ ತಪ್ಪಿಸಿ",
                        "ನಿರೋಧಕ ಬೆಳೆ ವಿಧಗಳನ್ನು ಬಳಸಿ"
                    ],
                    "prevention": "ನಿಯಮಿತ ಮೇಲ್ವಿಚಾರಣೆ, ಸರಿಯಾದ ಅಂತರ, ಸಮತೋಲಿತ ಗೊಬ್ಬರ"
                },
                "ಪುಡಿ ಬೂಜು": {
                    "symptoms": ["ಎಲೆಗಳ ಮೇಲೆ ಬಿಳಿ ಪುಡಿ ಲೇಪನ", "ನಿಧಾನ ಬೆಳವಣಿಗೆ", "ಎಲೆ ಸುರುಳಿ", "ಅಕಾಲಿಕ ಎಲೆ ಬೀಳುವಿಕೆ"],
                    "causes": "ಶಿಲೀಂಧ್ರ ಬೀಜಾಣುಗಳು, ಹೆಚ್ಚಿನ ಆರ್ದ್ರತೆ, ಕಡಿಮೆ ಬೆಳಕಿನ ಪರಿಸ್ಥಿತಿಗಳು",
                    "remedies": [
                        "ಗಂಧಕ-ಆಧಾರಿತ ಶಿಲೀಂಧ್ರನಾಶಕ ಅನ್ವಯಿಸಿ",
                        "ಗಾಳಿ ಸಂಚಲನೆಯನ್ನು ಹೆಚ್ಚಿಸಿ",
                        "ಪ್ರಭಾವಿತ ಪ್ರದೇಶಗಳನ್ನು ಕತ್ತರಿಸಿ",
                        "ಬೇಕಿಂಗ್ ಸೋಡಾ ದ್ರಾವಣ ಬಳಸಿ (1 ಟೀ ಚಮಚ ಪ್ರತಿ ಲೀಟರ್ ನೀರಿಗೆ)",
                        "ನೀಮ್ ಎಣ್ಣೆ ಸಿಂಪಡಿಸಿ"
                    ],
                    "prevention": "ಸರಿಯಾದ ಅಂತರ, ಬೆಳಿಗ್ಗೆ ನೀರಾವರಿ, ನಿರೋಧಕ ವಿಧಗಳು"
                },
                "ಬೇರು ಕೊಳೆತ": {
                    "symptoms": ["ಹಳದಿ ಎಲೆಗಳು", "ಸಾಕಷ್ಟು ನೀರಿದ್ದರೂ ಶುಷ್ಕತೆ", "ನಿಧಾನ ಬೆಳವಣಿಗೆ", "ಕಂದು/ಕಪ್ಪು ಬೇರುಗಳು"],
                    "causes": "ಹೆಚ್ಚು ನೀರಾವರಿ, ಕೆಟ್ಟ ಜಲನಿಕಾಸ, ಶಿಲೀಂಧ್ರ ರೋಗಾಣುಗಳು",
                    "remedies": [
                        "ಮಣ್ಣಿನ ಜಲನಿಕಾಸವನ್ನು ಸುಧಾರಿಸಿ",
                        "ನೀರಾವರಿ ಆವರ್ತನೆಯನ್ನು ಕಡಿಮೆ ಮಾಡಿ",
                        "ಮಣ್ಣಿಗೆ ಶಿಲೀಂಧ್ರನಾಶಕ ಅನ್ವಯಿಸಿ",
                        "ಪ್ರಭಾವಿತ ಸಸ್ಯಗಳನ್ನು ತೆಗೆದುಹಾಕಿ",
                        "ಉತ್ತಮ ಜಲನಿಕಾಸದ ಮಣ್ಣಿನ ಮಿಶ್ರಣ ಬಳಸಿ"
                    ],
                    "prevention": "ಸರಿಯಾದ ಜಲನಿಕಾಸ, ಹೆಚ್ಚು ನೀರಾವರಿ ತಪ್ಪಿಸಿ, ಬೆಳೆ ತಿರುಗಾಟ"
                },
                "ಆಫಿಡ್ ಸೋಂಕು": {
                    "symptoms": ["ಸುರುಳಿ ಎಲೆಗಳು", "ಎಲೆಗಳ ಮೇಲೆ ಅಂಟಿಕೊಳ್ಳುವ ಜೇನುತುಪ್ಪ", "ಸಸ್ಯಗಳ ಮೇಲೆ ಇರುವೆಗಳು", "ನಿಧಾನ ಬೆಳವಣಿಗೆ"],
                    "causes": "ಸಸ್ಯ ರಸವನ್ನು ತಿನ್ನುವ ಮೃದು-ದೇಹದ ಕೀಟಗಳು",
                    "remedies": [
                        "ಸಾಬೂನು ನೀರಿನ ದ್ರಾವಣದಿಂದ ಸಿಂಪಡಿಸಿ",
                        "ಲಾಭಕರ ಕೀಟಗಳನ್ನು ಪರಿಚಯಿಸಿ (ಲೇಡಿಬಗ್ಗಳು)",
                        "ನೀಮ್ ಎಣ್ಣೆ ಸಿಂಪಡಿಸಿ",
                        "ಕೀಟನಾಶಕ ಸಾಬೂನು ಬಳಸಿ",
                        "ಹೆಚ್ಚು ಸೋಂಕುಗೊಂಡ ಎಲೆಗಳನ್ನು ತೆಗೆದುಹಾಕಿ"
                    ],
                    "prevention": "ನಿಯಮಿತ ಪರಿಶೀಲನೆ, ಸಹವರ್ತಿ ನೆಡುವಿಕೆ, ನೈಸರ್ಗಿಕ ಶತ್ರುಗಳು"
                },
                "ಸ್ಪೈಡರ್ ಮೈಟ್ಗಳು": {
                    "symptoms": ["ಎಲೆಗಳ ಮೇಲೆ ಸೂಕ್ಷ್ಮ ಜಾಲ", "ಹಳದಿ ಚುಕ್ಕೆಗಳು", "ಎಲೆ ಬೀಳುವಿಕೆ", "ಒಣ ನೋಟ"],
                    "causes": "ಸಸ್ಯ ಕೋಶಗಳನ್ನು ತಿನ್ನುವ ಸಣ್ಣ ಅರಾಕ್ನಿಡ್ಗಳು",
                    "remedies": [
                        "ಸಸ್ಯಗಳ ಸುತ್ತ ಆರ್ದ್ರತೆಯನ್ನು ಹೆಚ್ಚಿಸಿ",
                        "ಮೈಟ್ಗಳನ್ನು ತೆಗೆದುಹಾಕಲು ನೀರಿನಿಂದ ಸಿಂಪಡಿಸಿ",
                        "ಮೈಟಿಸೈಡ್ ಅನ್ವಯಿಸಿ",
                        "ಶತ್ರು ಮೈಟ್ಗಳನ್ನು ಬಳಸಿ",
                        "ಹೆಚ್ಚು ಸೋಂಕುಗೊಂಡ ಸಸ್ಯಗಳನ್ನು ತೆಗೆದುಹಾಕಿ"
                    ],
                    "prevention": "ನಿಯಮಿತ ಮಿಸ್ಟಿಂಗ್, ಜನಸಂದಣಿ ತಪ್ಪಿಸಿ, ಆರ್ದ್ರತೆ ಮೇಲ್ವಿಚಾರಣೆ"
                },
                "ವೈಟ್‌ಫ್ಲೈ ಸೋಂಕು": {
                    "symptoms": ["ಅಡಚಣೆಗೊಳಗಾದಾಗ ಹಾರುವ ಬಿಳಿ ಕೀಟಗಳು", "ಹಳದಿ ಎಲೆಗಳು", "ಅಂಟಿಕೊಳ್ಳುವ ಜೇನುತುಪ್ಪ", "ಕಪ್ಪು ಬೂಜು"],
                    "causes": "ಸಸ್ಯ ರಸವನ್ನು ತಿನ್ನುವ ಸಣ್ಣ ಬಿಳಿ ಕೀಟಗಳು",
                    "remedies": [
                        "ಹಳದಿ ಅಂಟಿಕೊಳ್ಳುವ ಬಲೆಗಳನ್ನು ಬಳಸಿ",
                        "ಕೀಟನಾಶಕ ಸಾಬೂನು ಅನ್ವಯಿಸಿ",
                        "ನೈಸರ್ಗಿಕ ಶತ್ರುಗಳನ್ನು ಪರಿಚಯಿಸಿ",
                        "ನೀಮ್ ಎಣ್ಣೆ ಸಿಂಪಡಿಸಿ",
                        "ಹೆಚ್ಚು ಸೋಂಕುಗೊಂಡ ಎಲೆಗಳನ್ನು ತೆಗೆದುಹಾಕಿ"
                    ],
                    "prevention": "ನಿಯಮಿತ ಮೇಲ್ವಿಚಾರಣೆ, ಸರಿಯಾದ ಅಂತರ, ನೈಸರ್ಗಿಕ ಶತ್ರುಗಳು"
                },
                "ಆರೋಗ್ಯಕರ ಸಸ್ಯ": {
                    "symptoms": ["ಹಸಿರು, ಶಕ್ತಿಯುತ ಎಲೆಗಳು", "ಸಾಮಾನ್ಯ ಬೆಳವಣಿಗೆ ಮಾದರಿ", "ದೃಶ್ಯ ಹಾನಿ ಇಲ್ಲ", "ಬಲವಾದ ಕಾಂಡಗಳು"],
                    "causes": "ಸೂಕ್ತ ಬೆಳವಣಿಗೆಯ ಪರಿಸ್ಥಿತಿಗಳು",
                    "remedies": [
                        "ಪ್ರಸ್ತುತ ಆರೈಕೆ ವ್ಯವಸ್ಥೆಯನ್ನು ಮುಂದುವರಿಸಿ",
                        "ಸರಿಯಾದ ನೀರಾವರಿಯನ್ನು ಕಾಪಾಡಿ",
                        "ನಿಯಮಿತ ಗೊಬ್ಬರ",
                        "ಸಮಸ್ಯೆಗಳ ಆರಂಭಿಕ ಚಿಹ್ನೆಗಳಿಗಾಗಿ ಮೇಲ್ವಿಚಾರಣೆ"
                    ],
                    "prevention": "ಸ್ಥಿರ ಆರೈಕೆ, ಸರಿಯಾದ ಪೋಷಣೆ, ನಿಯಮಿತ ಪರಿಶೀಲನೆ"
                }
            }
        else:  # English
            return {
                "Leaf Blight": {
                    "symptoms": ["Brown spots on leaves", "Yellowing of leaf edges", "Leaf wilting", "Dark lesions"],
                    "causes": "Fungal infection, high humidity, poor air circulation",
                    "remedies": [
                        "Remove affected leaves immediately",
                        "Apply copper-based fungicide",
                        "Improve air circulation around plants",
                        "Avoid overhead watering",
                        "Use resistant crop varieties"
                    ],
                    "prevention": "Regular monitoring, proper spacing, balanced fertilization"
                },
                "Powdery Mildew": {
                    "symptoms": ["White powdery coating on leaves", "Stunted growth", "Leaf curling", "Premature leaf drop"],
                    "causes": "Fungal spores, high humidity, low light conditions",
                    "remedies": [
                        "Apply sulfur-based fungicide",
                        "Increase air circulation",
                        "Prune affected areas",
                        "Use baking soda solution (1 tsp per liter water)",
                        "Apply neem oil spray"
                    ],
                    "prevention": "Proper spacing, morning watering, resistant varieties"
                },
                "Root Rot": {
                    "symptoms": ["Yellowing leaves", "Wilting despite adequate water", "Stunted growth", "Brown/black roots"],
                    "causes": "Overwatering, poor drainage, fungal pathogens",
                    "remedies": [
                        "Improve soil drainage",
                        "Reduce watering frequency",
                        "Apply fungicide to soil",
                        "Remove affected plants",
                        "Use well-draining soil mix"
                    ],
                    "prevention": "Proper drainage, avoid overwatering, crop rotation"
                },
                "Aphid Infestation": {
                    "symptoms": ["Curled leaves", "Sticky honeydew on leaves", "Ants on plants", "Stunted growth"],
                    "causes": "Soft-bodied insects feeding on plant sap",
                    "remedies": [
                        "Spray with soapy water solution",
                        "Introduce beneficial insects (ladybugs)",
                        "Apply neem oil spray",
                        "Use insecticidal soap",
                        "Remove heavily infested leaves"
                    ],
                    "prevention": "Regular inspection, companion planting, natural predators"
                },
                "Spider Mites": {
                    "symptoms": ["Fine webbing on leaves", "Yellow speckling", "Leaf drop", "Dry appearance"],
                    "causes": "Tiny arachnids feeding on plant cells",
                    "remedies": [
                        "Increase humidity around plants",
                        "Spray with water to dislodge mites",
                        "Apply miticide",
                        "Use predatory mites",
                        "Remove heavily infested plants"
                    ],
                    "prevention": "Regular misting, avoid overcrowding, monitor humidity"
                },
                "Whitefly Infestation": {
                    "symptoms": ["White insects flying when disturbed", "Yellowing leaves", "Sticky honeydew", "Sooty mold"],
                    "causes": "Small white insects feeding on plant sap",
                    "remedies": [
                        "Use yellow sticky traps",
                        "Apply insecticidal soap",
                        "Introduce natural predators",
                        "Spray with neem oil",
                        "Remove heavily infested leaves"
                    ],
                    "prevention": "Regular monitoring, proper spacing, natural enemies"
                },
                "Healthy Plant": {
                    "symptoms": ["Green, vibrant leaves", "Normal growth pattern", "No visible damage", "Strong stems"],
                    "causes": "Optimal growing conditions",
                    "remedies": [
                        "Continue current care routine",
                        "Maintain proper watering",
                        "Regular fertilization",
                        "Monitor for early signs of problems"
                    ],
                    "prevention": "Consistent care, proper nutrition, regular inspection"
                }
            }
    
    disease_database = get_disease_database(lang)
    
    # Image upload section
    st.markdown(f"### 📸 {get_text('upload_plant_image_header', lang)}")
    uploaded_file = st.file_uploader(
        get_text('upload_plant_image', lang),
        type=['jpg', 'jpeg', 'png'],
        help=get_text('upload_help', lang)
    )
    
    # Manual symptoms selection
    st.markdown(f"### 🔍 {get_text('manual_symptoms_check', lang)}")
    st.markdown(get_text('manual_check_desc', lang))
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"#### 🌿 {get_text('leaf_symptoms', lang)}")
        leaf_spots = st.checkbox(get_text('leaf_spots', lang))
        yellowing = st.checkbox(get_text('yellowing', lang))
        curling = st.checkbox(get_text('leaf_curling', lang))
        wilting = st.checkbox(get_text('wilting', lang))
        powdery_coating = st.checkbox(get_text('powdery_coating', lang))
        
    with col2:
        st.markdown(f"#### 🐛 {get_text('pest_signs', lang)}")
        insects_visible = st.checkbox(get_text('insects_visible', lang))
        sticky_leaves = st.checkbox(get_text('sticky_leaves', lang))
        webbing = st.checkbox(get_text('webbing', lang))
        holes_in_leaves = st.checkbox(get_text('holes_in_leaves', lang))
        ants_present = st.checkbox(get_text('ants_present', lang))
    
    # Analysis button
    if st.button(get_text('analyze_plant', lang), type="primary"):
        if uploaded_file is not None:
            # Display uploaded image
            image = Image.open(uploaded_file)
            st.image(image, caption=get_text('uploaded_image', lang), use_container_width=True)
            
            # Simple AI-based analysis (simulated)
            import random
            detected_issues = []
            
            # Analyze based on uploaded image (simplified simulation)
            if random.random() > 0.3:  # 70% chance of detecting an issue
                issue = random.choice(list(disease_database.keys())[:-1])  # Exclude "Healthy Plant"
                detected_issues.append(issue)
            else:
                if lang == 'kn':
                    detected_issues.append("ಆರೋಗ್ಯಕರ ಸಸ್ಯ")
                else:
                    detected_issues.append("Healthy Plant")
            
            # Also consider manual symptoms
            symptoms_count = sum([leaf_spots, yellowing, curling, wilting, powdery_coating, 
                                insects_visible, sticky_leaves, webbing, holes_in_leaves, ants_present])
            
            if symptoms_count > 3:
                if lang == 'kn':
                    detected_issues.append(random.choice(["ಎಲೆ ಬ್ಲೈಟ್", "ಪುಡಿ ಬೂಜು", "ಆಫಿಡ್ ಸೋಂಕು"]))
                else:
                    detected_issues.append(random.choice(["Leaf Blight", "Powdery Mildew", "Aphid Infestation"]))
            elif symptoms_count > 0:
                if lang == 'kn':
                    detected_issues.append(random.choice(["ಸ್ಪೈಡರ್ ಮೈಟ್ಗಳು", "ವೈಟ್‌ಫ್ಲೈ ಸೋಂಕು"]))
                else:
                    detected_issues.append(random.choice(["Spider Mites", "Whitefly Infestation"]))
            
            # Display results
            st.markdown(f"### 🔬 {get_text('analysis_results', lang)}")
            
            for issue in detected_issues:
                disease_info = disease_database[issue]
                
                # Create expandable sections for each detected issue
                with st.expander(f"🔍 {issue}", expanded=True):
                    st.markdown(f"**{get_text('symptoms', lang)}:**")
                    for symptom in disease_info["symptoms"]:
                        st.markdown(f"• {symptom}")
                    
                    st.markdown(f"**{get_text('causes', lang)}:** {disease_info['causes']}")
                    
                    st.markdown(f"**{get_text('remedies', lang)}:**")
                    for remedy in disease_info["remedies"]:
                        st.markdown(f"• {remedy}")
                    
                    st.markdown(f"**{get_text('prevention', lang)}:** {disease_info['prevention']}")
            
            # Additional recommendations
            st.markdown(f"### 💡 {get_text('general_recommendations_header', lang)}")
            st.info(get_text('general_recommendations', lang))
            
        else:
            st.warning(get_text('upload_image_warning', lang))
    
    # Quick reference section
    st.markdown(f"### 📚 {get_text('quick_reference_guide', lang)}")
    
    # Create tabs for different categories
    tab1, tab2, tab3 = st.tabs([get_text('common_diseases', lang), get_text('common_pests', lang), get_text('prevention_tips', lang)])
    
    with tab1:
        st.markdown(f"#### 🦠 {get_text('common_plant_diseases', lang)}")
        if lang == 'kn':
            disease_list = ["ಎಲೆ ಬ್ಲೈಟ್", "ಪುಡಿ ಬೂಜು", "ಬೇರು ಕೊಳೆತ"]
        else:
            disease_list = ["Leaf Blight", "Powdery Mildew", "Root Rot"]
        for disease in disease_list:
            with st.expander(disease):
                info = disease_database[disease]
                st.markdown(f"**{get_text('symptoms_label', lang)}:** {', '.join(info['symptoms'][:2])}...")
                st.markdown(f"**{get_text('quick_fix', lang)}:** {info['remedies'][0]}")
    
    with tab2:
        st.markdown(f"#### 🐛 {get_text('common_plant_pests', lang)}")
        if lang == 'kn':
            pest_list = ["ಆಫಿಡ್ ಸೋಂಕು", "ಸ್ಪೈಡರ್ ಮೈಟ್ಗಳು", "ವೈಟ್‌ಫ್ಲೈ ಸೋಂಕು"]
        else:
            pest_list = ["Aphid Infestation", "Spider Mites", "Whitefly Infestation"]
        for pest in pest_list:
            with st.expander(pest):
                info = disease_database[pest]
                st.markdown(f"**{get_text('symptoms_label', lang)}:** {', '.join(info['symptoms'][:2])}...")
                st.markdown(f"**{get_text('quick_fix', lang)}:** {info['remedies'][0]}")
    
    with tab3:
        st.markdown(f"#### 🛡️ {get_text('prevention_tips', lang)}")
        prevention_tips = [
            get_text('prevention_tip_1', lang),
            get_text('prevention_tip_2', lang),
            get_text('prevention_tip_3', lang),
            get_text('prevention_tip_4', lang),
            get_text('prevention_tip_5', lang),
            get_text('prevention_tip_6', lang),
            get_text('prevention_tip_7', lang),
            get_text('prevention_tip_8', lang)
        ]
        for tip in prevention_tips:
            st.markdown(f"• {tip}")

def navigation():
    lang = st.session_state.language
    # Restore sidebar language and theme selectors
    language_options = get_language_options()
    selected_language = st.sidebar.selectbox(get_text('choose_language', lang), list(language_options.keys()),
                                             index=list(language_options.values()).index(st.session_state.language))
    if language_options[selected_language] != st.session_state.language:
        st.session_state.language = language_options[selected_language]
        # st.experimental_rerun()
        # return
    # Theme selection
    if 'current_theme' not in st.session_state:
        st.session_state['current_theme'] = list(THEMES.keys())[0]
    selected_theme = st.sidebar.selectbox(get_text('choose_theme', lang), list(THEMES.keys()),
                                          index=list(THEMES.keys()).index(st.session_state['current_theme']))
    if selected_theme != st.session_state['current_theme']:
        st.session_state['current_theme'] = selected_theme
        # st.experimental_rerun()
        # return
    apply_theme(st.session_state['current_theme'])  # Always apply theme
    
    menu_items = {
        get_text('home', st.session_state.language): home,
        get_text('crop_recommender', st.session_state.language): model_prediction,
        get_text('pest_disease', st.session_state.language): pest_disease_detection,
        get_text('weather', st.session_state.language): weather,
        get_text('market_prices', st.session_state.language): market_prices_page,
        get_text('ai_assistant', st.session_state.language): assistant,
        get_text('discussion', st.session_state.language): descussion,
        get_text('precision', st.session_state.language): precision_farming_dashboard,
        get_text('schemes', st.session_state.language): schemes_and_subsidies,
        get_text('calculator', st.session_state.language): expense_profit_calculator
    }
    st.sidebar.markdown(f"<h2 style='margin-bottom:0'>{get_text('app_title', st.session_state.language)}</h2>", unsafe_allow_html=True)
    selected = st.sidebar.radio(get_text('navigation', st.session_state.language), list(menu_items.keys()), key="sidebar_nav")
    # Call selected page
    menu_items[selected]()

def apply_page_background():
    st.markdown("""
        <style>
        .stApp {
            background: #e8f5e9 !important;
        }
        .main .block-container {
            background: rgba(255, 255, 255, 0.97);
            border-radius: 15px;
            padding: 2rem;
            margin: 1rem;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
        }
        .stSidebar {
            background: #f4f4f9 !important;
        }
        </style>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    navigation()
        
    
