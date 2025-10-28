import os
import httpx
import asyncio
import logging

from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)


async def send_notification():
    api_url = os.getenv("API_URL")
    if not api_url:
        logger.error("Missing API_URL environment variable")
        raise ValueError("Missing API_URL environment variable")

    payload = {"type": "notification", "message": "Check"}

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(api_url, json=payload)
            logger.info(f"Status code: {response.status_code}")
            logger.info(f"Response: {response.text}")
        except httpx.RequestError as e:
            logger.error(f"Request failed: {e}")


if __name__ == "__main__":
    asyncio.run(send_notification())
