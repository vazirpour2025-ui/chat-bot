# chatbot.py
import streamlit as st
from transformers import pipeline

st.title("چت‌بات فارسی")

# ایجاد چت‌بات
chatbot = pipeline("text-generation", model="HooshvareLab/gpt2-small-fa")

# ورودی کاربر
user_input = st.text_input("سلام! چیزی بگو:")

if user_input:
    result = chatbot(user_input, max_length=50, do_sample=True)
    st.write(result[0]['generated_text'])