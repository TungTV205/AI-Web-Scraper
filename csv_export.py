import csv
import pandas as pd
import re
import io
from datetime import datetime
import streamlit as st

def parse_extracted_data_to_csv(extracted_text, parse_description):
    """
    Parse extracted text data and convert it to a structured format suitable for CSV export.
    
    Args:
        extracted_text (str): The raw extracted text from AI
        parse_description (str): Description of what was extracted to help structure the data
        
    Returns:
        pd.DataFrame: Structured data ready for CSV export
    """
    
    # Remove "Result X:" prefixes if they exist
    cleaned_text = re.sub(r'Result \d+:\n', '', extracted_text)
    
    # Split the text into sections based on double newlines
    sections = [section.strip() for section in cleaned_text.split('\n\n') if section.strip()]
    
    # Try to detect the structure of the data
    structured_data = []
    
    # Check if data looks like a list of items
    if any(line.strip().startswith(('-', '•', '*', '1.', '2.', '3.')) for line in cleaned_text.split('\n')):
        # List format detected
        for section in sections:
            lines = [line.strip() for line in section.split('\n') if line.strip()]
            for line in lines:
                # Remove list markers
                clean_line = re.sub(r'^[-•*]\s*|\d+\.\s*', '', line).strip()
                if clean_line:
                    # Try to split by common delimiters
                    if ':' in clean_line:
                        parts = clean_line.split(':', 1)
                        structured_data.append({
                            'Field': parts[0].strip(),
                            'Value': parts[1].strip() if len(parts) > 1 else ''
                        })
                    elif '-' in clean_line and len(clean_line.split('-')) == 2:
                        parts = clean_line.split('-', 1)
                        structured_data.append({
                            'Item': parts[0].strip(),
                            'Details': parts[1].strip()
                        })
                    else:
                        structured_data.append({
                            'Extracted_Data': clean_line
                        })
    
    # Check if data looks like key-value pairs
    elif ':' in cleaned_text and cleaned_text.count(':') >= 2:
        for section in sections:
            lines = [line.strip() for line in section.split('\n') if line.strip()]
            item = {}
            for line in lines:
                if ':' in line:
                    key, value = line.split(':', 1)
                    item[key.strip()] = value.strip()
                elif line and not item:  # First line might be a title
                    item['Title'] = line
            if item:
                structured_data.append(item)
    
    # Check if data looks like a table or structured format
    elif '|' in cleaned_text:
        # Table format detected
        lines = [line.strip() for line in cleaned_text.split('\n') if line.strip() and '|' in line]
        if lines:
            # Try to extract headers and data
            for line in lines:
                parts = [part.strip() for part in line.split('|') if part.strip()]
                if len(parts) >= 2:
                    if len(structured_data) == 0:
                        # Assume first row might be headers, but treat as data if not clear
                        pass
                    row_data = {}
                    for i, part in enumerate(parts):
                        row_data[f'Column_{i+1}'] = part
                    structured_data.append(row_data)
    
    # If no clear structure detected, create a simple single-column format
    if not structured_data:
        lines = [line.strip() for line in cleaned_text.split('\n') if line.strip()]
        for i, line in enumerate(lines):
            structured_data.append({
                'Item_Number': i + 1,
                'Extracted_Data': line
            })
    
    # Convert to DataFrame
    if structured_data:
        df = pd.DataFrame(structured_data)
        
        # Add metadata columns
        df.insert(0, 'Extraction_Date', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        df.insert(1, 'Query_Description', parse_description)
        
        return df
    else:
        # Fallback: create a simple DataFrame with the raw text
        return pd.DataFrame({
            'Extraction_Date': [datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
            'Query_Description': [parse_description],
            'Extracted_Data': [cleaned_text]
        })

def export_to_csv_bytes(df):
    """
    Convert DataFrame to CSV bytes for download.
    
    Args:
        df (pd.DataFrame): DataFrame to convert
        
    Returns:
        bytes: CSV data as bytes
    """
    output = io.StringIO()
    df.to_csv(output, index=False, encoding='utf-8')
    return output.getvalue().encode('utf-8')

def save_csv_file(df, filename):
    """
    Save DataFrame to CSV file.
    
    Args:
        df (pd.DataFrame): DataFrame to save
        filename (str): Filename for the CSV file
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        df.to_csv(filename, index=False, encoding='utf-8')
        return True
    except Exception as e:
        print(f"Error saving CSV file: {e}")
        return False

def create_csv_download_button(df, filename_prefix="scraped_data"):
    """
    Create a Streamlit download button for CSV export.
    
    Args:
        df (pd.DataFrame): DataFrame to download
        filename_prefix (str): Prefix for the filename
    """
    csv_bytes = export_to_csv_bytes(df)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"{filename_prefix}_{timestamp}.csv"
    
    st.download_button(
        label="📄 Download as CSV",
        data=csv_bytes,
        file_name=filename,
        mime='text/csv',
        help=f"Download the extracted data as a CSV file ({len(df)} rows)"
    )

def preview_csv_data(df, max_rows=10):
    """
    Display a preview of the CSV data in Streamlit.
    
    Args:
        df (pd.DataFrame): DataFrame to preview
        max_rows (int): Maximum number of rows to display
    """
    st.subheader("Data Preview")
    
    # Show basic info
    st.info(f"Dataset contains {len(df)} rows and {len(df.columns)} columns")
    
    # Show column names
    st.write("**Columns:**", ", ".join(df.columns.tolist()))
    
    # Show data preview
    if len(df) > max_rows:
        st.write(f"**Preview (showing first {max_rows} rows):**")
        st.dataframe(df.head(max_rows))
        st.write(f"... and {len(df) - max_rows} more rows")
    else:
        st.write("**Complete Dataset:**")
        st.dataframe(df)