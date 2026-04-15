import streamlit as st
import os
import uuid
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client()

# Upload folder
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# 🔥 MAIN FUNCTION (FIXED)
def process_image_and_chat(image_file, user_message):
    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=[
                {
                    "role": "user",
                    "parts": [
                        {"text": user_message},
                        {
                            "inline_data": {
                                "mime_type": image_file.type,
                                "data": image_file.getvalue()
                            }
                        }
                    ]
                }
            ]
        )

        return response.text if response.text else "No response from model."

    except Exception as e:
        return f"Error: {str(e)}"


# 🎯 STREAMLIT UI
def main():
    st.set_page_config(page_title="Image Chatbot", layout="centered")

    st.title("🧠 Image Recognition Chatbot (Gemini)")

    # Session memory
    if "chat" not in st.session_state:
        st.session_state.chat = [
            {"role": "bot", "content": "👋 Upload an image and ask anything about it!"}
        ]

    # Display chat
    for msg in st.session_state.chat:
        if msg["role"] == "user":
            st.chat_message("user").write(msg["content"])
        else:
            st.chat_message("assistant").write(msg["content"])

    # Upload image
    uploaded_file = st.file_uploader(
        "📤 Upload Image",
        type=["jpg", "jpeg", "png"]
    )

    # Chat input
    if uploaded_file:
        user_input = st.chat_input("💬 Ask about the image...")

        if user_input:
            # Add user message
            st.session_state.chat.append({"role": "user", "content": user_input})

            with st.spinner("🤖 Thinking..."):
                reply = process_image_and_chat(uploaded_file, user_input)

            # Add bot response
            st.session_state.chat.append({"role": "bot", "content": reply})

            st.rerun()
    else:
        st.info("Please upload an image to start.")

# Run app
if __name__ == "__main__":
    main()
