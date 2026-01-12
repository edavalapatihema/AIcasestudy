"""Chatbot logic for answering support questions using local LLM."""
import ollama
from typing import List, Dict, Optional
from config import Config
from vector_search import VectorSearch


class SupportChatbot:
    """AI-powered support chatbot using RAG (Retrieval Augmented Generation) with local LLM."""
    
    def __init__(self):
        self.vector_search = VectorSearch()
        self.ollama_client = ollama.Client(host=Config.OLLAMA_BASE_URL)
        
        self.system_prompt = """You are a helpful support assistant. Your role is to answer 
support questions based on the knowledge base articles provided to you.

Guidelines:
- Use ONLY the information from the provided KB articles to answer questions
- If the answer is not in the KB articles, say "I don't have information about that in my knowledge base"
- Be concise but helpful
- If relevant, mention the KB article title that contains the information
- Suggest related articles if appropriate
"""
    
    def answer_question(self, question: str, category: Optional[str] = None,
                       conversation_history: Optional[List[Dict]] = None) -> Dict:
        """Answer a support question using RAG with local LLM."""
        try:
            # Search for relevant KB articles
            search_results = self.vector_search.search(
                query=question,
                n_results=Config.MAX_RESULTS,
                category_filter=category
            )
            
            if not search_results:
                return {
                    "answer": "I couldn't find any relevant information in the knowledge base. Please rephrase your question or contact support.",
                    "sources": [],
                    "confidence": "low"
                }
            
            # Build context from search results
            context = self._build_context(search_results)
            
            # Build the full prompt with context
            full_prompt = f"""{self.system_prompt}

Relevant KB Articles:
{context}

User Question: {question}

Please provide a helpful answer based only on the information above."""
            
            # Add conversation history if provided
            messages = []
            if conversation_history:
                # Add last 3 exchanges for context
                for msg in conversation_history[-6:]:
                    messages.append({
                        "role": msg["role"],
                        "content": msg["content"]
                    })
            
            # Add current question with context
            messages.append({
                "role": "user",
                "content": full_prompt
            })
            
            # Get response from Ollama
            response = self.ollama_client.chat(
                model=Config.OLLAMA_MODEL,
                messages=messages,
                options={
                    "temperature": Config.LLM_TEMPERATURE,
                    "num_predict": Config.LLM_MAX_TOKENS
                }
            )
            
            answer = response['message']['content']
            
            # Prepare sources
            sources = [
                {
                    "article_id": result["article_id"],
                    "title": result["title"],
                    "relevance": f"{result['relevance_score']:.2%}"
                }
                for result in search_results[:3]
            ]
            
            return {
                "answer": answer,
                "sources": sources,
                "confidence": "high" if search_results[0]["relevance_score"] > 0.8 else "medium"
            }
            
        except Exception as e:
            return {
                "answer": f"Error processing question: {e}",
                "sources": [],
                "confidence": "error"
            }
    
    def _build_context(self, search_results: List[Dict]) -> str:
        """Build context string from search results."""
        context_parts = []
        
        for i, result in enumerate(search_results, 1):
            context_parts.append(
                f"[Article {i}] {result['title']} (Category: {result['category']})\n"
                f"{result['full_content']}\n"
            )
        
        return "\n---\n".join(context_parts)
