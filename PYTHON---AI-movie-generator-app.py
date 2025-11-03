# ai_movie_generator.py

import streamlit as st
# (Assuming you are using a placeholder function for an LLM API)
# from your_api_client import generate_script_from_prompt 

def format_script_for_display(raw_script):
    # Basic formatting: Ensure all CAPS lines are bold (e.g., CHARACTER, SCENE HEADING)
    formatted = []
    for line in raw_script.split('\n'):
        if line.strip().isupper() and len(line.strip()) > 1:
            formatted.append(f"**{line.strip()}**")
        else:
            formatted.append(line)
    return '\n'.join(formatted)

st.title("🎬 AI Movie Script Generator")

st.sidebar.header("Configuration")
genre = st.sidebar.selectbox("Select Genre", ["Sci-Fi", "Drama", "Comedy", "Thriller"])
length = st.sidebar.slider("Script Length (Scenes)", 1, 10, 3)

user_prompt = st.text_area(
    "Enter your core movie idea:", 
    "A retired astronaut finds a mysterious box in his backyard that warps time."
)

if st.button("Generate Script"):
    with st.spinner('AI Screenwriter is crafting the masterpiece...'):
        
        # 1. CONSTRUCT LLM PROMPT (CRITICAL STEP)
        system_instructions = f"""
        You are a professional screenwriter. Write a movie script in the genre of {genre}. 
        The script should have exactly {length} scenes and strictly follow standard screenplay format: 
        SCENE HEADING (INT./EXT.), ACTION block, CHARACTER NAME, and DIALOGUE.
        """
        full_prompt = f"{system_instructions}\n\n**USER IDEA:** {user_prompt}"

        # 2. CALL LLM API (Placeholder function for actual API call)
        # raw_script = generate_script_from_prompt(full_prompt)
        
        # --- PLACEHOLDER SCRIPT OUTPUT FOR DEMO ---
        raw_script = """
        EXT. SUBURBAN BACKYARD - NIGHT

        Dusty (70s), a man whose face tells stories of zero gravity, digs a hole. His shovel CLANGS on something metallic.

        DUSTY
        (to himself)
        Well, hello there.

        INT. DUSTY'S GARAGE - DAY

        Dusty examines a tarnished, brass box, intricately carved with symbols he can't decipher. The air shimmers faintly around it.

        DUSTY
        It's like looking at a paradox.
        """
        # --- END PLACEHOLDER ---

        # 3. FORMAT AND DISPLAY
        formatted_script = format_script_for_display(raw_script)
        
        st.subheader("Generated Script")
        st.markdown(formatted_script) # Use markdown to render bold text
        
        # Optionally, provide a download button for the raw text
        st.download_button(
            label="Download Script (TXT)",
            data=raw_script,
            file_name="ai_movie_script.txt",
            mime="text/plain"
        )
