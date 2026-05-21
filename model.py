import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.runnables import RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

# 1. Quick Page Setup
st.set_page_config(page_title="Story Teller", page_icon="🎬", layout="centered")

load_dotenv()

# 2. YOUR EXACT LOGIC (Wrapped in a cache function so it only loads once)
@st.cache_resource
def init_chain():
    prompt1 = PromptTemplate(
        template='Generate the movie-style dramatic description of {sentence} but brief and wording should be easy and heart touching.',
        input_variables=['sentence']
    )

    prompt2 = PromptTemplate(
        template='Transform the {description} entirely into sequence of emojis. Respond only with emojis.',
        input_variables=['description']
    )

    model = ChatGroq(
        api_key=os.getenv('GROQ_API_KEY'),
        model='llama-3.1-8b-instant'
    )

    parser = StrOutputParser()

    description_chain = prompt1 | model | parser
    emojis_chain = prompt2 | model | parser

    # Your original RunnableParallel chain
    return RunnableParallel({
        'description' : description_chain ,
        'emojis' : description_chain | emojis_chain
    })

chain = init_chain()

# --- STYLING EXTRA (Makes the output look amazing) ---
st.markdown("""
    <style>
    .typing-title { font-size: 2.2rem; font-weight: 800; text-align: center; margin-bottom: 20px; }
    .script-box { background: rgba(255, 75, 75, 0.08); border-left: 4px solid #FF4B4B; padding: 20px; border-radius: 8px; margin-bottom: 20px; }
    .emoji-box { background: rgba(0, 200, 100, 0.08); border-left: 4px solid #00C864; padding: 20px; border-radius: 8px; text-align: center; }
    .giant-emoji { font-size: 2.5rem; letter-spacing: 6px; margin: 10px 0; }
    </style>
""", unsafe_allow_html=True)


# --- 3. ACCESSIBLE UI LAYOUT ---
st.markdown("<div class='typing-title'>🎬 Emoji Story Teller</div>", unsafe_allow_html=True)

# Main input box right at the top
user_input = st.text_input("👇 Type your scenario here and hit Enter:", placeholder="e.g., I missed my alarm and my phone is dead.")

if user_input:
    with st.spinner("🎬 Generating scene..."):
        try:
            # Invoking your chain with the user input
            result = chain.invoke(user_input)
            
            st.write("---")
            
            # Interesting Output Generation Visuals
            st.markdown(
                f"""
                <div class="script-box">
                    <b style="color: #FF4B4B; font-size: 0.9rem; letter-spacing: 1px;">THE HOLLYWOOD SCRIPT</b>
                    <p style="font-size: 1.1rem; margin-top: 8px; font-style: italic;">"{result.get('description')}"</p>
                </div>
                """, 
                unsafe_allow_html=True
            )
            
            st.markdown(
                f"""
                <div class="emoji-box">
                    <b style="color: #00C864; font-size: 0.9rem; letter-spacing: 1px;">EMOJI TRANSLATION</b>
                    <div class="giant-emoji">{result.get('emojis')}</div>
                </div>
                """, 
                unsafe_allow_html=True
            )
            
        except Exception as e:
            st.error(f"Error executing chain: {e}")
else:
    # Gentle placeholder state
    st.info("The screen is dark. Type something above to roll the cameras! 🍿")