# import streamlit as st
# from llm import generate_fashion_brief

# st.title("👗 AI Fashion Outfit Generator")

# style_input = st.text_input(
#     "Describe your desired outfit style:",
#     placeholder="e.g. streetwear summer outfit"
# )

# if st.button("Generate Outfit"):
#     if not style_input.strip():
#         st.warning("Please enter a style description.")
#     else:
#         with st.spinner("Designing your outfit..."):
#             fashion_brief = generate_fashion_brief(style_input)

#         st.subheader("Refined Style Description")
#         st.write(fashion_brief)

# import streamlit as st
# from llm import generate_fashion_brief
# from image_gen import generate_outfit_images

# # App title
# st.title("👗 AI Fashion Outfit Generator")

# # Short description
# st.write("Describe a fashion style and get AI-generated outfit designs.")

# # Input field
# style_input = st.text_input(
#     "Describe your desired outfit style:",
#     placeholder="e.g. streetwear summer outfit"
# )

# # Button triggers generation
# if st.button("Generate Outfit"):
#     if not style_input.strip():
#         st.warning("Please enter a style description.")
#     else:
#         with st.spinner("Designing your outfit..."):
#             # Step 1: Generate refined fashion description
#             fashion_brief = generate_fashion_brief(style_input)

#             # Step 2: Generate outfit images (mock)
#             images = generate_outfit_images(fashion_brief)

#         # Display refined description
#         st.subheader("📝 Refined Style Description")
#         st.write(fashion_brief)

#         # Display images
#         st.subheader("🎨 Outfit Designs")

#         cols = st.columns(len(images))
#         for col, img_url in zip(cols, images):
#             col.image(img_url, width=250)

# import streamlit as st
# from llm import generate_fashion_brief
# from image_gen import generate_outfit_images

# # Page config
# st.set_page_config(
#     page_title="AI Fashion Outfit Generator",
#     page_icon="👗",
#     layout="centered"
# )

# # Title
# st.title("👗 AI Fashion Outfit Generator")

# st.write(
#     "Describe a fashion style and receive AI-generated outfit ideas "
#     "with a refined design brief and visual concepts."
# )

# st.divider()

# # Input
# style_input = st.text_input(
#     "Describe your desired outfit style",
#     placeholder="e.g. streetwear summer outfit, formal office wear, minimalist winter look"
# )

# # Button
# if st.button("🎨 Generate Outfit"):
#     if not style_input.strip():
#         st.warning("Please enter a style description.")
#     else:
#         with st.spinner("Designing your outfit..."):
#             fashion_brief = generate_fashion_brief(style_input)
#             images = generate_outfit_images(fashion_brief)

#         # Output
#         st.subheader("📝 Refined Style Description")
#         st.write(fashion_brief)

#         st.subheader("🖼️ Outfit Designs")

#         cols = st.columns(len(images))
#         for col, img_path in zip(cols, images):
#             col.image(img_path, width=250)

import streamlit as st
from llm import generate_fashion_brief
from image_gen import generate_outfit_images

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="FITSHAZAM",
    page_icon="📔",
    layout="centered"
)

# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>

/* Hide Streamlit default UI */
header, footer {visibility: hidden;}

/* Background */
.stApp {
    background: linear-gradient(180deg, #0f0f14, #141421);
    color: #ffffff;
}

/* Main title */
.main-title {
    font-size: 3rem;
    font-weight: 800;
    text-align: center;
    margin-top: 0.5rem;
}

/* Subtitle */
.subtitle {
    text-align: center;
    font-size: 1.1rem;
    color: #b5b5c3;
    margin-bottom: 2.5rem;
}

/* Card container */
.card {
    background: rgba(255,255,255,0.06);
    padding: 1.6rem;
    border-radius: 18px;
    margin-bottom: 1.8rem;
    box-shadow: 0 15px 40px rgba(0,0,0,0.45);
}

/* Button styling */
.stButton > button {
    background: linear-gradient(90deg, #ff5f6d, #ffc371);
    color: black;
    border-radius: 30px;
    padding: 0.7rem 1.8rem;
    font-weight: 700;
    border: none;
    transition: transform 0.2s ease;
}

.stButton > button:hover {
    transform: scale(1.05);
}

/* Images */
img {
    border-radius: 16px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HERO SECTION
# =========================
st.markdown('<div class="main-title">FITSHAZAM</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">AI-powered fashion styling — instantly visualize your perfect outfit</div>',
    unsafe_allow_html=True
)

# =========================
# INPUT CARD
# =========================
st.markdown('<div class="card">', unsafe_allow_html=True)

style_input = st.text_input(
    "✨ Describe your outfit style",
    placeholder="Streetwear summer outfit, minimalist office wear, party night look..."
)

st.markdown('</div>', unsafe_allow_html=True)

# =========================
# GENERATE BUTTON + OUTPUT
# =========================
if st.button("🎨 Generate My Outfit"):
    if not style_input.strip():
        st.warning("Please describe a fashion style.")
    else:
        with st.spinner("FITSHAZAM is designing your look..."):
            fashion_brief = generate_fashion_brief(style_input)
            images = generate_outfit_images(fashion_brief)

        # ---- Refined Description ----
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📝 Style Breakdown")
        st.write(fashion_brief)
        st.markdown('</div>', unsafe_allow_html=True)

        # ---- Outfit Designs ----
        st.subheader("👗 Outfit Concepts")

        if images:
            cols = st.columns(len(images))
            for col, img_path in zip(cols, images):
                col.image(img_path, width=260)
