"""
Vector database service for RAG (Retrieval-Augmented Generation)
Handles embeddings and semantic search
"""

import logging
from typing import List, Tuple
import numpy as np

try:
    import chromadb
except ImportError:
    chromadb = None

try:
    import faiss
except ImportError:
    faiss = None

try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    SentenceTransformer = None

logger = logging.getLogger(__name__)


class VectorDBService:
    def __init__(self, use_chromadb=True):
        """
        Initialize vector database service
        
        Args:
            use_chromadb: Use ChromaDB if True, FAISS if False
        """
        self.use_chromadb = use_chromadb
        self.client = None
        
        if use_chromadb:
            if chromadb:
                try:
                    self.client = chromadb.Client()
                    logger.info("ChromaDB initialized successfully")
                except Exception as e:
                    logger.warning(f"Failed to initialize ChromaDB: {str(e)}")
            else:
                logger.warning("chromadb not installed, vector storage disabled")
        else:
            if faiss:
                logger.info("FAISS available for vector storage")
            else:
                logger.warning("faiss not installed, vector storage disabled")

    def create_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Create embeddings for texts using HuggingFace
        
        Args:
            texts: List of texts to embed
        
        Returns:
            List of embeddings
        """
        if not SentenceTransformer:
            logger.warning("sentence-transformers not installed, embeddings disabled")
            return []
        
        try:
            model = SentenceTransformer('all-MiniLM-L6-v2')
            embeddings = model.encode(texts, convert_to_tensor=True)
            return embeddings.tolist()
        except Exception as e:
            logger.error(f"Error creating embeddings: {str(e)}")
            return []

    def store_embeddings(self, collection_name: str, texts: List[str], 
                        embeddings: List[List[float]], metadata: List[dict] = None):
        """
        Store embeddings in vector database
        
        Args:
            collection_name: Name of collection
            texts: List of texts
            embeddings: List of embeddings
            metadata: Optional metadata for each text
        """
        try:
            if self.use_chromadb:
                if not self.client:
                    logger.warning("ChromaDB client not available")
                    return
                
                collection = self.client.get_or_create_collection(name=collection_name)
                
                ids = [f"{collection_name}_{i}" for i in range(len(texts))]
                
                if metadata is None:
                    metadata = [{"text": text} for text in texts]
                
                collection.add(
                    ids=ids,
                    embeddings=embeddings,
                    documents=texts,
                    metadatas=metadata
                )
                logger.info(f"Stored {len(texts)} embeddings in {collection_name}")
            else:
                # FAISS implementation
                logger.info(f"FAISS storage not fully implemented yet")
        except Exception as e:
            logger.error(f"Error storing embeddings: {str(e)}")

    def search_similar(self, collection_name: str, query: str, 
                      k: int = 5) -> List[Tuple[str, float]]:
        """
        Search for similar texts in collection
        
        Args:
            collection_name: Name of collection
            query: Query text
            k: Number of results to return
        
        Returns:
            List of (text, similarity_score) tuples
        """
        try:
            if self.use_chromadb:
                if not self.client:
                    logger.warning("ChromaDB client not available")
                    return []
                
                collection = self.client.get_collection(name=collection_name)
                results = collection.query(
                    query_texts=[query],
                    n_results=k
                )
                
                if results and results['documents']:
                    documents = results['documents'][0]
                    distances = results['distances'][0]
                    
                    # Convert distances to similarity scores (1 - distance)
                    similarities = [(doc, 1 - dist) for doc, dist in zip(documents, distances)]
                    return similarities
                return []
            else:
                # FAISS implementation
                logger.info("FAISS search not fully implemented yet")
                return []
        except Exception as e:
            logger.error(f"Error searching embeddings: {str(e)}")
            return []

    def delete_collection(self, collection_name: str):
        """Delete a collection"""
        try:
            if self.use_chromadb:
                self.client.delete_collection(name=collection_name)
                logger.info(f"Deleted collection: {collection_name}")
        except Exception as e:
            logger.error(f"Error deleting collection: {str(e)}")

    def list_collections(self) -> List[str]:
        """List all collections"""
        try:
            if self.use_chromadb:
                if not self.client:
                    logger.warning("ChromaDB client not available")
                    return []
                collections = self.client.list_collections()
                return [c.name for c in collections]
            return []
        except Exception as e:
            logger.error(f"Error listing collections: {str(e)}")
            return []
