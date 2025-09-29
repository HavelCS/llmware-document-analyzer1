# 🧠 LLMware Document Analyzer - Web Application

A complete web-based document analysis platform built with Flask and LLMware, featuring an intuitive interface for document upload, analysis, and intelligent querying.

## ✨ Features

### 🎯 Core Functionality
- **📁 Document Upload**: Drag & drop interface for .txt, .md, and .pdf files
- **📊 Real-time Analysis**: Instant document statistics and keyword extraction
- **🔍 Smart Search**: Natural language querying with LLMware's AI capabilities
- **📈 Analytics Dashboard**: Comprehensive document library statistics
- **🤖 Model Integration**: Access to LLMware's model catalog

### 🎨 User Interface
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Modern UI/UX**: Bootstrap-based interface with custom styling
- **Interactive Elements**: Progress bars, drag & drop, real-time updates
- **Dark Mode Support**: Automatic dark mode detection
- **Toast Notifications**: User-friendly feedback system

## 🗂️ Project Structure

```
llmware-project/
├── 🌐 Web Application
│   ├── app.py                    # Flask web server
│   ├── templates/
│   │   ├── base.html            # Base template with navigation
│   │   ├── index.html           # Homepage with dashboard
│   │   ├── upload.html          # File upload interface
│   │   ├── analyze.html         # Document analysis view
│   │   └── query.html           # Search interface
│   ├── static/
│   │   ├── css/style.css        # Custom styling
│   │   └── js/main.js           # JavaScript utilities
│   └── test_app.py              # Web app testing script
├── 📱 Command Line Tool
│   └── document_analyzer.py     # Original CLI script
├── 📄 Documents & Config
│   ├── documents/               # Sample documents
│   ├── uploads/                 # Uploaded files storage
│   ├── requirements.txt         # Python dependencies
│   ├── README.md               # Original project documentation
│   └── WEB_APP_README.md       # This file
└── 🗂️ Directories
    └── scripts/                 # Additional utility scripts
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Web Application
```bash
python app.py
```

### 3. Open in Browser
Navigate to: `http://localhost:3000`

## 📱 Web Interface Guide

### 🏠 Homepage (`/`)
- **Dashboard Overview**: Real-time statistics of your document library
- **Quick Actions**: Direct access to upload and search functions
- **Feature Cards**: Overview of available functionality
- **Model Information**: Display of available LLMware models

### 📤 Upload Page (`/upload`)
- **File Upload**: Support for .txt, .md, and .pdf files (up to 16MB)
- **Drag & Drop**: Intuitive file selection interface
- **Real-time Analysis**: Immediate processing and analysis results
- **Upload History**: View recently uploaded documents

### 📊 Analysis Page (`/analyze`)
- **Document Statistics**: Comprehensive overview of all documents
- **Keyword Analysis**: Top keywords across your document library
- **Size Comparison**: Visual representation of document sizes
- **Detailed Tables**: Complete document breakdown with metadata

### 🔍 Query Page (`/query`)
- **Natural Language Search**: AI-powered document querying
- **Quick Search**: Pre-defined search buttons for common topics
- **Search History**: Track and replay previous searches
- **Result Highlighting**: Clear presentation of search results

## 🛠️ API Endpoints

### Document Management
- `GET /api/documents` - List all documents with analysis
- `POST /api/upload` - Upload and process new documents
- `GET /api/stats` - Get library statistics

### Search & Analysis
- `POST /api/query` - Perform natural language queries
- `GET /api/models` - List available LLMware models

### Example API Usage
```javascript
// Upload a document
const formData = new FormData();
formData.append('file', fileInput.files[0]);

fetch('/api/upload', {
    method: 'POST',
    body: formData
}).then(response => response.json())
  .then(data => console.log(data));

// Search documents
fetch('/api/query', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query: 'artificial intelligence' })
}).then(response => response.json())
  .then(results => console.log(results));
```

## 🎨 Customization

### Styling
- Edit `static/css/style.css` for visual customization
- CSS variables for easy theme modification
- Responsive design utilities included

### Functionality
- Modify `app.py` to add new API endpoints
- Extend templates for additional features
- Add new analysis functions in the backend

## 🧪 Testing

### Run Web App Tests
```bash
python test_app.py
```

### Manual Testing
1. Upload various document types (.txt, .md, .pdf)
2. Test search functionality with different queries
3. Verify analytics and statistics accuracy
4. Check responsive design on different screen sizes

## 🔧 Configuration

### Environment Variables
```bash
export FLASK_ENV=development  # For development mode
export FLASK_DEBUG=1         # Enable debug mode
```

### Security Settings
- Change `app.secret_key` in production
- Configure proper file upload limits
- Set up HTTPS for production deployment

## 📋 Requirements

### Python Dependencies
- **Flask**: Web framework
- **LLMware**: AI/ML document processing
- **Werkzeug**: WSGI utilities
- **Additional**: See `requirements.txt` for complete list

### Browser Support
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+

## 🚀 Deployment

### Development
```bash
python app.py
# App runs on http://localhost:3000
```

### Production
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:3000 app:app
```

## 🎯 Key Features Demonstrated

### LLMware Integration
- ✅ Document library management
- ✅ Text parsing and analysis
- ✅ Natural language querying
- ✅ Model catalog access
- ✅ Real-time processing

### Web Technologies
- ✅ Flask backend with RESTful APIs
- ✅ Responsive Bootstrap frontend
- ✅ Interactive JavaScript components
- ✅ Modern CSS with animations
- ✅ File upload with progress tracking

### User Experience
- ✅ Intuitive navigation
- ✅ Real-time feedback
- ✅ Error handling
- ✅ Mobile-friendly design
- ✅ Accessible interface

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational and demonstration purposes.

---

**Ready to analyze your documents with AI?** 🚀

Start the web application and explore the power of LLMware through an intuitive web interface!