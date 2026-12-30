import streamlit as st

from ai_tools import generate_image, generate_script, generate_voice

st.title("AI Media Playground")

for name in ["script", "image", "voice"]:
    if name not in st.session_state:
        st.session_state[name] = ""

st.header("Script")
topic = st.text_input("Topic")
model = st.selectbox(
    "Text model",
    ["openai/gpt-5-mini", "google/gemini-3.8-flash", "deepseek/deepseek-chat"],
)
if st.button("Write script"):
    if not topic.strip():
        st.warning("Type a topic first.")
    else:
        with st.spinner("Writing..."):
            try:
                st.session_state.script = generate_script(topic, model)
            except Exception as error:
                st.error(f"That did not work: {error}")
st.write(st.session_state.script)

st.header("Image")
prompt = st.text_input("Describe the picture")
image_model = st.selectbox(
    "Image model",
    ["google/gemini-nano-banana-3", "google/gemini-3-pro-image"],
)
if st.button("Make image"):
    if not prompt.strip():
        st.warning("Describe the picture first.")
    else:
        with st.spinner("Drawing..."):
            try:
                st.session_state.image = generate_image(prompt, image_model)
            except Exception as error:
                st.error(f"That did not work: {error}")
if st.session_state.image:
    st.image(st.session_state.image)
    st.download_button("Download image", st.session_state.image.read_bytes(), file_name="image.png")

st.header("Voice")
words = st.text_area("Text to speak", value=st.session_state.script)
if st.button("Make voice"):
    if not words.strip():
        st.warning("Type some text first.")
    else:
        with st.spinner("Recording..."):
            try:
                st.session_state.voice = generate_voice(words)
            except Exception as error:
                st.error(f"That did not work: {error}")
if st.session_state.voice:
    st.audio(st.session_state.voice)
    st.caption("This voice is made by AI.")
    st.download_button("Download voice", st.session_state.voice.read_bytes(), file_name="voice.mp3")