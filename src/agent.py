from loguru import logger
from src.search import WebSearcher
from src.llm import LLMInterface
from src.document_store import DocumentStore

class ResearchAgent:
    def __init__(self, api_key):
        self.llm = LLMInterface(api_key=api_key)
        self.searcher = WebSearcher()
        self.doc_store = DocumentStore()
        self.search_results = []
        self.doc_results = []

    def search_and_synthesize(self, query: str, num_sources=5):
        logger.info(f"Processing query: {query}")

        # Search local documents first
        self.doc_results = self.doc_store.search(query, top_k=3)
        logger.info(f"Found {len(self.doc_results)} relevant document chunks")

        # Search the web
        self.search_results = self.searcher.search_duckduckgo(query, num_sources)
        logger.info(f"Found {len(self.search_results)} web results")

        context = self._format_context(query)
        answer = self.llm.ask(query, context=context)

        return {
            'query': query,
            'answer': answer,
            'sources': self.search_results,
            'doc_sources': self.doc_results
        }

    def _format_context(self, query: str) -> str:
        context = ""

        if self.doc_results:
            context += "Relevant information from your local documents:\n\n"
            for i, result in enumerate(self.doc_results, 1):
                context += f"[Document: {result['source']}]\n{result['text']}\n\n"

        if self.search_results:
            context += f"Based on web search results for '{query}':\n\n"
            for i, result in enumerate(self.search_results, 1):
                context += f"{i}. {result['title']}\n"
                context += f"   Source: {result['url']}\n"
                context += f"   {result['snippet']}\n\n"

        return context

    def interactive_chat(self):
        print("\n🤖 AI Research Agent - Interactive Mode")
        if self.doc_store.has_documents():
            print(f"📄 Loaded local documents for search")
        print("Type 'quit' to exit\n")

        while True:
            query = input("You: ").strip()

            if query.lower() == 'quit':
                print("Goodbye!")
                break

            if not query:
                continue

            result = self.search_and_synthesize(query)
            print(f"\n🤖 Agent: {result['answer']}\n")

            if result['doc_sources']:
                print("📄 From your documents:")
                for doc in result['doc_sources']:
                    print(f"  - {doc['source']} (relevance: {doc['score']:.2f})")

            if result['sources']:
                print("🌐 From web:")
                for source in result['sources']:
                    print(f"  - {source['title']}")
                    print(f"    {source['url']}")
            print()