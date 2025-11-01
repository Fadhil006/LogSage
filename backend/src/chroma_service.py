"""
ChromaDB service for storing and retrieving AI-generated log insights.
Each cluster from Drain3 gets analyzed by Gemini and stored here with embeddings.
"""

import chromadb
from chromadb.config import Settings
import os
from typing import Dict, List, Optional
import json

class ChromaLogInsightsService:
    """Service to manage AI insights for log clusters using ChromaDB."""
    
    def __init__(self, persist_directory: str = "./chroma_db"):
        """
        Initialize ChromaDB client and collection.
        
        Args:
            persist_directory: Directory to persist ChromaDB data
        """
        self.persist_directory = persist_directory
        self.client = None
        self.collection = None
        
        # Ensure the directory exists
        os.makedirs(persist_directory, exist_ok=True)
        
        try:
            # Initialize ChromaDB client with persistence
            self.client = chromadb.PersistentClient(
                path=persist_directory,
                settings=Settings(
                    anonymized_telemetry=False,
                    allow_reset=True
                )
            )
            
            # Get or create collection for log insights
            self.collection = self.client.get_or_create_collection(
                name="log_cluster_insights",
                metadata={"description": "AI-generated insights for log clusters"}
            )
            print("✅ ChromaDB initialized successfully")
        except Exception as e:
            print(f"⚠️  ChromaDB initialization failed: {e}")
            print("⚠️  App will continue without ChromaDB storage (insights won't be persisted)")
            # Don't crash - let the app run without ChromaDB
            self.client = None
            self.collection = None
    
    def store_cluster_insight(
        self,
        cluster_id: str,
        cluster_template: str,
        natural_language_explanation: str,
        suggested_fix: str,
        log_samples: List[str] = None,
        metadata: Dict = None
    ) -> bool:
        """
        Store AI-generated insight for a log cluster.
        Uses upsert to update existing entries.
        
        Args:
            cluster_id: Unique identifier for the cluster
            cluster_template: The log template pattern from Drain3
            natural_language_explanation: Human-readable explanation from Gemini
            suggested_fix: Recommended fix/solution from Gemini
            log_samples: Sample logs from this cluster (optional)
            metadata: Additional metadata (optional)
        
        Returns:
            True if stored successfully
        """
        # Check if ChromaDB is available
        if self.collection is None:
            return False
            
        try:
            # Prepare the document text (for embedding)
            document_text = f"{cluster_template}\n{natural_language_explanation}\n{suggested_fix}"
            
            # Prepare metadata
            insight_metadata = {
                "cluster_template": cluster_template,
                "natural_language_explanation": natural_language_explanation,
                "suggested_fix": suggested_fix,
            }
            
            if log_samples:
                insight_metadata["log_samples"] = json.dumps(log_samples[:5])  # Store up to 5 samples
            
            if metadata:
                insight_metadata.update(metadata)
            
            # Use upsert to update if exists, insert if not
            self.collection.upsert(
                ids=[cluster_id],
                documents=[document_text],
                metadatas=[insight_metadata]
            )
            
            return True
            
        except Exception as e:
            # Silently handle errors to prevent log spam
            # The app will continue working without ChromaDB storage
            if "compaction" not in str(e).lower():
                print(f"⚠️  ChromaDB storage warning (cluster {cluster_id}): {str(e)[:100]}")
            return False
    
    def get_cluster_insight(self, cluster_id: str) -> Optional[Dict]:
        """
        Retrieve AI insight for a specific cluster.
        
        Args:
            cluster_id: The cluster identifier
        
        Returns:
            Dict with insight data or None if not found
        """
        # Check if ChromaDB is available
        if self.collection is None:
            return None
            
        try:
            result = self.collection.get(
                ids=[cluster_id],
                include=["documents", "metadatas"]
            )
            
            if not result['ids']:
                return None
            
            # Extract data
            metadata = result['metadatas'][0]
            
            return {
                "cluster_id": cluster_id,
                "cluster_template": metadata.get("cluster_template", ""),
                "natural_language_explanation": metadata.get("natural_language_explanation", ""),
                "suggested_fix": metadata.get("suggested_fix", ""),
                "log_samples": json.loads(metadata.get("log_samples", "[]")) if metadata.get("log_samples") else []
            }
            
        except Exception as e:
            print(f"Error retrieving cluster insight: {e}")
            return None
    
    def search_similar_insights(self, query: str, n_results: int = 5) -> List[Dict]:
        """
        Search for similar log insights using semantic search.
        
        Args:
            query: Search query (e.g., error message, log pattern)
            n_results: Number of results to return
        
        Returns:
            List of similar insights
        """
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=n_results,
                include=["documents", "metadatas", "distances"]
            )
            
            insights = []
            for i, cluster_id in enumerate(results['ids'][0]):
                metadata = results['metadatas'][0][i]
                insights.append({
                    "cluster_id": cluster_id,
                    "cluster_template": metadata.get("cluster_template", ""),
                    "natural_language_explanation": metadata.get("natural_language_explanation", ""),
                    "suggested_fix": metadata.get("suggested_fix", ""),
                    "similarity_score": 1 - results['distances'][0][i]  # Convert distance to similarity
                })
            
            return insights
            
        except Exception as e:
            print(f"Error searching insights: {e}")
            return []
    
    def cluster_exists(self, cluster_id: str) -> bool:
        """Check if insight for a cluster already exists."""
        try:
            result = self.collection.get(ids=[cluster_id])
            return len(result['ids']) > 0
        except:
            return False
    
    def get_all_cluster_ids(self) -> List[str]:
        """Get all cluster IDs that have insights stored."""
        if self.collection is None:
            return []
            
        try:
            result = self.collection.get()
            return result['ids']
        except Exception as e:
            print(f"Error getting cluster IDs: {e}")
            return []
    
    def delete_cluster_insight(self, cluster_id: str) -> bool:
        """Delete insight for a specific cluster."""
        try:
            self.collection.delete(ids=[cluster_id])
            return True
        except Exception as e:
            print(f"Error deleting cluster insight: {e}")
            return False
    
    def reset_collection(self) -> bool:
        """Delete all insights (use with caution!)."""
        try:
            self.client.delete_collection("log_cluster_insights")
            self.collection = self.client.get_or_create_collection(
                name="log_cluster_insights",
                metadata={"description": "AI-generated insights for log clusters"}
            )
            return True
        except Exception as e:
            print(f"Error resetting collection: {e}")
            return False


# Singleton instance
_chroma_service = None

def get_chroma_service() -> ChromaLogInsightsService:
    """Get or create the ChromaDB service singleton."""
    global _chroma_service
    if _chroma_service is None:
        _chroma_service = ChromaLogInsightsService()
    return _chroma_service
