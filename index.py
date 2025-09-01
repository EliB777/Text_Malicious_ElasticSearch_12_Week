from elasticsearch import Elasticsearch

es = Elasticsearch("http://localhost:9200")

index_name = "malicious_texts"

# מיפוי של האינדקס
mapping = {
    "mappings": {
        "properties": {
            "text": {"type": "text"},
            "created_at": {"type": "date"},
            "is_antisemitic": {"type": "integer"},
            "sentiment": {"type": "keyword"},         # מראש
            "weapons": {"type": "keyword"},           # מראש
            "weapons_count": {"type": "integer"}      # מראש
        }
    }
}

# יצירה של האינגקס
if not es.indices.exists(index=index_name):
    es.indices.create(index=index_name, body=mapping)
    print(f"Index '{index_name}' created.")
else:
    print(f"Index '{index_name}' already exists.")
