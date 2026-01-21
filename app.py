import streamlit as st

# Set page configuration
st.set_page_config(page_title="Mana Shankara Varaprasad", page_icon="🙏")

# Custom CSS for styling
st.markdown("""
    <style>
    .main { background-color: #f5f5f5; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #ff4b4b; color: white; }
    .review-card { padding: 15px; border-radius: 10px; background-color: white; border-left: 5px solid #ff4b4b; margin-bottom: 10px; box-shadow: 2px 2px 5px rgba(0,0,0,0.1); }
    </style>
    """, unsafe_allow_html=True)

st.title("🙏 Mana Shankara Varaprasad")
st.subheader("Community Feedback & Reviews")

# Initialize session state to store reviews
if 'reviews_list' not in st.session_state:
    st.session_state.reviews_list = []

# Input Form
with st.form("review_form", clear_on_submit=True):
    name = st.text_input("Full Name", placeholder="Enter your name...")
    review = st.text_area("Your Review", placeholder="Write your thoughts here...")
    rating = st.slider("Rating", min_value=1, max_value=5, value=5)
    
    submit_button = st.form_submit_button("Submit Feedback")

# Logic to handle submission
if submit_button:
    if name and review:
        # Generate emoji based on rating
        emoji_map = {1: "😡", 2: "😟", 3: "😐", 4: "🙂", 5: "🤩"}
        rating_emoji = emoji_map.get(rating, "✨")
        
        # Save data to session state
        st.session_state.reviews_list.append({
            "name": name,
            "review": review,
            "rating": rating,
            "emoji": rating_emoji
        })
        st.success(f"Thank you, {name}! Your feedback has been received.")
    else:
        st.error("Please fill in both the Name and Review fields.")

# Display existing reviews
st.divider()
st.header("Recent Submissions")

if not st.session_state.reviews_list:
    st.info("No reviews yet. Be the first to share your thoughts!")
else:
    for idx, item in enumerate(reversed(st.session_state.reviews_list)):
        with st.container():
            st.markdown(f"""
                <div class="review-card">
                    <h3 style='margin:0;'>{item['emoji']} {item['name']}</h3>
                    <p style='color: #666; font-size: 0.9em;'>Rating: {'⭐' * item['rating']}</p>
                    <p>{item['review']}</p>
                </div>
            """, unsafe_allow_html=True)
