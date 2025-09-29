#!/usr/bin/env python3
"""
Flask Web Application for LLMware Document Analyzer
Provides a web interface for document analysis and querying
"""

import os
import json
from pathlib import Path
from datetime import datetime
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, jsonify, flash, redirect, url_for

# Import LLMware components
from llmware.library import Library
from llmware.retrieval import Query
from llmware.models import ModelCatalog

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'  # Change in production
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Configuration
UPLOAD_FOLDER = 'uploads'
DOCUMENTS_FOLDER = 'documents'
ALLOWED_EXTENSIONS = {'txt', 'md', 'pdf'}

# Global library instance
library = None
library_name = "webapp_document_library"

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def initialize_library():
    """Initialize or get existing library"""
    global library
    try:
        library = Library().create_new_library(library_name)
        # Add existing documents
        docs_path = Path(DOCUMENTS_FOLDER)
        if docs_path.exists():
            library.add_files(str(docs_path))
        return True
    except Exception as e:
        print(f"Error initializing library: {e}")
        return False

def analyze_document(file_path):
    """Analyze a single document and return statistics"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        word_count = len(content.split())
        char_count = len(content)
        line_count = len(content.split('\n'))
        
        # Find keywords
        keywords = ['AI', 'artificial intelligence', 'machine learning', 'technology', 
                   'computing', 'data', 'analysis', 'research', 'business']
        found_keywords = []
        
        content_lower = content.lower()
        for keyword in keywords:
            if keyword.lower() in content_lower:
                found_keywords.append(keyword)
        
        # Get preview (first 200 characters)
        preview = content[:200] + "..." if len(content) > 200 else content
        
        return {
            'word_count': word_count,
            'char_count': char_count,
            'line_count': line_count,
            'keywords': found_keywords,
            'preview': preview,
            'filename': Path(file_path).name
        }
    except Exception as e:
        return {'error': str(e)}

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/upload')
def upload_page():
    """Upload page"""
    return render_template('upload.html')

@app.route('/analyze')
def analyze_page():
    """Analysis page"""
    return render_template('analyze.html')

@app.route('/query')
def query_page():
    """Query page"""
    return render_template('query.html')

@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Handle file upload"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Add timestamp to avoid conflicts
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{filename}"
        
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        # Add to library
        global library
        if library is None:
            initialize_library()
        
        try:
            # Copy to documents folder for processing
            doc_path = os.path.join(DOCUMENTS_FOLDER, filename)
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as src, \
                 open(doc_path, 'w', encoding='utf-8') as dst:
                dst.write(src.read())
            
            # Add to library
            library.add_files(DOCUMENTS_FOLDER)
            
            # Analyze the document
            analysis = analyze_document(filepath)
            
            return jsonify({
                'message': 'File uploaded and processed successfully',
                'filename': filename,
                'analysis': analysis
            })
        
        except Exception as e:
            return jsonify({'error': f'Error processing file: {str(e)}'}), 500
    
    return jsonify({'error': 'File type not allowed'}), 400

@app.route('/api/documents')
def get_documents():
    """Get list of all documents"""
    docs = []
    
    # Check documents folder
    docs_path = Path(DOCUMENTS_FOLDER)
    if docs_path.exists():
        for file_path in docs_path.glob('*.txt'):
            analysis = analyze_document(file_path)
            docs.append(analysis)
    
    # Check uploads folder
    uploads_path = Path(UPLOAD_FOLDER)
    if uploads_path.exists():
        for file_path in uploads_path.glob('*.txt'):
            analysis = analyze_document(file_path)
            docs.append(analysis)
    
    return jsonify({'documents': docs, 'count': len(docs)})

@app.route('/api/query', methods=['POST'])
def query_documents():
    """Query documents"""
    global library
    if library is None:
        if not initialize_library():
            return jsonify({'error': 'Library not initialized'}), 500
    
    data = request.get_json()
    query_text = data.get('query', '').strip()
    
    if not query_text:
        return jsonify({'error': 'Query text is required'}), 400
    
    try:
        query_engine = Query(library)
        results = query_engine.text_query(query_text, result_count=10)
        
        formatted_results = []
        for result in results:
            formatted_results.append({
                'text': result.get('text', ''),
                'file_source': result.get('file_source', ''),
                'page_num': result.get('page_num', 0),
                'block_id': result.get('block_id', '')
            })
        
        return jsonify({
            'query': query_text,
            'results': formatted_results,
            'count': len(formatted_results)
        })
    
    except Exception as e:
        return jsonify({'error': f'Query failed: {str(e)}'}), 500

@app.route('/api/models')
def get_models():
    """Get available models"""
    try:
        models = ModelCatalog().list_all_models()
        formatted_models = []
        
        for model in models[:10]:  # Limit to first 10
            formatted_models.append({
                'name': model.get('model_name', 'Unknown'),
                'family': model.get('model_family', 'Unknown'),
                'description': model.get('description', '')
            })
        
        return jsonify({'models': formatted_models})
    
    except Exception as e:
        return jsonify({'error': f'Error fetching models: {str(e)}'}), 500

@app.route('/api/stats')
def get_stats():
    """Get library statistics"""
    global library
    if library is None:
        if not initialize_library():
            return jsonify({'error': 'Library not initialized'}), 500
    
    try:
        library_card = library.get_library_card()
        
        # Count files in directories
        docs_count = len(list(Path(DOCUMENTS_FOLDER).glob('*.txt'))) if Path(DOCUMENTS_FOLDER).exists() else 0
        uploads_count = len(list(Path(UPLOAD_FOLDER).glob('*.txt'))) if Path(UPLOAD_FOLDER).exists() else 0
        
        stats = {
            'total_documents': library_card.get('documents', 0),
            'total_blocks': library_card.get('blocks', 0),
            'library_size_kb': library_card.get('total_kb', 0),
            'documents_folder_count': docs_count,
            'uploads_folder_count': uploads_count
        }
        
        return jsonify(stats)
    
    except Exception as e:
        return jsonify({'error': f'Error getting stats: {str(e)}'}), 500

if __name__ == '__main__':
    # Initialize library on startup
    initialize_library()
    
    # Ensure directories exist
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(DOCUMENTS_FOLDER, exist_ok=True)
    
    print("🚀 Starting LLMware Document Analyzer Web App...")
    print("📂 Upload folder:", UPLOAD_FOLDER)
    print("📂 Documents folder:", DOCUMENTS_FOLDER)
    
    app.run(debug=True, host='0.0.0.0', port=3000)
