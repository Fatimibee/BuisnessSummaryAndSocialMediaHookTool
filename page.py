import streamlit as st
from task import main

# Streamlit app to generate buisness summary and social media hooks based on a website URL input by the user. 
def runApp():

    # Set the title and description of the Streamlit app

    st.title(" Business Summary & Social Media Hooks Generator")
    st.write("Enter a website URL to get a professional business summary and engaging social media hooks.")

    # Input field for the user to enter a website URL

    url = st.text_input("Website URL", placeholder="https://www.example.com")


    # Button to trigger the generation process. When clicked, it calls the main function with the provided URL and displays the results in JSON format. If the URL is invalid or if there is an error during processing, it shows an appropriate error message.
    
    if st.button("Generate"):
        if url:
            with st.spinner("Processing..."):
                result = main(url)
                if result:
                    st.success("Generation complete!")
                    st.json(result)

        else:
            st.error("Please enter a valid URL.")

if __name__ == "__main__":
    runApp()
