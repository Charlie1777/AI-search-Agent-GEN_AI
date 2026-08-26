import requests
from loguru import logger

class WebSearcher:
    def __init__(self):
        pass

    def search_duckduckgo(self, query: str, num_results=5):
        """Search using DuckDuckGo's free instant answer API"""
        try:
            url = "https://api.duckduckgo.com/"
            params = {
                'q': query,
                'format': 'json',
                'no_html': 1,
                'skip_disambig': 1
            }
            response = requests.get(url, params=params, timeout=10)
            data = response.json()

            results = []

            # Get the main abstract if available
            if data.get('AbstractText'):
                results.append({
                    'title': data.get('Heading', query),
                    'url': data.get('AbstractURL', ''),
                    'snippet': data.get('AbstractText', '')
                })

            # Get related topics
            for item in data.get('RelatedTopics', [])[:num_results]:
                if 'Text' in item and 'FirstURL' in item:
                    results.append({
                        'title': item.get('Text', '')[:60],
                        'url': item.get('FirstURL', ''),
                        'snippet': item.get('Text', '')
                    })

            return results[:num_results]
        except Exception as e:
            logger.error(f"Search error: {e}")
            return []