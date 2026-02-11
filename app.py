
import streamlit as st
import fitz  # PyMuPDF

st.set_page_config(page_title="PDF Word Search", layout="centered")
st.title("🔍 PDF Word Search with Page Number")

uploaded_file = st.file_uploader("📤 Upload your PDF file", type="pdf")

if uploaded_file:
    pdf_document = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    search_word = st.text_input("Enter word to search:")

    if search_word:
        result_pages = []

        for page_num in range(len(pdf_document)):
            page = pdf_document.load_page(page_num)
            text = page.get_text().lower()

            if search_word.lower() in text:
                result_pages.append(page_num + 1)  # Page numbers start from 0

        if result_pages:
            st.success(f"✅ '{search_word}' found on page(s): {', '.join(map(str, result_pages))}")
        else:
            st.warning(f"❌ '{search_word}' not found in the document.")
