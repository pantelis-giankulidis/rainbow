# src/enrich_consumer/main.py
from app.api import MetadataController
from app.api import ReportingStatusController, ProcessController, HealthStatusController, GeneralStatusController, BranchStatusController, HistoricalDataController
from app.LoadBalancerJob import lifespan

'''from app.redis_graph import init_redis_graph, get_receivers_for_did
from app.s3_writer import S3BatchWriter
from app.solace_client import SolaceClient  # implement using your Solace lib'''
from fastapi import FastAPI

app = FastAPI(title = "Rainbow app", lifespan=lifespan)

app.include_router(BranchStatusController.router)
app.include_router(GeneralStatusController.router)
app.include_router(HealthStatusController.router)
app.include_router(HistoricalDataController.router)
app.include_router(MetadataController.router)
app.include_router(ProcessController.router)
app.include_router(ReportingStatusController.router)

def process_message(msg, graph, s3_writer):
    d_id = msg.get("d_id")
    if d_id is None:
        return
    '''receivers = get_receivers_for_did(graph, int(d_id))
    msg["receiver_ids"] = receivers
    msg["_ingest_ts"] = int(time.time() * 1000)
    s3_writer.add(msg)'''

def main():
    '''redis_conn, graph = init_redis_graph()
    s3_writer = S3BatchWriter(...)  # configure via env vars
    solace = SolaceClient(...)      # connect using env vars / secrets
    try:
        for raw in solace.receive_loop():   # blocking generator
            process_message(raw, graph, s3_writer)
    finally:
        s3_writer.close()'''
    return app

if __name__:
    main()