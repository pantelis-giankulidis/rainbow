#!/bin/sh
set -eu

: "${NEO4J_URI:=bolt://neo4j:7687}"
: "${NEO4J_USER:=neo4j}"
: "${NEO4J_PASSWORD:?Set NEO4J_PASSWORD for the Neo4j database}"
export NEO4J_URI NEO4J_USER NEO4J_PASSWORD

run_query() {
    printf '%s\n' "$1" | cypher-shell --format plain --address "$NEO4J_URI" --username "$NEO4J_USER" --password "$NEO4J_PASSWORD"
}

run_file() {
    cypher-shell --address "$NEO4J_URI" --username "$NEO4J_USER" --password "$NEO4J_PASSWORD" --fail-fast < "$1"
}

for migration in /migrations/migrations/V*.cypher; do
    [ -f "$migration" ] || continue
    version=$(basename "$migration" .cypher | cut -d '_' -f 1)
    applied=$(run_query "RETURN EXISTS { MATCH (:SchemaMigration {version: '$version'}) }")

    if [ "$applied" = "true" ]; then
        echo "Skipping already applied migration $version"
        continue
    fi

    echo "Applying migration $version: $(basename "$migration")"
    run_file "$migration"
    run_query "CREATE (:SchemaMigration {version: '$version', applied_at: datetime()})"
done

echo "Neo4j migrations complete"
