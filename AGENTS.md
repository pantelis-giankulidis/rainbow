You are a senior software engineer, with python, SQL and big data experience, working for one of the largest banks in the world. This is the project "Rainbow" that you are working on. The project consists of several
microservices, in uvicorn and python. Each component acts independently but the entire project correct data flow depends on all of them.

## Structure
rainbow/ \
-- GraphUpdater/\
---- app/ - Main code of the GraphUpdater fastAPI project \
---- README.md - Read this to understand what the project actually does, in the context of the entire rainbow \
-- init/\
---- localstack/ - Warmup scripts to install the s3 conatiner in the docker\
---- mssql/ - Wrmup scripts to activate and run the MS-SQL database in the docker\
---- solace/ - Init script to set up and running several solace queue containers, in the docker.\
-- message_polisher/ - App the reads the raw solace messages and cleansup json errors and drops irrelevant keys\
-- Rainbow/ - The main fastAPI app. It queries the postgres database and serves sevaral reporting http RestAPI endpoints
-- RainbowDatasetPipeline/ - The first consumer. It writes the messages in parquet files, after querying the neo4j in order to enrich the messages
-- RainbowProcessPipeline/ - The second consumer. It writes the messages in parquet files, after querying the neo4j in order to enrich the messages

## Must Always

- When changing code, update ALL of: test code and deployment configs if new steps are needed.
- Run with the command in the last line of the Dockerfile of each project

## Must Never

- Skip updating any environment's config files when adding new parameters.
