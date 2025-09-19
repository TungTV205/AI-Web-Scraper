from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

template = (
    "You are tasked with extracting specific information from the following text content: {dom_content}. "
    "Please follow these instructions carefully: \n\n"
    "1. **Extract Information:** Only extract the information that directly matches the provided description: {parse_description}. "
    "2. **No Extra Content:** Do not include any additional text, comments, or explanations in your response. "
    "3. **Empty Response:** If no information matches the description, return an empty string ('')."
    "4. **Direct Data Only:** Your output should contain only the data that is explicitly requested, with no other text."
    "5. **Formatting:** Present the extracted information in a clear, organized format. "
    "If multiple items are found, use a consistent structure like:\n"
    "- Item Name: Value\n"
    "- Field: Details\n"
    "Or use key-value pairs separated by colons for structured data that can be easily converted to CSV format."
)

try:
    model = OllamaLLM(model="llama3.2")
except Exception as e:
    print(f"Error initializing Ollama model: {e}")
    model = None

def parse_with_ollama(dom_chunks, parse_description):
    """Parse content chunks using Ollama AI model."""
    if not model:
        return "Error: AI model not available. Please ensure Ollama is running with llama3.2 model."
    
    if not dom_chunks:
        return "Error: No content to parse."
    
    if not parse_description.strip():
        return "Error: Please provide a description of what information to extract."
    
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | model

    parsed_results = []
    successful_chunks = 0

    for i, chunk in enumerate(dom_chunks, start=1):
        try:
            print(f"Processing batch {i} of {len(dom_chunks)}...")
            
            response = chain.invoke({
                "dom_content": chunk, 
                "parse_description": parse_description
            })
            
            # Only add non-empty responses
            if response and response.strip():
                parsed_results.append(response.strip())
                successful_chunks += 1
                
        except Exception as e:
            print(f"Error processing chunk {i}: {e}")
            continue
    
    if not parsed_results:
        return "No relevant information found matching your request."
    
    print(f"Successfully processed {successful_chunks} out of {len(dom_chunks)} chunks")
    
    # Join results with clear separation
    final_result = "\n\n".join([f"Result {i+1}:\n{result}" for i, result in enumerate(parsed_results)])
    
    return final_result
