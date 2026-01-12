"""Vector search and embeddings for KB articles using ChromaDB and local models."""
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Optional
from config import Config
from kb_manager import KBArticle, KBArticleManager


class VectorSearch:
    """Handle vector embeddings and similarity search using local models."""
    
    def __init__(self):
        # Initialize local embedding model
        self.embedding_model = SentenceTransformer(
            Config.EMBEDDING_MODEL,
            cache_folder=str(Config.MODELS_DIR)
        )
        
        # Initialize ChromaDB
        self.chroma_client = chromadb.PersistentClient(
            path=str(Config.CHROMA_PERSIST_DIR)
        )
        
        # Get or create collection
        self.collection = self.chroma_client.get_or_create_collection(
            name="kb_articles",
            metadata={"hnsw:space": "cosine"}
        )
        
        self.kb_manager = KBArticleManager()
    
    def _get_embedding(self, text: str) -> List[float]:
        """Generate embeddings using local sentence-transformers model."""
        try:
            embedding = self.embedding_model.encode(text, convert_to_tensor=False)
            return embedding.tolist()
        except Exception as e:
            print(f"Error generating embedding: {e}")
            return []
    
    def _chunk_text(self, text: str, chunk_size: int = Config.CHUNK_SIZE,
                    overlap: int = Config.CHUNK_OVERLAP) -> List[str]:
        """Split text into overlapping chunks."""
        if len(text) <= chunk_size:
            return [text]
        
        chunks = []
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - overlap
        
        return chunks
    
    def index_article(self, article: KBArticle) -> bool:
        """Index a KB article for vector search."""
        try:
            # Combine title and content for better context
            full_text = f"{article.title}\n\n{article.content}"
            
            # Chunk the content
            chunks = self._chunk_text(full_text)
            
            # Generate embeddings and store
            for i, chunk in enumerate(chunks):
                embedding = self._get_embedding(chunk)
                if not embedding:
                    continue
                
                chunk_id = f"{article.article_id}_chunk_{i}"
                
                self.collection.add(
                    ids=[chunk_id],
                    embeddings=[embedding],
                    documents=[chunk],
                    metadatas=[{
                        "article_id": article.article_id,
                        "title": article.title,
                        "category": article.category,
                        "chunk_index": i,
                        "tags": ",".join(article.tags)
                    }]
                )
            
            return True
        except Exception as e:
            print(f"Error indexing article: {e}")
            return False
    
    def search(self, query: str, n_results: int = Config.MAX_RESULTS,
               category_filter: Optional[str] = None) -> List[Dict]:
        """Search for relevant KB articles."""
        try:
            # Generate query embedding
            query_embedding = self._get_embedding(query)
            if not query_embedding:
                return []
            
            # Build where clause for filtering
            where_clause = None
            if category_filter:
                where_clause = {"category": category_filter}
            
            # Search in ChromaDB
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results * 2,  # Get more to deduplicate
                where=where_clause
            )
            
            # Deduplicate by article_id and enrich with full article data
            seen_articles = set()
            search_results = []
            
            for i, article_id in enumerate(results['metadatas'][0]):
                aid = article_id['article_id']
                if aid in seen_articles:
                    continue
                
                seen_articles.add(aid)
                
                # Get full article
                article = self.kb_manager.get_article(aid)
                if article:
                    search_results.append({
                        "article_id": aid,
                        "title": article.title,
                        "category": article.category,
                        "content_preview": article.content[:200] + "...",
                        "full_content": article.content,
                        "relevance_score": 1 - results['distances'][0][i],  # Convert distance to similarity
                        "tags": article.tags
                    })
                
                if len(search_results) >= n_results:
                    break
            
            return search_results
        except Exception as e:
            print(f"Error searching: {e}")
            return []
    
    def reindex_all_articles(self) -> int:
        """Reindex all active articles in the vector database."""
        count = 0
        articles = self.kb_manager.list_articles(status="active")
        
        # Clear existing collection
        self.chroma_client.delete_collection("kb_articles")
        self.collection = self.chroma_client.get_or_create_collection(
            name="kb_articles",
            metadata={"hnsw:space": "cosine"}
        )
        
        for article_meta in articles:
            article = self.kb_manager.get_article(article_meta['id'])
            if article and self.index_article(article):
                count += 1
                print(f"Indexed: {article.title}")
        
        return count
