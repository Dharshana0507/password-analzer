import streamlit as st
from model import predict_password, extract_features

st.set_page_config(page_title="Password Analyzer", layout="wide")

# -----------------------------
# Attractive Modern Styling
# -----------------------------
st.markdown("""
    <style>
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            background-attachment: fixed;
        }
        .main-title {
            font-size: 48px !important;
            font-weight: 800 !important;
            background: linear-gradient(45deg, #FFD700, #FFA500, #FF6347);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-align: center;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            margin-bottom: 20px !important;
        }
        .subtitle {
            font-size: 20px;
            color: #ffffff;
            text-align: center;
            font-weight: 300;
            margin-bottom: 40px;
        }
        .input-box {
            background: rgba(255,255,255,0.95);
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255,255,255,0.2);
            max-width: 500px;
            margin: 0 auto;
        }
        .result-container {
            background: rgba(255,255,255,0.95);
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255,255,255,0.2);
            margin-top: 20px;
        }
        .strength-badge {
            font-size: 28px;
            font-weight: bold;
            padding: 15px 30px;
            border-radius: 50px;
            text-align: center;
            margin: 10px 0;
            box-shadow: 0 10px 20px rgba(0,0,0,0.2);
        }
        .weak { background: linear-gradient(45deg, #ff4757, #ff6b7a); color: white; }
        .medium { background: linear-gradient(45deg, #ffa502, #ff6347); color: white; }
        .strong { background: linear-gradient(45deg, #2ed573, #1abc9c); color: white; }
        .analyze-btn {
            background: linear-gradient(45deg, #667eea, #764ba2) !important;
            color: white !important;
            border: none !important;
            border-radius: 50px !important;
            padding: 15px 40px !important;
            font-size: 18px !important;
            font-weight: bold !important;
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4) !important;
            transition: all 0.3s ease !important;
        }
        .analyze-btn:hover {
            transform: translateY(-3px) !important;
            box-shadow: 0 15px 40px rgba(102, 126, 234, 0.6) !important;
        }
        .feature-item {
            background: rgba(255,255,255,0.7);
            padding: 10px 20px;
            border-radius: 15px;
            margin: 5px 0;
            font-size: 16px;
        }
        .recommendations {
            background: rgba(255,255,255,0.9);
            padding: 20px;
            border-radius: 15px;
            margin-top: 20px;
            border-left: 5px solid #667eea;
        }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🔐 Password Analyzer AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Advanced security analysis powered by Machine Learning</div>', unsafe_allow_html=True)

st.markdown('<div class="input-box">', unsafe_allow_html=True)
st.markdown("### Enter your password to analyze:")
password = st.text_input("🔑 Password", type="password", label_visibility="collapsed", help="Type your password here (don't worry, it's not stored!)")
st.markdown('</div>', unsafe_allow_html=True)

if st.button("🚀 Analyze Password", key="analyze", help="Click to get instant security analysis"):

    if password:
        strength, crack_time = predict_password(password)
        features = extract_features(password)

        strength_class = {"Weak": "weak", "Medium": "medium", "Strong": "strong"}[strength]

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown(f'<div class="result-container">', unsafe_allow_html=True)
            st.markdown(f'<div class="strength-badge {strength_class}">{"🟢" if strength=="Strong" else "🟡" if strength=="Medium" else "🔴"} {strength}</div>', unsafe_allow_html=True)
            
            progress = 20 if strength == "Weak" else 50 if strength == "Medium" else 90
            st.progress(progress / 100, text=f"Security Score: {progress}%")
            
            st.markdown(f'<div style="font-size:24px; font-weight:bold; color:#333; margin:20px 0;">⏱️ {crack_time:,} seconds to crack</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="result-container">', unsafe_allow_html=True)
            st.markdown("### 📊 Feature Breakdown")
            st.markdown(f'<div class="feature-item">📏 Length: <strong>{features[0]}</strong></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="feature-item">🔠 Uppercase: <strong>{features[1]}</strong></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="feature-item">🔡 Lowercase: <strong>{features[2]}</strong></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="feature-item">🔢 Digits: <strong>{features[3]}</strong></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="feature-item">🔣 Special: <strong>{features[4]}</strong></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="feature-item">📈 Entropy: <strong>{round(features[5],2)}</strong></div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        # Recommendations
        st.markdown('<div class="recommendations">', unsafe_allow_html=True)
        if strength == "Weak":
            st.markdown("### 💡 Quick Tips to Improve")
            st.markdown("- 📏 Use 12+ characters")
            st.markdown("- 🔠 Mix uppercase & lowercase")
            st.markdown("- 🔢 Add numbers & symbols")
            st.markdown("- 🚫 Avoid common words like 'password123'")
        else:
            st.markdown("✅ Great password! You're well protected.")
        st.markdown('</div>', unsafe_allow_html=True)

    else:
        st.error("❌ Please enter a password to analyze!")
