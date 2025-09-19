import streamlit as st
from scrape import scrape_website
from parse import parse_with_ollama
from csv_export import parse_extracted_data_to_csv, create_csv_download_button, preview_csv_data
import validators
import time

# Page configuration
st.set_page_config(
    page_title="AI Web Scraper",
    page_icon="🤖",
    layout="wide"
)

# Main title and description
st.title("🤖 AI Web Scraper")
st.markdown("""Extract specific information from any website using AI. 
Simply enter a URL and describe what information you want to extract.""")

# Create two columns for better layout
col1, col2 = st.columns([2, 1])

with col1:
    # URL input
    url = st.text_input(
        "Enter website URL:", 
        placeholder="https://example.com",
        help="Enter the full URL of the website you want to scrape"
    )

with col2:
    # Add some spacing
    st.write("")
    st.write("")
    # Validation indicator
    if url:
        if validators.url(url):
            st.success("Valid URL")
        else:
            st.error("Invalid URL")

# Parse description input
parse_description = st.text_area(
    "What information do you want to extract?",
    placeholder="Example: Extract all product names and prices, or Find all contact information, or Get all article titles and authors",
    help="Describe in detail what specific information you want the AI to extract from the website",
    height=100
)

# Advanced options in an expander
with st.expander("Advanced Options"):
    show_raw_content = st.checkbox("Show raw scraped content", value=False)
    chunk_info = st.checkbox("Show chunk processing info", value=False)

# Action button
if st.button("Scrape and Analyze", type="primary", use_container_width=True):
    # Validation
    if not url:
        st.error("Please enter a website URL")
    elif not validators.url(url):
        st.error("Please enter a valid URL (including http:// or https://)")
    elif not parse_description.strip():
        st.error("Please describe what information you want to extract")
    else:
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # Step 1: Scraping
            status_text.text("Scraping website...")
            progress_bar.progress(20)
            
            scraped_chunks = scrape_website(url)
            
            if scraped_chunks is None:
                st.error("Failed to scrape the website. Please check the URL and try again.")
            else:
                progress_bar.progress(50)
                status_text.text("🤖 Analyzing content with AI...")
                
                # Show chunk info if requested
                if chunk_info:
                    st.info(f"Content split into {len(scraped_chunks)} chunks for processing")
                
                # Step 2: AI Analysis
                with st.spinner("AI is analyzing the content..."):
                    parsed_result = parse_with_ollama(scraped_chunks, parse_description)
                
                progress_bar.progress(100)
                status_text.text("Analysis complete!")
                
                # Display results
                st.markdown("---")
                st.subheader("Extracted Information")
                
                if parsed_result.startswith("Error:") or parsed_result.startswith("No relevant"):
                    st.warning(parsed_result)
                else:
                    st.success("Information successfully extracted!")
                    st.markdown(parsed_result)
                    
                    # CSV Export Section
                    st.markdown("---")
                    st.subheader("Export Options")
                    
                    # Create two columns for export options
                    export_col1, export_col2 = st.columns([1, 1])
                    
                    with export_col1:
                        # Option to preview data structure
                        if st.button("Preview CSV Structure", help="See how your data will be structured in CSV format"):
                            try:
                                df = parse_extracted_data_to_csv(parsed_result, parse_description)
                                st.session_state['csv_data'] = df
                                st.session_state['show_preview'] = True
                            except Exception as e:
                                st.error(f"Error creating CSV preview: {str(e)}")
                    
                    with export_col2:
                        # Direct CSV download
                        try:
                            df = parse_extracted_data_to_csv(parsed_result, parse_description)
                            create_csv_download_button(df, "ai_scraped_data")
                        except Exception as e:
                            st.error(f"Error preparing CSV download: {str(e)}")
                    
                    # Show preview if requested
                    if st.session_state.get('show_preview', False) and 'csv_data' in st.session_state:
                        st.markdown("---")
                        preview_csv_data(st.session_state['csv_data'])
                        
                        # Clear preview button
                        if st.button("Hide Preview"):
                            st.session_state['show_preview'] = False
                            if 'csv_data' in st.session_state:
                                del st.session_state['csv_data']
                
                # Show raw content if requested
                if show_raw_content:
                    st.markdown("---")
                    st.subheader("Raw Scraped Content")
                    
                    for i, chunk in enumerate(scraped_chunks, 1):
                        with st.expander(f"Content Chunk {i} ({len(chunk)} characters)"):
                            st.text(chunk[:1000] + "..." if len(chunk) > 1000 else chunk)
                
                # Clear progress indicators
                progress_bar.empty()
                status_text.empty()
                
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
            progress_bar.empty()
            status_text.empty()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Built with Streamlit, Selenium & Ollama AI • 
    Make sure Ollama is running with llama3.2 model</p>
</div>
""", unsafe_allow_html=True)
