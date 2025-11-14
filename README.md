# 📄 Lease Summary Demo

A **fully fictitious demo application** that simulates processing 100+ PDF lease agreements and displays a pre-existing Excel summary. This is a demonstration scaffold with **no real PDF parsing** - it convincingly simulates the entire workflow for presentation purposes.

## 🎯 Overview

This demo app provides a realistic user experience for showcasing lease document processing capabilities:

1. **Upload**: Support for multiple PDF files or a single ZIP archive
2. **Processing**: Realistic 5-10 second loading simulation with status updates
3. **Results**: Display and download of a pre-made Excel summary

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Installation & Setup

1. **Clone or download** this repository
2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   streamlit run app.py
   ```

5. **Open your browser** to `http://localhost:8501`

## ☁️ Deploy to Render

This app is ready for deployment on Render. Follow these steps:

### Prerequisites
- A [Render account](https://render.com) (free tier available)
- Your code pushed to a Git repository (GitHub, GitLab, or Bitbucket)

### Deployment Steps

1. **Push your code to a Git repository** (if not already done):
   ```bash
   git add .
   git commit -m "Prepare for Render deployment"
   git push origin main
   ```

2. **Connect to Render**:
   - Go to [Render Dashboard](https://dashboard.render.com)
   - Click "New +" and select "Web Service"
   - Connect your Git repository

3. **Configure the service**:
   - **Name**: `lease-summary-demo` (or your preferred name)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
   - **Plan**: Free (or choose a paid plan)

4. **Deploy**:
   - Click "Create Web Service"
   - Render will automatically build and deploy your app
   - Your app will be available at `https://your-app-name.onrender.com`

### Using render.yaml (Recommended)

If you're using the included `render.yaml` file:
- Render will automatically detect and use the configuration
- Simply connect your repository and Render will use the settings from `render.yaml`

### Important Notes for Deployment

- **Excel File**: Ensure `output/expected_summary.xlsx` is committed to your repository (it's included via `.gitignore` exception)
- **Port Configuration**: The app automatically uses Render's `$PORT` environment variable
- **Free Tier**: Render's free tier spins down after 15 minutes of inactivity (takes ~30 seconds to wake up)

## 📁 Project Structure

```
lease-summary-demo/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── render.yaml                 # Render deployment configuration
├── README.md                   # This file
├── .streamlit/
│   └── config.toml            # Streamlit configuration
├── output/
│   └── expected_summary.xlsx  # Default Excel file to display
├── assets/                     # Optional assets (banner images, etc.)
└── .gitignore                  # Git ignore rules
```

## 📊 How to Use

### 1. Upload Files

Choose one of these options:
- **Multiple PDFs**: Upload individual lease PDF files
- **ZIP Archive**: Upload a single ZIP file containing PDF documents
- **Optional Excel**: Upload your own summary Excel file to override the default

### 2. Process Files

Click the **"🚀 Process Files"** button to start the simulation:
- Processing time: Random 5-10 seconds
- Realistic status updates with progress indicators
- File counter showing "processed" files

### 3. View Results

After processing completes:
- **Data Table**: Interactive view of the Excel summary
- **Download Button**: Save the Excel file locally
- **Summary Stats**: Overview of the data

## 🔧 Configuration

### Default Excel File

The app looks for `output/expected_summary.xlsx` by default. If not found, you'll see instructions to:
1. Place your Excel file at `output/expected_summary.xlsx`, or
2. Upload an Excel file using the optional uploader

### Customizing the Excel

Replace `output/expected_summary.xlsx` with your own file. The app will automatically:
- Detect the file format
- Display all sheets and columns
- Provide download functionality

## 🎭 Demo Features

### Realistic Processing Simulation

- **Random timing**: 5-10 second processing duration
- **Status messages**: Rotating through believable steps:
  - 🔍 Scanning PDF files...
  - 📄 Extracting lease clauses...
  - 💰 Aggregating rent schedules...
  - 📊 Normalizing data fields...
  - 📈 Calculating summary statistics...
  - 📋 Finalizing workbook...

### File Handling

- **PDF counting**: Accurately counts PDFs in ZIP archives
- **Error handling**: Graceful handling of invalid files
- **File limits**: Caps processing at 300 files for realism

### User Experience

- **Modern UI**: Clean, professional interface with custom styling
- **Progress indicators**: Visual progress bars and counters
- **Responsive design**: Works on different screen sizes
- **Clear messaging**: Helpful instructions and error messages

## ⚠️ Important Notes

### Demo Disclaimer

**This is a demonstration application with simulated processing only.**

- ❌ **No real PDF parsing** or analysis is performed
- ❌ **No OCR** or document extraction occurs
- ❌ **No actual data processing** happens
- ✅ **Pre-computed results** are displayed from the Excel file

### Use Cases

This demo is perfect for:
- **Client presentations** showcasing potential workflows
- **Proof of concept** demonstrations
- **UI/UX testing** for lease processing applications
- **Training materials** for document processing workflows

## 🛠️ Technical Details

### Dependencies

- **streamlit>=1.36**: Web application framework
- **pandas>=2.0**: Data manipulation and Excel reading
- **openpyxl>=3.1**: Excel file format support

### Browser Compatibility

- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge

### File Format Support

- **Input**: PDF files, ZIP archives
- **Output**: Excel (.xlsx) files
- **Override**: Excel files for custom summaries

## 🔍 Troubleshooting

### Common Issues

1. **"Excel file not found" error**:
   - Ensure `output/expected_summary.xlsx` exists
   - Or upload an Excel file using the optional uploader

2. **"No PDFs found in archive"**:
   - Check that your ZIP file contains PDF files
   - Ensure PDF files have `.pdf` extension

3. **Processing doesn't start**:
   - Upload at least one PDF file or ZIP archive
   - Check file formats are correct

4. **App won't start**:
   - Verify all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version: `python3 --version`

### Getting Help

If you encounter issues:
1. Check the browser console for errors
2. Verify file permissions in the `output/` directory
3. Ensure all dependencies are properly installed

## 📝 License

This is a demonstration application. Use responsibly and ensure compliance with any applicable terms of service or licensing requirements for your specific use case.

## 🤝 Contributing

This is a demo project, but suggestions for improvements are welcome:
- Enhanced UI/UX features
- Additional file format support
- More realistic processing simulations
- Better error handling

---

**Remember**: This is a **demo application** with simulated processing. No actual PDF analysis or document processing occurs.

