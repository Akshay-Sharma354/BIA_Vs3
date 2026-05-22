import streamlit as st
from agent import get_answer

# 1. Page Configuration (Must be the first Streamlit command)
st.set_page_config(page_title="E-commerce Assistant", page_icon="🛍️")

# 2. Sidebar - Stylish Navigation
with st.sidebar:
    st.title("🛍️ Store Menu")
    st.info("Need more help? Email: support@example.com")
    st.write("---")
    st.markdown("### Quick Links")
    if st.button("View Shipping Policy"):
        st.write("Standard shipping is free for orders above ₹999.")
    if st.button("Track Order"):
        st.write("Please enter your Order ID in the main chat.")

# 3. Main Interface
st.title("✨ E-commerce Assistant")
st.subheader("Your 24/7 Shopping Companion")

user_query = st.text_input("💬 Ask me anything about our store:")

# 4. Interaction Logic
if user_query:
    # Get response from agent.py
    response = get_answer(user_query)
    
    st.write("---")
    # Display the result in a nice success box
    st.success(response)

# 5. Help Section (Collapsible)
with st.expander("📌 Need help with an Order?"):
    st.write("If you need to track your order, please type your specific order number (e.g., 12345) in the chat.")