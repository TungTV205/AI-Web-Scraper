# 🤖 AI Web Scraper

A powerful web scraping tool that combines Selenium automation with AI-powered content extraction using Ollama's llama3.2 model. Extract specific information from any website by simply describing what you want to find.

## ✨ Features

- **🌐 Universal Web Scraping**: Scrape any website using Selenium WebDriver
- **🧠 AI-Powered Extraction**: Use natural language to describe what information you want to extract
- **📊 Smart Data Structuring**: Automatically organizes extracted data into structured formats
- **📄 CSV Export**: Export results to CSV with intelligent data parsing
- **🎯 Chunk Processing**: Handles large web pages by splitting content into manageable chunks
- **👀 Real-time Preview**: Preview your data structure before downloading
- **🔧 Advanced Options**: Show raw scraped content and processing information
- **💻 User-Friendly Interface**: Clean Streamlit web interface

## 🔧 Technology Stack

- **Frontend**: Streamlit
- **Web Scraping**: Selenium WebDriver + ChromeDriver
- **HTML Parsing**: BeautifulSoup4
- **AI Processing**: LangChain + Ollama (llama3.2)
- **Data Processing**: Pandas
- **Environment**: Python 3.10

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

1. **Python 3.10** or higher
2. **Conda** (Anaconda or Miniconda)
3. **Ollama** with llama3.2 model
4. **Chrome Browser** (for ChromeDriver)

### Installing Ollama and llama3.2

1. Install Ollama from [https://ollama.ai](https://ollama.ai)
2. Pull the llama3.2 model:
   ```bash
   ollama pull llama3.2
   ```
3. Verify the model is running:
   ```bash
   ollama list
   ```

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd AI_Scraper
   ```

2. **Create and activate the conda environment**:
   ```bash
   conda env create -f environment.yml
   conda activate Crawl_Data
   ```

3. **Download ChromeDriver**:
   - Download ChromeDriver from [https://chromedriver.chromium.org](https://chromedriver.chromium.org)
   - Place `chromedriver.exe` in the project root directory
   - Ensure it matches your Chrome browser version

4. **Verify Ollama is running**:
   ```bash
   ollama serve
   ```
   Keep this running in a separate terminal.

## 🎯 Usage

1. **Start the application**:
   ```bash
   streamlit run main.py
   ```

2. **Open your browser** and navigate to the displayed URL (usually `http://localhost:8501`)

3. **Use the interface**:
   - Enter the website URL you want to scrape
   - Describe what information you want to extract (e.g., "Extract all product names and prices")
   - Click "Scrape and Analyze"
   - Preview and download results as CSV

## 📝 Example Use Cases

### E-commerce Scraping
```
URL: https://example-store.com
Description: Extract product names, prices, and ratings
```

### News Article Extraction
```
URL: https://news-website.com
Description: Get article titles, authors, and publication dates
```

### Contact Information
```
URL: https://company-website.com
Description: Find all email addresses and phone numbers
```

### Real Estate Listings
```
URL: https://property-site.com
Description: Extract property addresses, prices, and square footage
```

## 🏗️ Project Structure

```
AI_Scraper/
├── main.py              # Streamlit web interface
├── scrape.py            # Web scraping logic with Selenium
├── parse.py             # AI processing with Ollama
├── csv_export.py        # Data structuring and CSV export
├── environment.yml      # Conda environment configuration
├── chromedriver.exe     # ChromeDriver executable (not in git)
├── .gitignore          # Git ignore rules
└── __pycache__/        # Python cache (not in git)
```

## 🔧 Configuration

### Advanced Options

The application includes advanced options accessible through the interface:

- **Show raw scraped content**: View the cleaned HTML content before AI processing
- **Show chunk processing info**: Display information about how content is split for processing

### Environment Variables

You can customize the following by modifying the code:

- **Chunk size**: Default 6000 characters (modify in `scrape.py`)
- **AI model**: Default llama3.2 (modify in `parse.py`)
- **WebDriver options**: Headless mode, timeouts (modify in `scrape.py`)

## 📊 Data Export Features

The tool automatically structures extracted data based on detected patterns:

- **List format**: Converts bullet points and numbered lists
- **Key-value pairs**: Organizes colon-separated data
- **Table format**: Processes pipe-separated tabular data
- **Metadata**: Adds extraction timestamp and query description

## 🐛 Troubleshooting

### Common Issues

1. **"AI model not available"**:
   - Ensure Ollama is running: `ollama serve`
   - Verify llama3.2 model is installed: `ollama list`

2. **ChromeDriver errors**:
   - Update ChromeDriver to match your Chrome version
   - Ensure chromedriver.exe is in the project root

3. **Website loading issues**:
   - Some websites block automated access
   - Try increasing the sleep time in `scrape.py`
   - Check if the website requires authentication

4. **Memory issues with large websites**:
   - Reduce chunk size in `split_dom_content()`
   - The tool automatically splits content into manageable pieces

## 🔒 Security & Ethics

- **Respect robots.txt**: Always check website's robots.txt file
- **Rate limiting**: The tool includes delays to avoid overwhelming servers
- **Legal compliance**: Ensure you have permission to scrape target websites
- **Data privacy**: Be mindful of personal data in scraped content

## 🚀 Performance Tips

1. **Optimize chunk size**: Smaller chunks = faster processing, larger chunks = better context
2. **Use specific descriptions**: More detailed extraction descriptions yield better results
3. **Monitor Ollama performance**: Ensure sufficient RAM for the AI model
4. **Browser resources**: Close unnecessary browser tabs when using ChromeDriver

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and test thoroughly
4. Commit your changes: `git commit -am 'Add feature'`
5. Push to the branch: `git push origin feature-name`
6. Submit a pull request

## 📄 License

This project is open source. Please ensure you comply with the licenses of all dependencies and respect website terms of service when scraping.

## 🆘 Support

If you encounter issues:

1. Check the troubleshooting section above
2. Verify all prerequisites are installed correctly
3. Check Ollama logs for AI-related issues
4. Review browser console for JavaScript errors

## 🔮 Future Enhancements

Potential improvements for future versions:

- Support for additional AI models (OpenAI, Claude, etc.)
- Built-in proxy support for accessing restricted websites
- Scheduled scraping capabilities
- Database integration for storing results
- API endpoint for programmatic access
- Support for JavaScript-heavy single-page applications
- Batch URL processing
- Custom output formats (JSON, XML, etc.)

---

**Built with ❤️ using Streamlit, Selenium & Ollama AI**

*Make sure Ollama is running with llama3.2 model before using the application.*