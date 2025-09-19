import selenium.webdriver as webdriver
from selenium.webdriver.chrome.service import Service
from bs4 import BeautifulSoup
import time
import re

def clean_body_content(body_content):
    """Clean HTML content by removing scripts, styles, and other unwanted elements."""
    soup = BeautifulSoup(body_content, "html.parser")
    
    # Remove script and style elements
    for script_or_style in soup(["script", "style"]):
        script_or_style.extract()
    
    # Get text content
    cleaned_content = soup.get_text(separator="\n")
    
    # Clean up whitespace
    cleaned_content = re.sub(r'\n+', '\n', cleaned_content)
    cleaned_content = re.sub(r'\s+', ' ', cleaned_content)
    
    return cleaned_content.strip()

def split_dom_content(dom_content, max_length=6000):
    """Split DOM content into chunks for AI processing."""
    # Split by sentences to avoid cutting words
    sentences = re.split(r'(?<=[.!?])\s+', dom_content)
    
    chunks = []
    current_chunk = ""
    
    for sentence in sentences:
        # If adding this sentence would exceed max_length, start a new chunk
        if len(current_chunk) + len(sentence) > max_length and current_chunk:
            chunks.append(current_chunk.strip())
            current_chunk = sentence
        else:
            current_chunk += " " + sentence if current_chunk else sentence
    
    # Add the last chunk if it's not empty
    if current_chunk.strip():
        chunks.append(current_chunk.strip())
    
    return chunks

def scrape_website(website):
    """Scrape website and return cleaned, chunked content."""
    print('Launching chrome browser...')

    chrome_driver_path = './chromedriver.exe'
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # Run in background
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    
    try:
        driver = webdriver.Chrome(service=Service(chrome_driver_path), options=options)
        driver.get(website)
        print('Page loaded...')
        
        # Wait for page to fully load
        time.sleep(3)
        
        html = driver.page_source
        
        # Extract body content
        soup = BeautifulSoup(html, "html.parser")
        body_content = soup.body
        
        if body_content:
            body_html = str(body_content)
        else:
            body_html = html
        
        # Clean and process content
        cleaned_content = clean_body_content(body_html)
        
        print(f'Content extracted. Length: {len(cleaned_content)} characters')
        
        # Split into chunks for AI processing
        content_chunks = split_dom_content(cleaned_content)
        
        print(f'Content split into {len(content_chunks)} chunks')
        
        return content_chunks
        
    except Exception as e:
        print(f'Error scraping website: {str(e)}')
        return None
    finally:
        try:
            driver.quit()
        except:
            pass
