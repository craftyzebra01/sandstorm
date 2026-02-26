from sandstorm.database.chroma_client import ChromaDBClient

def get_vector_db() -> ChromaDBClient:
    """
    Factory function to return the configured Vector DB client.
    Easily swap 'ChromaDBClient' for another implementation here.
    """
    return ChromaDBClient(host="localhost", port=9876)

if __name__ == "__main__":
    # Example usage:
    db = get_vector_db()
    
    # Adding lore
    print("Ingesting lore...")
    db.add_documents(
        documents=["Elara is a rogue from the Shadow Isles.", "The Shadow Isles are covered in eternal mist."],
        metadatas=[{"type": "character"}, {"type": "location"}],
        ids=["char_001", "loc_001"]
    )
    
    # Querying lore
    print("Querying context for 'Who is Elara?'...")
    results = db.query("Who is Elara?")
    for res in results:
        print(f"Found: {res['content']} (Metadata: {res['metadata']})")
