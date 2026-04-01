# 🚀 GEO Audit API – Villion Assessment

## 📌 Project Overview

This project is a mini GEO (Generative Engine Optimization) audit tool built using FastAPI. It takes a webpage URL as input, extracts key SEO-related content, and generates a structured JSON-LD schema recommendation to improve AI search visibility.

The goal is to simulate how platforms like Villion help websites become more discoverable in AI-powered search engines such as ChatGPT, Google AI, and Perplexity.

---

## ⚙️ Tech Stack

* Python
* FastAPI
* BeautifulSoup (Web Scraping)
* Requests (HTTP Handling)
* Pydantic (Validation)

---

## 🏗️ Architecture Overview

User → FastAPI Endpoint → Web Scraper → Data Extraction → Schema Generator → JSON Response

---

## 🔍 Features

* Accepts public webpage URL
* Extracts:

  * Page Title
  * Meta Description
  * Headings (H1, H2, H3)
  * Image URL
* Generates JSON-LD schema for GEO optimization
* Handles invalid URLs and errors gracefully

---

## 🧠 Design Decision Log

### 1. Why FastAPI?

FastAPI was chosen because it is lightweight, fast, and provides automatic API documentation (Swagger UI), which helps in quick testing and demonstration.

---

### 2. Why BeautifulSoup instead of Playwright?

BeautifulSoup was used for simplicity and speed in parsing static HTML content.
Playwright could be used for JavaScript-heavy websites but was avoided to keep the prototype lightweight.

---

### 3. Rule-based vs LLM approach

A rule-based approach was used to generate JSON-LD schema:

* If page contains "product" → Product schema
* If blog/article content → Article schema
* Else → Organization schema

This ensures fast and deterministic results.

👉 LLM could be used for:

* Better schema accuracy
* Context understanding
* Multi-page summarization

---

### 4. Error Handling

* Added request headers to avoid scraping blocks
* Used timeout for reliability
* Validated URLs using Pydantic (HttpUrl)

---

## ⚠️ Limitations

* Does not support JavaScript-rendered websites
* Schema detection is basic (rule-based only)
* Image extraction may not always be accurate
* Only single-page analysis supported

---

## 🚀 Future Improvements

* Use Playwright for dynamic content scraping
* Integrate LLM for smarter schema generation
* Add multi-page crawling support
* Parallel processing for large websites
* Store results in database

---

## 🧪 How to Run

### 1. Install dependencies

pip install -r requirements.txt

### 2. Run server

python -m uvicorn main:app --reload

### 3. Open API

http://127.0.0.1:8000/docs

---

## 📊 Example Request

{
"url": "https://www.wikipedia.org"
}

---

## 📈 Output Example

* Title
* Meta Description
* Headings
* Image URL
* JSON-LD Schema

---

## 🎯 Conclusion

This project demonstrates how structured data and GEO techniques can improve AI search visibility. It highlights practical backend development, scraping, and schema generation aligned with Villion’s product vision.
