import streamlit as st
from generator import generate_response

# --- PAGE SETTINGS ---
st.set_page_config(page_title="AI-ML-DL Showcase", page_icon="🤖", layout="centered")

# --- CUSTOM CSS ---
# --- CUSTOM CSS ---
st.markdown("""
<style>
.stApp { 
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364); /* tech gradient background */
    color:#FFFFFF; 
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
}

/* Headings */
h1 { 
    font-size: 3.5rem; 
    font-weight: 800; 
    margin-bottom: 0; 
    color: #FFFFFF; /* white heading */
    text-shadow: 1px 1px 2px #00FFFF; /* subtle neon effect */
}
h2 { 
    font-size: 2rem; 
    color: #00FFFF; 
    margin: 5px 0; 
    text-shadow: 1px 1px 1px #FFFFFF; 
}
p { 
    font-size: 1.1rem; 
    color: #B0E0E6; /* light blue text */
}

/* Input box */
.stTextInput input { 
    background-color: #1B1B1B; 
    color: #FFFFFF; 
    border-radius: 8px; 
    padding: 8px; 
    font-size: 1rem; 
    border: 1px solid #00FFFF;
}
.stTextInput input::placeholder { 
    color: #7FDBFF; 
    opacity:1; 
}

/* Buttons */
div.stButton > button { 
    background-color: ##FFB6C1; 
    color: #FFFFFF; 
    border-radius: 8px; 
    height: 45px; 
    width: 100%; 
    font-size: 1rem; 
    font-weight: 600; 
    cursor: pointer; 
    transition: 0.3s; 
    border: none;
          
}
div.stButton > button:hover { 
    background-color: #FF69B4; 
}

/* AI response card */
.ai-card { 
    background-color: #1C1C1C; 
    border-radius: 12px; 
    padding: 20px; 
    margin: 15px 0; 
    box-shadow: 0 4px 12px rgba(0,255,255,0.3); /* tech neon glow */
    color: #FFFFFF; 
    font-size: 1rem; 
    line-height: 1.5; 
}
.ai-card h3 { 
    color: #00FFFF; 
    margin-bottom: 10px; 
}

/* Footer */
footer { 
    visibility: hidden; 
}
</style>
""", unsafe_allow_html=True)

# --- HEADINGS ---
st.markdown("<h1 style='text-align: center; color: #FFE4E1;'>MiliMind 🤖</h1>", unsafe_allow_html=True)
st.markdown("<h2 style='text-align: center; color: #00FFFF;'>🤖 AI | ML | DL Learning Showcase</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #7FDBFF;'>Your mini AI buddy that explains concepts with clarity and fun 🎯</p>", unsafe_allow_html=True)

# --- INPUT & MODE SELECTION ---
user_input = st.text_input("💬 Enter your AI/ML/DL topic or question:")
mode = st.radio("Select output type:", ["Text", "Audio", "Meme for Fun"])

# --- BUTTONS ---

col1, spacer, col2 = st.columns([4, 21, 4])

with col1:
    generate_btn = st.button("🚀 Shot", key="generate", use_container_width=True)

with col2:
    clear_btn = st.button("❌ Clear", key="clear", use_container_width=True)



# --- SESSION STATE ---
if "result" not in st.session_state:
    st.session_state.result = None
if "mode" not in st.session_state:
    st.session_state.mode = "Text"

# --- HANDLE GENERATE ---
if generate_btn and user_input.strip():
    response = generate_response(user_input, mode)  # dict with keys text/audio/meme
    
    # Store only the relevant value in session_state.result
    if mode == "Text":
        st.session_state.result = response.get("Text", "No text available")
    elif mode == "Audio":
        st.session_state.result = response.get("Audio")  # file path string
    elif mode == "Meme for Fun":
        st.session_state.result = response.get("Meme for Fun")   # URL string
    
    # Keep current mode for display
    st.session_state.mode = mode

# --- HANDLE CLEAR ---
if clear_btn:
    st.session_state.result = None
    st.session_state.mode = "Text"

# --- DISPLAY AI RESPONSE ---
if st.session_state.result:
    current_mode = st.session_state.mode

    if current_mode == "Text":
        text_html = st.session_state.result.replace("\n", "<br>")
        st.markdown(f"""
        <div class="ai-card">
            <h3>📜 AI Response:</h3>
            <p>{text_html}</p>
        </div>
        """, unsafe_allow_html=True)

    elif current_mode == "Audio":
        
        st.audio(st.session_state.result, format="audio/mp3")

    elif current_mode == "Meme for Fun":
        meme_url = st.session_state.result or "https://www.google.com/search?q=popular+meme&tbm=isch"
        st.markdown(f"""
        <div class="ai-card">
            <h3>😂 Meme for Fun:</h3>
            <p>Click to view a fun meme: <a href="{meme_url}" target="_blank">Open Meme</a></p>
        </div>
        """, unsafe_allow_html=True)
# --- FOOTER ---
st.markdown("<p style='text-align:center; font-size: 30px; color:#008B8B;'>Made with ❤️ by Mili</p>", unsafe_allow_html=True)