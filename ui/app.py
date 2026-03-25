import sys
import os
sys.path.append(os.path.dirname(__file__))
import streamlit as st
from chroma_client import collection
from embedding import generate_embedding
from llm import health_assistant_response
from embedding import generate_embedding


st.set_page_config(page_title="AI Health Assistant", layout="centered")

st.title("🩺 AI Health Assistant")
st.caption("⚠️ This tool provides health information only, not medical diagnosis.")

# Session memory
if "conversation" not in st.session_state:
    st.session_state.conversation = ""

symptoms = st.text_area(
    "Describe your symptoms (e.g., fever, cough, headache)",
    height=120
)

if st.button("Analyze Symptoms") and symptoms.strip():
    with st.spinner("Analyzing symptoms..."):

        # Save conversation context
        st.session_state.conversation += f"\nUser: {symptoms}"

        # 1️⃣ Create embedding
        query_embedding = generate_embedding(symptoms)

        # 2️⃣ Retrieve similar symptom cases
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=3
        )

        documents = results.get("documents", [[]])[0]
        context = "\n\n".join(documents)

        # 3️⃣ LLM reasoning
        response = health_assistant_response(
            context=context,
            user_input=symptoms,
            conversation=st.session_state.conversation
        )

        st.subheader("Health Assistant Response")
        st.write(response)

        st.session_state.conversation += f"\nAssistant: {response}"
