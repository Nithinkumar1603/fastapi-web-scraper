from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
import requests
from bs4 import BeautifulSoup
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS (for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Home route
@app.get("/")
def home():
    return {"message": "GEO Audit API is running successfully 🚀"}

# Request model
class URLRequest(BaseModel):
    url: HttpUrl


# Extract webpage data
def extract_data(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code != 200:
            raise HTTPException(status_code=400, detail="Invalid URL or blocked request")

        soup = BeautifulSoup(response.text, 'html.parser')

        # Title
        title = soup.title.string.strip() if soup.title else "No title"

        # Meta description
        meta = soup.find("meta", attrs={"name": "description"})
        description = meta["content"].strip() if meta and meta.get("content") else "No description"

        # Headings
        headings = [h.get_text(strip=True) for h in soup.find_all(["h1", "h2", "h3"])]

        # Image
        img = soup.find("img")
        image_url = img["src"] if img and img.get("src") else "No image"

        return title, description, headings, image_url

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error fetching URL: {str(e)}")


# Generate JSON-LD
def generate_schema(title, description, url):

    if "product" in title.lower():
        schema_type = "Product"
    elif "blog" in title.lower() or "article" in description.lower():
        schema_type = "Article"
    else:
        schema_type = "Organization"

    schema = {
        "@context": "https://schema.org",
        "@type": schema_type,
        "name": title,
        "description": description,
        "url": url
    }

    if schema_type == "Article":
        schema["headline"] = title

    elif schema_type == "Product":
        schema["brand"] = {
            "@type": "Brand",
            "name": "Example Brand"
        }

    elif schema_type == "Organization":
        schema["logo"] = "https://example.com/logo.png"

    return schema


# API endpoint
@app.post("/geo-audit")
def geo_audit(request: URLRequest):
    title, description, headings, image = extract_data(request.url)
    schema = generate_schema(title, description, request.url)

    return {
        "page_info": {
            "title": title,
            "meta_description": description,
            "image": image
        },
        "content_analysis": {
            "headings": headings
        },
        "geo_recommendation": {
            "json_ld": schema
        }
    }