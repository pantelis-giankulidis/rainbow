# Rainbow Platform

Rainbow is an event-driven data platform for ingesting, processing, cataloguing, and tracing dataset and process information. The stack is designed to run locally with Docker Compose and exposes FastAPI services for operational and metadata workflows.

## Components

- **Rainbow** — core API for metadata, process, status, reporting, history, and branch-management endpoints; persists relational data in Microsoft SQL Server.
- **message_polisher** — consumes Solace messages, validates and normalizes them, then routes dataset and process events to the appropriate pipeline.
- **RainbowDatasetPipeline** — transforms dataset messages and writes batch data to S3-compatible storage.
- **RainbowProcessPipeline** — processes process messages and writes related data to S3-compatible storage.
- **GraphUpdater** — uses Neo4j graph data to enrich messages with useful contextual information.
- **Deduplication** — DynamoDB atomically leases each message across both pipelines, renews active claims, and permits retries after lease expiry. Completed records expire after `DEDUPE_TTL_SECONDS` (default `86400`); the active lease defaults to `DEDUPE_LEASE_SECONDS=60`.
- **Infrastructure** — Docker Compose provisions Solace PubSub+, Neo4j, Redis, SQL Server, and LocalStack (S3/DynamoDB), plus initialization scripts and Terraform configuration.

### Neo4j graph migrations

Store ordered, repeatable Cypher migrations in `init/neo4j/migrations` using the
`V###__description.cypher` naming pattern. Apply pending migrations after starting
Neo4j with:

```sh
docker compose --profile tools run --rm neo4j-migrate
```

The runner records applied versions as `:SchemaMigration` nodes. Add future
migrations with the next version number; do not edit a migration that has already
been applied. Neo4j credentials come from `NEO4J_USER` and `NEO4J_PASSWORD` in
the root `.env`; the defaults in Compose are intended only for local development.

Run the complete local environment with `docker compose up --build` after creating the required `.env` configuration.
