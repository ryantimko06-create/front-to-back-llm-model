# import open-source AI framework
import streamlit as st
import google.generativeai as genai

#setting up APIkey
genai.configure(api_key=google_gemini_api_key)

#readying model
generation_config = {
        "temprature": 0.9,
        "top_p" = 1,
        "top_k" = 1,
        "max_output_tokens": 2048,
}

safety_settings = [
    {
        "category": "HARM_CATEGORY_HARASSMENT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
        "category": "HARM_CATEGORY_HATE_SPEECH",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
        "catgory": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
]

#setting up model
model = genai.GenerativeModel(model_name = "gemini-pro",
                              generation_config=generation_config,
                              safety_settings=safety_settings)
#format
st.set_page_config(layout="wide")
# title of our app

st.title('AI Tester Companion')
st.subheader('This is just a test!')

#formatting and sidebar for user inputs
with st.sidebar:
    st.title("Input vlog details here:")
    st.subheader("Enter Details of Desired Blog")

    blog_title=st.text_input("Blog Title")

    #keyword input
    keywords = st.text_input("Keywords (comma-separated)")

    #find num keyword
    num_words = st.slider("Number of Words", min_value = 250, max_value = 750, step = 250)

    #num images
    num_images = st.number_input("Number of Images", min_value = 0, max_value = 10, step = 1)


    #outline generation with f string for simplicity
    prompt_parts = [
        f"generate a comprehensive, engaging blog post relevant to the given title \"{blog_title}\""

    ]
    response = model.generate_content(prompt_parts)
    #generation 
    submit_button = st.button("Generate Blog")

if submit_button:
    st.write(response.text)
