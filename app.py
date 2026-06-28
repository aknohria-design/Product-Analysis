import os
import streamlit as st
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
client=OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
Model="openai/gpt-4.1-mini"
def analyze_product(product_name):
    current_date=datetime.now().strftime("%b %Y")
    system_prompt="You are a seniorproduct analyst and business analyst"  
    user_prompt=f"""
    write a detailed product analysis report for :{product_name}.
    current month is {current_date}
    Cover the following in flowing, well organized report(use markdown headings and bullet points where useful)
    - Market demand and ideal customer profile
    - Marketing strategies to reach the widest possible audience(at least 5 points)
    - Technology and manufacturing feasibility/key requirements (atleast 5 points)
    -Business model: scalability and revenue streams (at least 5 points) 
    -A concide business plan, goals and a launch timeline
    keep it insightful and actionable"""
    response=client.chat.completions.create(
        model=Model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        
    )
    return response.choices[0].message.content
def main():
    st.title("Product Analysis Report Generator")
    product_name = st.text_input("Enter the product name:")
    if st.button("Generate Report"):
        if product_name:
            with st.spinner("Generating report..."):
                report = analyze_product(product_name)
                st.markdown(report)
        else:
            st.warning("Please enter a product name.")

if __name__ == "__main__":
    main()


    
