#!/usr/bin/env python3
"""
Document Analyzer using LLMware
A simple project demonstrating document parsing, analysis, and text processing capabilities
"""

import os
from pathlib import Path
from llmware.library import Library
from llmware.retrieval import Query
from llmware.parsers import Parser
from llmware.models import ModelCatalog

def main():
    print("🔍 Document Analyzer using LLMware")
    print("=" * 50)
    
    # Create a library for document management
    library_name = "document_analysis_lib"
    print(f"📚 Creating library: {library_name}")
    
    library = Library().create_new_library(library_name)
    
    # Get documents directory path
    documents_path = Path("documents")
    
    if not documents_path.exists():
        print("❌ Documents directory not found!")
        return
    
    # Add documents to library
    print(f"📄 Adding documents from {documents_path}...")
    
    # Add all files from the documents folder
    parsing_output = library.add_files(str(documents_path))
    file_count = len(list(documents_path.glob("*.txt")))
    
    print(f"✅ Added {file_count} documents to library")
    
    # Demonstrate document parsing
    print("\n🔎 Parsing and Analyzing Documents:")
    print("-" * 40)
    
    for file_path in documents_path.glob("*.txt"):
        print(f"\n📖 Analyzing: {file_path.name}")
        
        # Read and analyze file content directly
        with open(file_path, 'r', encoding='utf-8') as f:
            text_content = f.read()
        
        # Extract basic information
        word_count = len(text_content.split())
        char_count = len(text_content)
        
        print(f"   📊 Word count: {word_count}")
        print(f"   📊 Character count: {char_count}")
        
        # Find sentences containing specific keywords
        keywords = ['AI', 'technology', 'computing', 'machine learning']
        found_keywords = []
        
        for keyword in keywords:
            if keyword.lower() in text_content.lower():
                found_keywords.append(keyword)
        
        if found_keywords:
            print(f"   🔑 Keywords found: {', '.join(found_keywords)}")
        
        # Extract first few sentences as summary preview
        sentences = text_content.split('.')[:3]
        preview = '. '.join(s.strip() for s in sentences if s.strip()) + '.'
        if len(preview) > 200:
            preview = preview[:200] + "..."
        
        print(f"   📝 Preview: {preview}")
    
    # Demonstrate query functionality
    print(f"\n🔍 Querying Library:")
    print("-" * 40)
    
    query_engine = Query(library)
    
    # Sample queries
    queries = [
        "artificial intelligence",
        "cloud computing",
        "machine learning",
        "technology trends"
    ]
    
    for query_text in queries:
        print(f"\n🔎 Query: '{query_text}'")
        results = query_engine.text_query(query_text, result_count=3)
        
        if results:
            print(f"   ✅ Found {len(results)} relevant passages:")
            for i, result in enumerate(results[:2], 1):  # Show top 2 results
                text_snippet = result.get('text', '')[:100] + "..."
                print(f"   {i}. {text_snippet}")
        else:
            print("   ❌ No results found")
    
    # Generate summary statistics
    print(f"\n📈 Library Statistics:")
    print("-" * 40)
    library_card = library.get_library_card()
    
    print(f"   📚 Total documents: {library_card.get('documents', 0)}")
    print(f"   📄 Total blocks: {library_card.get('blocks', 0)}")
    print(f"   💾 Library size: {library_card.get('total_kb', 0)} KB")
    
    print(f"\n✨ Analysis Complete!")
    print("=" * 50)

def list_available_models():
    """List available LLMware models"""
    print("\n🤖 Available LLMware Models:")
    print("-" * 40)
    
    try:
        # Get model catalog
        models = ModelCatalog().list_all_models()
        
        if models:
            for model in models[:5]:  # Show first 5 models
                model_name = model.get('model_name', 'Unknown')
                model_type = model.get('model_family', 'Unknown')
                print(f"   • {model_name} ({model_type})")
        else:
            print("   No models found in catalog")
            
    except Exception as e:
        print(f"   ❌ Error accessing model catalog: {e}")

if __name__ == "__main__":
    try:
        main()
        list_available_models()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nTip: Make sure you have documents in the 'documents' folder and llmware is properly installed.")