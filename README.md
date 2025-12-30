# 👗 FITSHAZAM

**AI-Powered Fashion Outfit Generator & Visual Stylist**

FITSHAZAM is an AI-driven fashion styling application that transforms natural language fashion ideas into refined outfit concepts and visual inspirations. Users can describe a style, upload their own image, or request outfit transformations, and FITSHAZAM generates curated outfit designs and visuals in real time.

> Think of FITSHAZAM as _Shazam for outfits_ — describe a vibe, and instantly see fashion ideas come alive.

---

## ✨ Key Features

- 🧠 **LLM-Powered Style Understanding**

  - Converts vague or detailed fashion prompts into structured, professional style briefs.
  - Example:  
    _“convert it to streetwear”_ → refined fashion description with color, fit, and accessories.

- 🎨 **AI-Generated Outfit Visuals**

  - Generates outfit concept images based on the refined style brief.
  - Supports batch generation (6 images at a time) with incremental loading.

- 📸 **User Image Upload (Try-On Ready)**

  - Users can upload a base image (model/self).
  - Supports prompts like:
    - _“Change top to black t-shirt and bottom to red pants”_
    - _“Convert this look into streetwear”_

- 🖼️ **Pinterest-Style Outfit Discovery (Planned)**

  - Automatically fetches fashion inspiration images when no user image is provided.
  - New images append to the gallery without removing previous results.

- 📱 **Mobile-Friendly UI**

  - Responsive, modern design optimized for mobile and desktop users.

- 🧩 **Modular & Extensible Architecture**
  - Clean separation of UI, LLM logic, prompts, and image generation.
  - Easy to plug in advanced virtual try-on models in future iterations.

---

## 🏗️ Tech Stack

| Layer                  | Technology                            |
| ---------------------- | ------------------------------------- |
| Frontend               | Streamlit                             |
| LLM                    | OpenAI API (with mock mode fallback)  |
| Image Generation       | AI image generation pipeline          |
| Backend Logic          | Python                                |
| Environment Management | python-dotenv, virtualenv             |
| Deployment Ready       | Streamlit Cloud / Hugging Face Spaces |

---

## 📂 Project Structure

ai-fashion-outfit-generator/
│
├── app.py # Streamlit frontend (FITSHAZAM UI)
├── llm.py # LLM-based fashion brief generation
├── image_gen.py # Outfit image generation logic
├── prompts.py # Centralized prompt engineering
├── requirements.txt # Python dependencies
├── README.md # Project documentation
│
├── assets/ # Sample generated images (optional)
│ ├── outfit1.png
│ ├── outfit2.png
│ └── outfit3.png
│
├── .env # API keys (NOT committed)
└── .gitignore

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/idkwhyanurag/ai-fashion-outfit-generator.git
cd ai-fashion-outfit-generator

```

### 2️⃣ Create a Virtual Environment

python -m venv venv
source venv/binactivate # Windows: venv\Scripts\activate

### 3️⃣ Install Dependencies

pip install -r requirements.txt

### 4️⃣ Set Environment Variables

Create a .env file:
OPENAI_API_KEY=your_api_key_here

### 5️⃣ Run the App

streamlit run app.py

Open in browser:
http://localhost:8501

## 🧪 Mock Mode (No API Credits Required)

If OpenAI quota is unavailable, FITSHAZAM falls back to mock responses for:

- Fashion style refinement
- UI testing
- Demo and portfolio use
- This ensures the app always runs during development and demos.

## 🧠 How FITSHAZAM Works

- User enters a fashion prompt or uploads an image
- LLM refines the prompt into a structured fashion brief
- Image generation creates outfit concepts
- Results are displayed in a responsive UI

## 🔮 Roadmap

- Base fashion concept generation
- Modern UI & branding (FITSHAZAM)
- Pinterest outfit inspiration loading
- AI virtual try-on (image morphing)
- Outfit regeneration & comparison
- Save & share outfit collections
- User personalization

## 🎯 Use Cases

- Fashion discovery & inspiration
- AI styling assistants
- E-commerce outfit previews
- Personal wardrobe planning
- Fashion-tech portfolios

## 📌 Why This Project Matters

FITSHAZAM demonstrates:

- Real-world LLM integration
- Prompt engineering for creative domains
- AI + UI product thinking
- Scalable generative AI architecture

## 📄 License

MIT License

## 👤 Author

Anurag Majumdar
Developer | Generative AI | LLM Applications
GitHub: https://github.com/idkwhyanurag
