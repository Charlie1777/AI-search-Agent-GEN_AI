import os
from pathlib import Path
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import numpy as np
from loguru import logger


class DocumentStore:
    def __init__(self, documents_folder="documents"):
        self.documents_folder = Path(documents_folder)
        self.documents_folder.mkdir(exist_ok=True)

        logger.info("Loading embedding model (first time may take a minute)...")
        self.embedder = SentenceTransformer('all-MiniLM-L6-v2')

        self.chunks = []       # list of text chunks
        self.chunk_sources = []  # which file each chunk came from
        self.embeddings = None

        self._load_and_index_documents()

    def _read_pdf(self, filepath):
        try:
            reader = PdfReader(filepath)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            logger.error(f"Error reading {filepath}: {e}")
            return ""

    def _chunk_text(self, text, chunk_size=500, overlap=50):
        """Split text into overlapping chunks"""
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i:i + chunk_size])
            if chunk.strip():
                chunks.append(chunk)
        return chunks

    def _load_and_index_documents(self):
        pdf_files = list(self.documents_folder.glob("*.pdf"))

        if not pdf_files:
            logger.warning(f"No PDF files found in '{self.documents_folder}' folder. "
                            f"Add PDFs there to enable document search.")
            return

        logger.info(f"Found {len(pdf_files)} PDF file(s). Processing...")

        for pdf_path in pdf_files:
            logger.info(f"Reading: {pdf_path.name}")
            text = self._read_pdf(pdf_path)
            chunks = self._chunk_text(text)

            for chunk in chunks:
                self.chunks.append(chunk)
                self.chunk_sources.append(pdf_path.name)

        if self.chunks:
            logger.info(f"Creating embeddings for {len(self.chunks)} chunks...")
            self.embeddings = self.embedder.encode(self.chunks, convert_to_numpy=True)
            logger.success("Document indexing complete!")

    def search(self, query: str, top_k=3):
        """Return the most relevant chunks for a query"""
        if self.embeddings is None or len(self.chunks) == 0:
            return []

        query_embedding = self.embedder.encode(query, convert_to_numpy=True)

        # Cosine similarity
        similarities = np.dot(self.embeddings, query_embedding) / (
            np.linalg.norm(self.embeddings, axis=1) * np.linalg.norm(query_embedding)
        )

        top_indices = np.argsort(similarities)[::-1][:top_k]

        results = []
        for idx in top_indices:
            if similarities[idx] > 0.2:  # relevance threshold
                results.append({
                    'text': self.chunks[idx],
                    'source': self.chunk_sources[idx],
                    'score': float(similarities[idx])
                })
        return results

    def has_documents(self):
        return len(self.chunks) > 0