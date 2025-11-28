import streamlit as st
import sys
# Force UTF-8 encoding for stdout/stderr on Windows to avoid UnicodeEncodeError
if sys.platform.startswith('win'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except AttributeError:
        pass
import tempfile
from docx import Document
import pdfplumber
import os
from utils.slide  import parse_gpt_response
from utils.slide import generate_pptx
from utils.prompt import get_presentation

def read_pdf(file_path):
    text = ''
    try:
        with pdfplumber.open(file_path) as pdf:
            total_pages = len(pdf.pages)
            print(f"Processing PDF with {total_pages} pages...")
            
            for page_num, page in enumerate(pdf.pages, 1):
                try:
                    page_text = page.extract_text()
                    if page_text and page_text.strip():
                        text += page_text.strip() + '\n'
                    else:
                        print(f"Warning: Page {page_num} has no extractable text (might contain only images)")
                except Exception as e:
                    print(f"Warning: Failed to extract text from page {page_num}: {e}")
                    continue
            
            if not text.strip():
                raise ValueError("No text could be extracted from the PDF. The PDF might contain only images or be corrupted.")
            
            print(f"Successfully extracted {len(text)} characters from PDF")
            return text.strip()
    except Exception as e:
        raise ValueError(f"Error reading PDF file: {str(e)}")

def read_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    print(f"read_file called with {file_path}, ext={ext}")

    if ext == '.docx':
        print(f"Opening DOCX: {file_path}")
        doc = Document(file_path)
        print(f"DOCX opened successfully")
        return '\n'.join([para.text for para in doc.paragraphs if para.text.strip()])

    elif ext == '.pdf':
        return read_pdf(file_path)
    else:
        raise ValueError("Unsupported file format: Only .docx and .pdf are supported.")




def streamlit():
    st.title("Sənəddən Təqdimat Yaratma")

    # File upload
    uploaded_file = st.file_uploader("PDF və ya DOCX faylını yükləyin", type=["pdf", "docx"])

    slide_count = st.number_input("Slaydların sayı", min_value=5, step=1)

    include_visuals = st.radio(
        "Vizuaları ümumi slayd sayına daxil edək?",
        ("Bəli", "Xeyr"),
        index=1,
        help="Vizual elementləri slayd sayına daxil etmək üçün 'Bəli' seçin."
    )

    if uploaded_file:
        generate_btn = st.button("PPTX Yarat")
    else:
        generate_btn = False

    if "pptx_bytes" not in st.session_state:
        st.session_state.pptx_bytes = None
    if "generation_done" not in st.session_state:
        st.session_state.generation_done = False

    if uploaded_file and generate_btn:
        tmp_path = None
        try:
            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[-1]) as tmp:
                tmp.write(uploaded_file.read())
                tmp_path = tmp.name

            # Step 1: Extract text
            with st.spinner("Fayl oxunur və təqdimat hazırlanır..."):
                try:
                    doc_text = read_file(tmp_path)
                    if not doc_text or len(doc_text.strip()) < 50:
                        st.error("Xəta: Sənəddən kifayət qədər mətn çıxarıla bilmədi. PDF-də yalnız şəkillər ola bilər və ya sənəd pozulmuş ola bilər.")
                        return
                    
                    st.info(f"Sənəddən {len(doc_text)} simvol çıxarıldı. Təqdimat hazırlanır...")
                except ValueError as ve:
                    st.error(f"Fayl oxuma xətası: {ve}")
                    return
                except Exception as e:
                    st.error(f"Fayl oxuma zamanı gözlənilməz xəta: {str(e)}")
                    return

            # Step 2: Generate presentation
            with st.spinner("AI ilə təqdimat yaradılır..."):
                try:
                    gpt_response = get_presentation(doc_text, slide_count, include_visuals=(include_visuals == "Bəli"))
                except ValueError as ve:
                    error_msg = str(ve)
                    if "API Error" in error_msg or "API error" in error_msg:
                        st.error(f"AI API xətası: {error_msg}. Zəhmət olmasa GOOGLE_API_KEY-nin düzgün təyin olunduğunu yoxlayın.")
                    else:
                        st.error(f"Təqdimat generasiyası xətası: {error_msg}")
                    return
                except Exception as e:
                    st.error(f"Təqdimat generasiyası zamanı gözlənilməz xəta: {str(e)}")
                    return

            # Step 3: Parse response
            with st.spinner("Cavab işlənir..."):
                try:
                    slides = parse_gpt_response(gpt_response)
                except ValueError as ve:
                    error_msg = str(ve)
                    if "Invalid JSON format" in error_msg:
                        st.error(f"JSON format xətası: {error_msg}\n\nAI-dan düzgün cavab alına bilmədi. Zəhmət olmasa yenidən cəhd edin və ya slayd sayını azaldın.")
                    else:
                        st.error(f"Cavab işləmə xətası: {error_msg}")
                    return
                except Exception as e:
                    st.error(f"Cavab işləmə zamanı gözlənilməz xəta: {str(e)}")
                    return

            # Step 4: Generate PPTX
            with st.spinner("PowerPoint faylı yaradılır..."):
                try:
                    output_filename = "generated_presentation.pptx"
                    generate_pptx(slides, output_filename)

                    with open(output_filename, "rb") as f:
                        st.session_state.pptx_bytes = f.read()
                except Exception as e:
                    st.error(f"PowerPoint faylı yaratma xətası: {str(e)}")
                    return

            st.session_state.generation_done = True
            st.success("Təqdimat uğurla yaradıldı!")

        except Exception as e:
            st.error(f"Gözlənilməz xəta: {str(e)}")
        finally:
            # Clean up temporary file
            if tmp_path and os.path.exists(tmp_path):
                try:
                    os.unlink(tmp_path)
                except Exception:
                    pass

    if st.session_state.generation_done and st.session_state.pptx_bytes:
        st.download_button(
            label="PPTX Faylını Yüklə",
            data=st.session_state.pptx_bytes,
            file_name="generated_presentation.pptx",
            mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
        )


if __name__ == "__main__":
    streamlit()