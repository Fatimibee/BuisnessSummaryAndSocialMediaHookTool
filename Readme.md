# 🌐 AI Content Automation Agent

This project is a **Basic AI Agent for Content Automation** that takes a website URL, extracts its content, and uses an LLM (Gemini) to generate:

* 📄 A **150-word professional business summary**
* 🚀 **3 engaging social media hooks**

The output is returned in a clean **JSON format**.

---

## 🧠 Tech Stack

* Python
* LangChain
* Google Gemini API
* Streamlit (for UI)
* WebBaseLoader (for web scraping)

---

## ⚙️ Features

* 🔍 Scrapes website content from a given URL
* 🤖 Uses LLM to generate structured insights
* 📦 Outputs data in JSON format
* 🌐 Simple and interactive UI using Streamlit
* ⚠️ Error handling for scraping and API failures

---

## 📁 Project Structure

```
WebMunafa/
│── task.py        # Core logic (scraping + LLM processing)
│── page.py        # Streamlit UI
│── .env           # API keys (not included in repo)
│── README.md      # Project documentation
│── model.py       # Check available model of gemini 
```

---

## 🔑 Setup Instructions

### 1️⃣ Clone the Repository

```
git clone https://github.com/Fatimibee/BuisnessSummaryAndSocialMediaHookTool
cd WebMunafa
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv venv
```

Activate it:

* Windows:

```
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```
pip install streamlit langchain langchain-community langchain-google-genai python-dotenv
```

---

### 4️⃣ Setup Environment Variables

Create a `.env` file in the root directory:

```
GOOGLE_API_KEY=your_api_key_here
USER_AGENT=Mozilla/5.0
```

---

## ▶️ How to Run

### Run Streamlit App

```
python -m streamlit run page.py
```

Then open in browser:

```
http://localhost:8501
```

---

## 📌 Usage

1. Enter a website URL
2. Click **Generate**
3. View:

   * Business Summary
   * Social Media Hooks

---

## ⚠️ Notes

* Ensure your Gemini API key has proper access enabled
* In case of API limits or downtime, retry after some time
* The script uses retry logic for handling temporary failures

---

## 🚀 Future Improvements

* Add support for multiple pages scraping
* Export results as downloadable file
* Enhance UI with better styling
* Add support for multiple LLM providers

---

## 👩‍💻 Author

Fatimi Bee
B.Tech CSE (3rd Year)
Interested in AI/ML & Web Development

---

## 🎥 Demo Preview
<p align="center">
  <img src="BuisnessSummary.gif" width="700"/>
</p>