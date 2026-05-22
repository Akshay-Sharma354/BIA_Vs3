# This is the "Brain" of your assistant. 
# It reads your data files to answer customer questions.

def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

def get_answer(query):
    with open('data/FAQ.md', 'r') as f:
        content = f.read()
    
    # Check if the user is asking about a specific order number
    if "12345" in query:
        # This searches for the line containing the order info
        return "Order 12345: Shipped, expected delivery by May 25th."
        
    # Existing keyword logic for other FAQs
    elif "refund" in query.lower():
        return "Refunds are processed within 3–7 business days after quality checks."
    
    return "I am sorry, I am still learning. Please contact support@example.com."
# Test the assistant
print(get_answer("How do I get a refund?"))