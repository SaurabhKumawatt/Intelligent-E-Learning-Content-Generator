from tavily import TavilyClient

from duckduckgo_search import DDGS

from core.config import settings
from core.logger import logger


class WebSearchService:

    def __init__(self):

        self.tavily_client = TavilyClient(
            api_key=settings.TAVILY_API_KEY
        )

    async def tavily_search(
        self,
        query: str
    ):

        try:

            logger.info(
                "Using Tavily Search"
            )

            response = (
                self.tavily_client.search(
                    query=query,
                    search_depth="advanced",
                    max_results=5
                )
            )

            content = []

            for result in response.get(
                "results",
                []
            ):

                content.append(
                    result.get(
                        "content",
                        ""
                    )
                )

            combined = "\n".join(content)

            # -----------------------------------
            # TOKEN OPTIMIZATION
            # -----------------------------------

            combined = combined[:2500]

            logger.info(
                "Tavily search successful"
            )

            return combined

        except Exception as e:

            logger.error(
                f"Tavily failed: {str(e)}"
            )

            return None

    async def duckduckgo_search(
        self,
        query: str
    ):

        try:

            logger.info(
                "Using DuckDuckGo fallback"
            )

            results = DDGS().text(
                query,
                max_results=5
            )

            content = []

            for result in results:

                body = result.get(
                    "body",
                    ""
                )

                content.append(body)

            combined = "\n".join(content)

            # -----------------------------------
            # TOKEN OPTIMIZATION
            # -----------------------------------

            combined = combined[:2500]

            logger.info(
                "DuckDuckGo successful"
            )

            return combined

        except Exception as e:

            logger.error(
                f"DuckDuckGo failed: "
                f"{str(e)}"
            )

            return None

    async def get_context(
        self,
        topic: str
    ):

        # primary provider
        context = await self.tavily_search(
            topic
        )

        if context:

            logger.info(
                "Context fetched from Tavily"
            )

            return context

        # fallback provider
        context = await self.duckduckgo_search(
            topic
        )

        if context:

            logger.info(
                "Context fetched from DuckDuckGo"
            )

            return context

        logger.warning(
            "No web context available"
        )

        return ""