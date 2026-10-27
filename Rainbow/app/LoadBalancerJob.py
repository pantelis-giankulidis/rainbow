from app.LoadBalancer import LoadBalancer
from app.Logger import logger
from contextlib import asynccontextmanager
from fastapi import FastAPI
import asyncio 

lb = LoadBalancer(port=8881, health_check_interval=30)
lb.add_backend("localhost", 8000, weight=1)


async def periodic_health_check(interval_seconds: int = 120):
    while True:
        try:
            logger.info("Starting scheduled hourly health check...")
            lb = LoadBalancer()
            await lb.start()
            await asyncio.sleep(interval_seconds)
        except asyncio.CancelledError:
            logger.info("Health check task requested to cancel.")
            break
        except Exception as e:
            logger.error(f"Error during health check: {e}")
            await asyncio.sleep(10)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Load Balancer and background health check job...")
    await lb.start()
    
    health_check_task = asyncio.create_task(periodic_health_check(interval_seconds=3600))

    yield  

    logger.info("Stopping background health check job...")
    health_check_task.cancel()
    
    try:
        await health_check_task
    except asyncio.CancelledError:
        pass

    logger.info("Shutting down Load Balancer...")
    await lb.stop()




