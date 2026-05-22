import streamlit as st
import logging
import os
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SUPPORT_EMAIL = os.getenv('SUPPORT_EMAIL', 'support@example.com')

try:
    from agent import get_answer
except ImportError as e:
    st.error(f"❌ Error: Could not import agent. {str(e)}")
    st.stop()

st.set_page_config(
    page_title="E-commerce Assistant",
    page_icon="🛍️",
    layout="wide"
)

st.title("✨ Your 24/7 Shopping Companion")

if 'messages' not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.markdown("### 📋 Quick Links")
    
    if st.button("📦 Shipping Policy"):
        st.info("Standard shipping is free for orders above ₹999. Flat ₹79 fee below ₹999. Delivery: 3–6 business days.")
    
    if st.button("💰 Return Policy"):
        st.info("Most items are returnable within 7 days of delivery if unused and in original condition.")
    
    if st.button("📞 Contact Support"):
        st.info(f"Email: {SUPPORT_EMAIL}\nAvailable 24/7")
    
    st.write("---")
    
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.success("Chat history cleared!")
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Ask me anything about our store:")

if user_input:
    if len(user_input.strip()) < 3:
        st.warning("⚠️ Please ask a more detailed question (at least 3 characters)")
    else:
        try:
            with st.chat_message("user"):
                st.write(user_input)
            
            st.session_state.messages.append({
                "role": "user",
                "content": user_input
            })
            
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = get_answer(user_input)
                    st.write(response)
            
            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })
            
            logger.info(f"Processed query: {user_input}")
        
        except FileNotFoundError as e:
            st.error(f"❌ Configuration Error: {str(e)}")
            st.error("Make sure 'data/' folder exists with FAQ.md and Products.json")
            logger.error(f"FileNotFoundError: {e}")
        
        except Exception as e:
            st.error(f"❌ An error occurred: {str(e)}")
            st.error(f"Please contact {SUPPORT_EMAIL} if this persists")
            logger.error(f"Exception: {e}", exc_info=True)

st.write("---")
st.markdown(f"""
<div style="text-align: center; color: #999; font-size: 0.85em;">
    💡 Tip: Ask specific questions like "Order ID 12345" or "Does the monitor have HDMI?"
    
    📧 For urgent issues: {SUPPORT_EMAIL}
</div>
""", unsafe_allow_html=True)
