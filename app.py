import streamlit as st
from deep_translator import GoogleTranslator, MyMemoryTranslator

# 1. Configure the page layout and title
st.set_page_config(
    page_title="Language Translation Tool | CodeAlpha",
    page_icon="🌐",
    layout="centered"
)

st.title("🌐 AI Language Translation Tool")
st.markdown("Translate text instantly across multiple languages. Built for the **CodeAlpha AI Internship**.")
st.divider()

# 2. Load supported language dictionaries for both engines
@st.cache_data
def load_language_maps():
    # Google uses short codes: {'english': 'en', 'hindi': 'hi'}
    google_langs = GoogleTranslator().get_supported_languages(as_dict=True)
    # MyMemory uses locale codes: {'english': 'en-GB', 'hindi': 'hi-IN'}
    mymemory_langs = MyMemoryTranslator().get_supported_languages(as_dict=True)

    # Keep languages supported by Google as primary list, formatted cleanly
    formatted_google = {name.title(): code for name, code in google_langs.items()}
    formatted_mymemory = {name.title(): code for name, code in mymemory_langs.items()}
    return formatted_google, formatted_mymemory

try:
    google_dict, mymemory_dict = load_language_maps()
except Exception:
    google_dict = {
        "English": "en", "Hindi": "hi", "Bengali": "bn", "French": "fr",
        "Spanish": "es", "German": "de", "Japanese": "ja", "Arabic": "ar"
    }
    mymemory_dict = {
        "English": "en-GB", "Hindi": "hi-IN", "Bengali": "bn-IN", "French": "fr-FR",
        "Spanish": "es-ES", "German": "de-DE", "Japanese": "ja-JP", "Arabic": "ar-SA"
    }

language_names = list(google_dict.keys())
source_options = ["Auto Detect"] + language_names

# 3. Create two side-by-side columns for Source and Target language selection
col1, col2 = st.columns(2)

with col1:
    source_lang_name = st.selectbox(
        "Source Language (From):",
        options=source_options,
        index=0
    )

with col2:
    default_target_index = language_names.index("Hindi") if "Hindi" in language_names else 0
    target_lang_name = st.selectbox(
        "Target Language (To):",
        options=language_names,
        index=default_target_index
    )

# 4. Text input area
input_text = st.text_area(
    "Enter text to translate:",
    height=150,
    placeholder="Type or paste your text here..."
)

# 5. Translate button with Google -> MyMemory automatic fallback
if st.button("Translate Text", type="primary", use_container_width=True):
    if not input_text.strip():
        st.warning("⚠️ Please enter some text before clicking Translate.")

    elif source_lang_name == target_lang_name:
        st.info("ℹ️ Source and target languages are the same. Here is your original text:")
        st.code(input_text, language=None)

    else:
        translated_text = None
        engine_used = "Google Translate"

        with st.spinner("Translating..."):
            try:
                # Primary engine: Google Translator
                g_source = "auto" if source_lang_name == "Auto Detect" else google_dict[source_lang_name]
                g_target = google_dict[target_lang_name]

                translated_text = GoogleTranslator(
                    source=g_source,
                    target=g_target
                ).translate(input_text)

            except Exception:
                # Fallback engine: MyMemory Translator

                if source_lang_name == "Auto Detect":
                    st.warning(
                        "Google translation failed while source language was set to Auto Detect. "
                        "Please select the source language manually and try again."
                    )

                else:
                    try:
                        mm_source = mymemory_dict.get(source_lang_name)
                        mm_target = mymemory_dict.get(target_lang_name)

                        if not mm_source:
                            raise ValueError(
                                f"{source_lang_name} is not supported by the fallback engine."
                            )

                        if not mm_target:
                            raise ValueError(
                                f"{target_lang_name} is not supported by the fallback engine."
                            )

                        translated_text = MyMemoryTranslator(
                            source=mm_source,
                            target=mm_target
                        ).translate(input_text)

                        engine_used = "MyMemory Translator (Fallback)"

                    except Exception as fallback_err:
                        st.error(
                            f"❌ Translation failed. Please try another target language "
                            f"or check your connection.\n\nDetails: {fallback_err}"
                        )

            if translated_text:
                st.success(f"Translated to **{target_lang_name}** via *{engine_used}*:")
                st.code(translated_text, language=None)

                target_file_tag = google_dict.get(target_lang_name, "out")

                st.download_button(
                    label="📥 Download Translation (.txt)",
                    data=translated_text,
                    file_name=f"translation_{target_file_tag}.txt",
                    mime="text/plain"
                )

# Footer
st.divider()
st.caption("Developed using Python, Streamlit, and Deep-Translator.")
