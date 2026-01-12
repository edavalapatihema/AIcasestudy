"""Knowledge Base Article model and metadata management."""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field
import json
from pathlib import Path
from config import Config


class KBArticle(BaseModel):
    """Knowledge Base Article with metadata."""
    
    article_id: str = Field(..., description="Unique identifier for the article")
    title: str = Field(..., description="Article title")
    content: str = Field(..., description="Full article content")
    category: str = Field(..., description="Article category (e.g., Technical, Billing, Account)")
    subcategory: Optional[str] = Field(None, description="Article subcategory")
    tags: List[str] = Field(default_factory=list, description="Tags for searchability")
    author: Optional[str] = Field(None, description="Article author")
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    status: str = Field(default="active", description="Article status: active, draft, archived")
    version: str = Field(default="1.0", description="Article version")
    related_ticket_ids: List[str] = Field(default_factory=list, description="Related support ticket IDs")
    
    # Additional metadata fields
    product: Optional[str] = Field(None, description="Related product")
    priority: Optional[str] = Field(None, description="Priority: low, medium, high, critical")
    views: int = Field(default=0, description="Number of times viewed")
    helpful_count: int = Field(default=0, description="Number of times marked helpful")


class KBArticleManager:
    """Manages KB articles storage and retrieval."""
    
    def __init__(self, storage_dir: Path = Config.KB_STORAGE_DIR):
        self.storage_dir = storage_dir
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        self.index_file = self.storage_dir / "index.json"
        self._load_index()
    
    def _load_index(self):
        """Load the article index."""
        if self.index_file.exists():
            with open(self.index_file, 'r') as f:
                self.index = json.load(f)
        else:
            self.index = {}
    
    def _save_index(self):
        """Save the article index."""
        with open(self.index_file, 'w') as f:
            json.dump(self.index, f, indent=2)
    
    def add_article(self, article: KBArticle) -> bool:
        """Add a new KB article."""
        try:
            article_path = self.storage_dir / f"{article.article_id}.json"
            
            # Save article to file
            with open(article_path, 'w') as f:
                json.dump(article.model_dump(), f, indent=2, default=str)
            
            # Update index
            self.index[article.article_id] = {
                "title": article.title,
                "category": article.category,
                "tags": article.tags,
                "created_at": article.created_at.isoformat(),
                "status": article.status
            }
            self._save_index()
            
            return True
        except Exception as e:
            print(f"Error adding article: {e}")
            return False
    
    def get_article(self, article_id: str) -> Optional[KBArticle]:
        """Retrieve an article by ID."""
        try:
            article_path = self.storage_dir / f"{article_id}.json"
            if not article_path.exists():
                return None
            
            with open(article_path, 'r') as f:
                data = json.load(f)
            
            return KBArticle(**data)
        except Exception as e:
            print(f"Error retrieving article: {e}")
            return None
    
    def list_articles(self, category: Optional[str] = None, 
                     status: str = "active") -> List[dict]:
        """List all articles, optionally filtered by category and status."""
        articles = []
        for article_id, metadata in self.index.items():
            if status and metadata.get("status") != status:
                continue
            if category and metadata.get("category") != category:
                continue
            articles.append({
                "id": article_id,
                **metadata
            })
        return articles
    
    def update_article(self, article_id: str, updated_article: KBArticle) -> bool:
        """Update an existing article."""
        updated_article.updated_at = datetime.now()
        return self.add_article(updated_article)
    
    def delete_article(self, article_id: str) -> bool:
        """Delete an article (archives it)."""
        try:
            article = self.get_article(article_id)
            if article:
                article.status = "archived"
                self.update_article(article_id, article)
                return True
            return False
        except Exception as e:
            print(f"Error deleting article: {e}")
            return False
