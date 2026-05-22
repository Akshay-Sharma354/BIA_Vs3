import json
import logging
import re
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / 'data'

_faq_cache = None
_products_cache = None

def load_faq():
    global _faq_cache
    if _faq_cache is not None:
        return _faq_cache
    try:
        faq_path = DATA_DIR / 'FAQ.md'
        if not faq_path.exists():
            return ""
        with open(faq_path, 'r', encoding='utf-8') as f:
            _faq_cache = f.read()
        return _faq_cache
    except Exception as e:
        return ""

def load_products():
    global _products_cache
    if _products_cache is not None:
        return _products_cache
    try:
        products_path = DATA_DIR / 'Products.json'
        if not products_path.exists():
            return []
        with open(products_path, 'r', encoding='utf-8') as f:
            _products_cache = json.load(f)
        return _products_cache
    except Exception as e:
        return []

def find_order_status(order_id):
    """Find order status in FAQ.md and return the ANSWER"""
    faq = load_faq()
    if not faq:
        return None
    
    lines = faq.split('\n')
    for i, line in enumerate(lines):
        if f"order {order_id}" in line.lower() and 'Q' in line:
            for j in range(i, min(i + 5, len(lines))):
                if lines[j].startswith('A:'):
                    answer = lines[j].replace('A:', '').strip()
                    return answer
    
    return None

def answer_order_tracking(query):
    """Handle order tracking queries"""
    order_match = re.search(r'\b(\d{5})\b', query)
    
    if order_match:
        order_id = order_match.group(1)
        status = find_order_status(order_id)
        
        if status:
            return f"📦 {status}"
        else:
            return f"📦 Order {order_id}: Status not found. Please contact support@example.com"
    
    return None

def answer_product_spec_query(query):
    """Answer specific product specification queries"""
    products = load_products()
    query_lower = query.lower()
    
    for product in products:
        product_name = product.get('name', '').lower()
        if product_name in query_lower:
            if 'hdmi' in query_lower:
                description = product.get('description', '')
                if 'hdmi' in description.lower():
                    return f"✅ Yes, the {product.get('name')} has HDMI."
                else:
                    return f"❌ The {product.get('name')} does not have HDMI."
            
            if any(w in query_lower for w in ['battery', 'hours', 'life']):
                battery = product.get('specs', {}).get('battery_life_hours')
                if battery:
                    return f"🔋 Battery life: {battery} hours"
            
            if any(w in query_lower for w in ['price', 'cost']):
                price = product.get('price_inr')
                if price:
                    return f"💰 Price: ₹{price}"
            
            return f"📋 {product.get('name')}\n{product.get('description')}"
    
    return None

def answer_faq_query(query):
    """Search FAQ content for relevant answers"""
    faq_content = load_faq()
    if not faq_content:
        return None
    
    query_lower = query.lower()
    
    keyword_sections = {
        'order': ['Orders & Tracking', 'Q1.'],
        'track': ['Tracking', 'Q1.2'],
        'shipping': ['Shipping & Delivery', 'Q2.'],
        'delivery': ['Shipping & Delivery', 'Q2.'],
        'refund': ['Returns & Refunds', 'Q3.'],
        'return': ['Returns & Refunds', 'Q3.'],
        'payment': ['Payments & Security', 'Q4.'],
        'cancel': ['Cancellations', 'Q5.'],
        'warranty': ['Warranty & Support', 'Q6.'],
        'support': ['Support', 'Q6.2'],
    }
    
    for keyword, sections in keyword_sections.items():
        if keyword in query_lower:
            faq_lines = faq_content.split('\n')
            result = []
            capture = False
            
            for line in faq_lines:
                if any(section in line for section in sections):
                    capture = True
                elif capture and line.startswith('##') and not any(s in line for s in sections):
                    break
                
                if capture:
                    result.append(line)
            
            if result:
                return '\n'.join(result[:30])
    
    return None

def get_answer(query):
    """Main function to get answers for customer queries"""
    if not query or not isinstance(query, str):
        return "Please ask a question"
    
    query = query.strip()
    logger.info(f"Processing: {query}")
    
    order_answer = answer_order_tracking(query)
    if order_answer:
        return order_answer
    
    product_answer = answer_product_spec_query(query)
    if product_answer:
        return product_answer
    
    faq_answer = answer_faq_query(query)
    if faq_answer:
        return faq_answer
    
    query_lower = query.lower()
    
    if 'refund' in query_lower:
        return "💰 Refunds within 3-7 business days."
    if 'shipping' in query_lower or 'delivery' in query_lower:
        return "📦 Free above ₹999, ₹79 below. 3-6 days."
    if 'contact' in query_lower or 'support' in query_lower:
        return "📞 Email: support@example.com"
    
    return "I'm learning! Ask about products, refunds, shipping, orders, or support."