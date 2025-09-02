import streamlit as st
import pickle
import difflib
import base64

st.set_page_config(page_title="Music Recommender", layout="wide", initial_sidebar_state="collapsed")

hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}
header {visibility: hidden;}
footer {visibility: hidden;}
.stApp > header {display: none;}
.stApp > div:first-child {display: none;}
.css-1d391kg {display: none;}
.css-18e3th9 {padding-top: 0rem;}
.block-container {padding-top: 0rem;}
</style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

def set_background_image():
    with open("laser-light-show-bright-led-600nw-2458347641.webp", "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode()
    
    background_style = f"""
    <style>
    .stApp {{
        background-image: url(data:image/webp;base64,{encoded_string});
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    .main-content {{
        background-color: rgba(0, 0, 0, 0.7);
        padding: 2rem;
        border-radius: 10px;
        margin: 2rem auto;
        max-width: 800px;
    }}
    .stTextInput > div > div > input {{
        background-color: rgba(255, 255, 255, 0.9);
        color: black;
    }}
    .recommendation-item {{
        background-color: rgba(255, 255, 255, 0.1);
        padding: 0.5rem;
        margin: 0.2rem 0;
        border-radius: 5px;
        color: white;
    }}
    </style>
    """
    st.markdown(background_style, unsafe_allow_html=True)

@st.cache_data
def load_data():
    with open('dataset.pkl', 'rb') as f:
        dataset = pickle.load(f)
    with open('similarity.pkl', 'rb') as f:
        similarity = pickle.load(f)
    with open('vectorizer.pkl', 'rb') as f:
        vectorizer = pickle.load(f)
    return dataset, similarity, vectorizer

set_background_image()
dataset, similarity, vectorizer = load_data()

st.markdown('<div class="main-content">', unsafe_allow_html=True)
st.markdown("<h1 style='text-align: center; color: white;'>🎵 Music Recommendation System</h1>", unsafe_allow_html=True)

user_input = st.text_input("Enter your favorite song name:", placeholder="Type a song name here...")

if user_input:
    list_of_songs = dataset['song'].tolist()
    find_closest_match = difflib.get_close_matches(user_input, list_of_songs)
    
    if find_closest_match:
        close_match = find_closest_match[0]
        st.markdown(f"<p style='color: white;'>🎯 <strong>Closest match:</strong> {close_match}</p>", unsafe_allow_html=True)
        
        song_index = dataset[dataset['song'] == close_match].index[0]
        similarity_list = list(enumerate(similarity[song_index]))
        sorted_items = sorted(similarity_list, key=lambda x: x[1], reverse=True)
        
        st.markdown("<h3 style='color: white;'>🎶 Top 30 Recommended Songs:</h3>", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        for i, item in enumerate(sorted_items[:30], 1):
            index = item[0]
            song_from_index = dataset[dataset.index == index]['song'].values[0]
            
            if i % 2 == 1:
                with col1:
                    st.markdown(f'<div class="recommendation-item">{i}. {song_from_index}</div>', unsafe_allow_html=True)
            else:
                with col2:
                    st.markdown(f'<div class="recommendation-item">{i}. {song_from_index}</div>', unsafe_allow_html=True)
    else:
        st.markdown("<p style='color: red;'>❌ No matching song found. Please try a different song name.</p>", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)