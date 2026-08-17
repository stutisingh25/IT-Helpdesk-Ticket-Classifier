import sys
sys.path.append("D:/projects/mrc ai/src")

import streamlit as st
from classify_script import classify_ticket
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="IT Helpdesk Ticket Classifier",
    page_icon="🎫",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .result-box {
        background-color: #f0f8ff;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
    }
    .confidence-bar {
        height: 30px;
        border-radius: 15px;
        background: linear-gradient(90deg, #1f77b4, #00bfff);
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Main title
st.markdown('<h1 class="main-header">🎫 IT Helpdesk Ticket Classifier</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Automatically classify IT support tickets into categories</p>', unsafe_allow_html=True)

# Sidebar with information
st.sidebar.header("ℹ️ About")
st.sidebar.info("""
This AI-powered system classifies IT support tickets into 5 categories:

- **Network Issue**: WiFi, VPN, internet problems
- **Password Reset**: Login issues, account access
- **Hardware Problem**: Device failures, equipment issues
- **Software Bug**: Application errors, crashes
- **Access Request**: Permissions, licenses, access

**Model Accuracy**: 68%
**Best Model**: Multinomial Naive Bayes
""")

st.sidebar.header("📊 Categories")
categories = ["Network Issue", "Password Reset", "Hardware Problem", "Software Bug", "Access Request"]
for cat in categories:
    st.sidebar.write(f"• {cat}")

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.header("🔍 Classify Your Ticket")
    
    # Text input for ticket
    ticket_text = st.text_area(
        "Enter your IT support ticket:",
        placeholder="e.g., My laptop won't connect to WiFi",
        height=100,
        help="Describe your IT issue in natural language"
    )
    
    # Example tickets
    st.subheader("📝 Example Tickets")
    example_tickets = [
        "My laptop won't connect to WiFi",
        "Forgot my password",
        "Printer not printing",
        "Software keeps crashing",
        "Need access to SharePoint"
    ]
    
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("Use Example 1"):
            ticket_text = example_tickets[0]
        if st.button("Use Example 2"):
            ticket_text = example_tickets[1]
        if st.button("Use Example 3"):
            ticket_text = example_tickets[2]
    with col_b:
        if st.button("Use Example 4"):
            ticket_text = example_tickets[3]
        if st.button("Use Example 5"):
            ticket_text = example_tickets[4]
    
    # Classify button
    if st.button("🚀 Classify Ticket", type="primary", use_container_width=True):
        if ticket_text.strip():
            with st.spinner("Analyzing ticket..."):
                result = classify_ticket(ticket_text)
                
                if "error" not in result:
                    # Display main result
                    st.markdown('<div class="result-box">', unsafe_allow_html=True)
                    st.markdown(f"### 🎯 Predicted Category: **{result['predicted_category']}**")
                    st.markdown(f"**Confidence: {result['confidence']:.2%}**")
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Display all probabilities
                    st.subheader("📈 All Category Probabilities")
                    
                    # Sort probabilities by value
                    sorted_probs = sorted(result['all_probabilities'].items(), 
                                         key=lambda x: x[1], reverse=True)
                    
                    # Create progress bars
                    for category, probability in sorted_probs:
                        st.write(f"**{category}**: {probability:.2%}")
                        st.progress(probability)
                    
                    # Show original ticket
                    st.subheader("📋 Original Ticket")
                    st.write(f"\"{result['ticket']}\"")
                    
                else:
                    st.error(f"Error: {result['error']}")
        else:
            st.warning("Please enter a ticket text to classify.")

with col2:
    st.header("📊 Model Info")
    
    st.info("""
    **Model Performance**
    
    - **Accuracy**: 68%
    - **Precision**: 72.14%
    - **Recall**: 68%
    - **F1 Score**: 68.51%
    """)
    
    st.success("""
    **Best Performing Category**
    
    🏆 **Access Request**
    - Precision: 76%
    - Recall: 95%
    """)
    
    st.warning("""
    **Challenging Categories**
    
    ⚠️ **Hardware Problem**
    - Often confused with Software
    
    ⚠️ **Software Bug**  
    - Lowest precision (48%)
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>🤖 Built with Machine Learning | Part of AI/ML Internship Program</p>
    <p>Using Multinomial Naive Bayes with TF-IDF Vectorization</p>
</div>
""", unsafe_allow_html=True)