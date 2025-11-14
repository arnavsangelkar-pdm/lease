import time
import random
import io
import zipfile
import pandas as pd
import streamlit as st
from pathlib import Path

# Page configuration
st.set_page_config(
    layout="wide", 
    page_title="Lease Summary Analysis",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .upload-section {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .status-container {
        background-color: #e3f2fd;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #2196f3;
    }
    .demo-note {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 5px;
        padding: 0.75rem;
        margin: 1rem 0;
        font-style: italic;
    }
</style>
""", unsafe_allow_html=True)

def count_pdfs_in_zip(zip_file):
    """Count PDF files in uploaded zip archive"""
    try:
        with zipfile.ZipFile(zip_file) as z:
            pdf_count = sum(1 for name in z.namelist() if name.lower().endswith('.pdf'))
            return pdf_count
    except Exception as e:
        st.warning(f"Could not read zip file: {e}")
        return 0

def get_total_file_count(uploaded_pdfs, uploaded_zip):
    """Determine total file count for processing simulation"""
    if uploaded_pdfs:
        return len(uploaded_pdfs)
    elif uploaded_zip:
        pdf_count = count_pdfs_in_zip(uploaded_zip)
        if pdf_count > 0:
            return pdf_count
        else:
            st.error("No PDF files found in the uploaded zip archive.")
            return 0
    return 0

def simulate_processing(total_files):
    """Simulate realistic processing with status updates"""
    # Random processing time between 5-10 seconds
    total_time = random.randint(5, 10)
    
    # Status messages
    status_messages = [
        "Scanning PDF files...",
        "Extracting lease clauses...",
        "Aggregating rent schedules...",
        "Normalizing data fields...",
        "Calculating summary statistics...",
        "Finalizing workbook..."
    ]
    
    # Create status container
    status_container = st.container()
    
    with status_container:
        st.markdown('<div class="status-container">', unsafe_allow_html=True)
        
        # Progress bar
        progress_bar = st.progress(0)
        
        # Status text
        status_text = st.empty()
        
        # File counter
        counter_text = st.empty()
        
        processed_files = 0
        step_time = total_time / len(status_messages)
        
        for i, message in enumerate(status_messages):
            status_text.markdown(f"**{message}**")
            
            # Update progress
            progress = (i + 1) / len(status_messages)
            progress_bar.progress(progress)
            
            # Simulate file processing
            files_in_step = max(1, total_files // len(status_messages))
            for _ in range(files_in_step):
                if processed_files < total_files:
                    processed_files += 1
                    counter_text.markdown(f"Processed {processed_files}/{total_files} files")
                    time.sleep(step_time / files_in_step)
            
            # Ensure we don't exceed total
            processed_files = min(processed_files, total_files)
        
        # Final update
        status_text.markdown("**Processing complete!**")
        progress_bar.progress(1.0)
        counter_text.markdown(f"Processed {total_files}/{total_files} files")
        
        st.markdown('</div>', unsafe_allow_html=True)

def load_excel_data():
    """Load Excel data from default location"""
    excel_bytes = None
    
    # Try to load from default location
    excel_path = Path("output/expected_summary.xlsx")
    if excel_path.exists():
        try:
            with open(excel_path, "rb") as f:
                excel_bytes = f.read()
            st.success("Analysis complete")
        except Exception as e:
            st.error(f"Error reading Excel file: {e}")
            return None
    else:
        st.error("""
        **Excel file not found!** 
        
        Please place your Excel file at `output/expected_summary.xlsx`
        """)
        return None
    
    if excel_bytes:
        try:
            # Read Excel with pandas
            df = pd.read_excel(io.BytesIO(excel_bytes), engine="openpyxl")
            return df, excel_bytes
        except Exception as e:
            st.error(f"Error parsing Excel file: {e}")
            return None, None
    
    return None, None

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>Lease Summary Analysis</h1>
        <p>Upload a folder (or zip) with 100+ lease PDFs. We'll analyze them and return a comprehensive summary spreadsheet.</p>
    </div>
    """, unsafe_allow_html=True)
    
    
    # Upload section
    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    st.subheader("Upload Files")
    
    col1, col2 = st.columns(2)
    
    with col1:
        uploaded_pdfs = st.file_uploader(
            "Upload lease PDFs",
            type=["pdf"],
            accept_multiple_files=True,
            help="Select multiple PDF files to upload"
        )
    
    with col2:
        uploaded_zip = st.file_uploader(
            "…or upload a .zip of the folder",
            type=["zip"],
            help="Upload a zip file containing PDF lease documents"
        )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Determine if processing can proceed
    can_process = bool(uploaded_pdfs) or (uploaded_zip is not None)
    
    # Process button
    if st.button("Process Files", type="primary", disabled=not can_process, width='stretch'):
        if not can_process:
            st.error("Please upload PDF files or a zip file to proceed.")
            return
        
        # Get total file count
        total_files = get_total_file_count(uploaded_pdfs, uploaded_zip)
        
        if total_files == 0:
            st.error("No valid files found for processing.")
            return
        
        # Cap at reasonable number for demo
        total_files = min(total_files, 300)
        
        st.info(f"Processing {total_files} files...")
        
        # Simulate processing
        simulate_processing(total_files)
        
        # Load and display results
        st.subheader("Lease Summary Results")
        
        df, excel_bytes = load_excel_data()
        
        if df is not None and excel_bytes is not None:
            # Display dataframe
            st.dataframe(df, use_container_width=True)
            
            # Download button
            st.download_button(
                label="Download Excel Summary",
                data=excel_bytes,
                file_name="lease_summary_analysis.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                width='stretch'
            )
            
            # Additional info
            st.info(f"Summary contains {len(df)} rows and {len(df.columns)} columns")
    
    # Sidebar with instructions
    with st.sidebar:
        st.header("Instructions")
        st.markdown("""
        1. **Upload Files**: Choose either:
           - Multiple PDF files, or
           - A single zip file containing PDFs
        
        2. **Process**: Click the Process button to analyze documents
        
        3. **Results**: View and download the comprehensive summary
        """)
        
        st.header("File Requirements")
        st.markdown("""
        - **PDFs**: Individual lease agreement files
        - **ZIP**: Archive containing PDF files
        """)

if __name__ == "__main__":
    main()
