import streamlit as st
from sandstorm.data_manager import DataManager
from sandstorm.ollama_client import OllamaClient

# Page Config
st.set_page_config(page_title="Sandstorm", layout="wide")

# Initialize DataManager
if "data_manager" not in st.session_state:
    st.session_state.data_manager = DataManager("./data/stories")
dm = st.session_state.data_manager

# Initialize Ollama Client
if "ollama_client" not in st.session_state:
    st.session_state.ollama_client = OllamaClient(model_name="hermes3:8b")
oc = st.session_state.ollama_client

st.sidebar.title("Story Manager")

story_names = dm.list_stories()
selected_story = st.sidebar.selectbox("Select a story", story_names)

if selected_story:
    story_content, metadata_content = dm.load_story(selected_story)

    st.subheader("Story Content")
    new_story = st.text_area("Story Text", value=story_content, height=600, label_visibility="collapsed")

    st.subheader("Metadata")
    new_metadata = st.text_area("Metadata Text", value=metadata_content, height=300, label_visibility="collapsed")

    if st.button("Save Changes"):
        dm.save_story(selected_story, new_story, new_metadata)
        st.success(f"Saved changes to {selected_story}")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "DM", "content": "Hello World!"}]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Send a message"):
    with st.chat_message("user"):
        st.markdown(prompt)
    chat_message = {"role": "user", "content": prompt}
    st.session_state.messages.append(chat_message)

    # Prepare messages for Ollama (mapping "DM" to "assistant")
    history_messages = [
        {"role": "assistant" if m["role"] == "DM" else m["role"], "content": m["content"]}
        for m in st.session_state.messages
    ]

    # Add System context if a story is selected
    if selected_story:
        system_content = f"You are a Dungeon Master. Use the following context to guide the story:\n\nSCENARIO:\n{story_content}\n\nPERSONA:\n{metadata_content}"
        ollama_messages = [{"role": "system", "content": system_content}] + history_messages
    else:
        ollama_messages = history_messages
    
    response = oc.chat(ollama_messages)

    with st.chat_message("DM"):
        streamed_resposne = st.write_stream(response)

    st.session_state.messages.append({"role": "DM", "content": streamed_resposne})


# st.chat_message("DM")
#prompt = st.chat_input("Say something")
