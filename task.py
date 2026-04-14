from langchain_community.document_loaders import WebBaseLoader
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
import os

# Load environment variables from a .env file
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
os.environ["USER_AGENT"] = os.getenv("USER_AGENT", "Mozilla/5.0")

# Function to scrape webpage content using WebBaseLoader from langchain_community. It returns the first 2000 characters of the webpage content to avoid token limits when processing with the LLM.
def webScrape(url):
    try:
        loader = WebBaseLoader(url)
        data = loader.load()
        text = "\n".join([doc.page_content for doc in data])
        return text[:2000]  # Return the first 2000 characters to avoid token limits

    except Exception as e:
        print(f"Error loading webpage: {e}")
        return None


# Function to generate a professional business summary and engaging social media hooks based on the scraped webpage content. It uses the ChatGoogleGenerativeAI model from langchain_google_genai and formats the response as JSON using JsonOutputParser.

def generateResponse(text):
    # Initialize the ChatGoogleGenerativeAI model and the JsonOutputParser
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    parser = JsonOutputParser()
    
    # Define the prompt template with instructions for the AI assistant to generate a business summary and social media hooks based on the webpage content.
    prompt = PromptTemplate(
        input_variables=["text"],
        partial_variables={"format_instructions": parser.get_format_instructions()},
        template="""
    You are a helpful AI assistant.

    Based on the following webpage content, generate:
    1. A professional 150-word summary of the business.
    2. 3 engaging social media hooks.

    {format_instructions}

    Website Content:
    {text}
    """,
    )

    # Create a chain that combines the prompt, the LLM, and the output parser. The chain will take the webpage content as input, generate a response using the LLM, and then parse the response into JSON format.

    chain = prompt | llm | parser

   # Invoke the chain with the webpage content and return the response. If there is an error during processing, return an error message with details.

    try:
        response = chain.invoke({"text": text})
        return response
    except Exception as e:
        return {"error": "LLM processing failed", "details": str(e)}


# Main function that orchestrates the web scraping and response generation. It takes a URL as input, scrapes the webpage content, and then generates a business summary and social media hooks based on that content. If the web scraping fails, it returns an error message indicating the failure.
def main(url):
    webpage_content = webScrape(url)

    if not webpage_content:
        return {"error": "Failed to scrape website"}

    result = generateResponse(webpage_content)
    return result

