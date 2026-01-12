import streamlit as st
import requests

# ----------------------------
# API SETTINGS
# ----------------------------
API_URL = "https://api.api-ninjas.com/v3/recipe"
API_KEY = "vL4tGjllsILlRBX40tbSe0zubaJcLyNfy5a5naFj"  # keep secure in real apps

HEADERS = {
    "X-Api-Key": API_KEY
}

# ----------------------------
# PAGE CONFIG & STYLING
# ----------------------------
st.set_page_config(
    page_title="🍲 Recipe Generator",
    page_icon="🥣",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for better visuals
st.markdown("""
<style>
    .main {
        background-color: #FAFAFA;
    }
    .title {
        font-size: 2.4rem;
        font-weight: 700;
        color: #4B4B4B;
    }
    .subheader {
        color: #6F6F6F;
    }
    .footer {
        font-size: 0.75rem;
        color: #A0A0A0;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# SIDEBAR
# ----------------------------
st.sidebar.title("🎯 Enter Your Query")
dish = st.sidebar.text_input(
    "What recipe do you want?",
    help="Example: lentil soup, chocolate cake, spaghetti"
)
st.sidebar.button("Generate Recipe")

# ----------------------------
# MAIN HEADER
# ----------------------------
st.markdown("<h1 class='title'>🍽️ Recipe Generator</h1>", unsafe_allow_html=True)
st.markdown("<p class='subheader'>Get instant recipes from a powerful API based on your dish name.</p>", unsafe_allow_html=True)
st.write("---")

# ----------------------------
# GET RECIPE
# ----------------------------
if dish:
    params = {"title": dish}
    with st.spinner(f"🔎 Looking up a recipe for '{dish}'..."):
        try:
            response = requests.get(API_URL, headers=HEADERS, params=params)
            data = response.json()

            if response.status_code != 200:
                st.error("⚠️ API Error occurred")

            elif not isinstance(data, list) or len(data) == 0:
                st.warning("😕 No recipe found. Try another dish name!")

            else:
                recipe = data[0]  # ✅ Extract first recipe safely

                st.subheader(f"📌 Recipe: {recipe.get('title', 'Unknown').title()}")

                # Ingredients
                st.markdown("### 🥕 Ingredients")

                ingredients = recipe.get("ingredients", [])

                if isinstance(ingredients, list) and len(ingredients) > 0:
                    for item in ingredients:
                        name = item.get("name", "Unknown ingredient")
                        quantity = item.get("quantity", "")
                        unit = item.get("unit", "")
                        st.write(f"- {name} ({quantity} {unit})")
                else:
                    st.write("No ingredients available.")


                # Instructions
                st.markdown("### 📝 Instructions")
                instructions = recipe.get("instructions", "")
                if instructions:
                    st.write(instructions)
                else:
                    st.write("No instructions available.")

                # Extra info
                st.markdown("### 📊 Details")
                col1, col2 = st.columns(2)
                col1.write(f"**Servings:** {recipe.get('servings', 'N/A')}")
                col2.write(f"**Ready in:** {recipe.get('ready_in_minutes', 'N/A')} minutes")


                # Nutrition
                st.markdown("### 🍱 Nutrition Information")

                nutrition = recipe.get("nutrition", {})

                if isinstance(nutrition, dict) and nutrition:
                    col1, col2 = st.columns(2)

                    with col1:
                        st.write(f"**Calories:** {nutrition.get('calories', 'N/A')}")
                        st.write(f"**Fat:** {nutrition.get('fat_total_g', 'N/A')} g")
                        st.write(f"**Carbohydrates:** {nutrition.get('carbohydrates_total_g', 'N/A')} g")

                    with col2:
                        st.write(f"**Protein:** {nutrition.get('protein_g', 'N/A')} g")
                        st.write(f"**Sugar:** {nutrition.get('sugar_g', 'N/A')} g")
                        st.write(f"**Fiber:** {nutrition.get('fiber_g', 'N/A')} g")
                else:
                    st.info("Nutrition information not available.")


        except requests.exceptions.RequestException as e:
            st.error(f"💥 Network Error: {e}")

else:
    st.info("🔎 Enter a dish name in the sidebar to generate a recipe.")


# ----------------------------
# FOOTER
# ----------------------------
st.markdown("<div class='footer'>Built by MeroCodingClass.</div>", unsafe_allow_html=True)
