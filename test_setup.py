import sys
import os

# Add src to path so we can import sandstorm package
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

try:
    from sandstorm.database.factory import get_vector_db
    import ollama
    print("✅ Imports successful!")
except ImportError as e:
    print(f"❌ Import Error: {e}")
    sys.exit(1)

def test_infra():
    print("\n--- Testing Infrastructure ---")
    
    # Test ChromaDB via our new client
    try:
        db = get_vector_db()
        db.add_documents(
            documents=["The ritual happens at midnight."],
            metadatas=[{"event": "ritual"}],
            ids=["plot_001"]
        )
        results = db.query("When is the ritual?")
        print(f"ChromaDB Result: {results[0]['content']}")
        print("✅ ChromaDB connection functional!")
    except Exception as e:
        print(f"❌ ChromaDB Error: {e}")

    # Test Ollama
    try:
        models = ollama.list()
        print(f"Ollama Models Found: {[m['model'] for m in models['models']]}")
        print("✅ Ollama reachable!")
    except Exception as e:
        print(f"❌ Ollama Error: {e}")

if __name__ == "__main__":
    test_infra()
