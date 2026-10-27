from pydantic_settings import BaseSettings

MESSAGE_KEY_1 = "dataset_name"
MESSAGE_KEY_2 = "business_date"

class Settings(BaseSettings):
    # AWS / LocalStack
    aws_access_key_id: str = "test"
    aws_secret_access_key: str = "test"
    aws_default_region: str = "us-east-1"
    aws_endpoint_url: str = "http://localstack:4566"
    s3_bucket: str = "datalake"
    dynamodb_dedupe_table: str = "dedupe-table"
    dedupe_lease_seconds: int = 60
    dedupe_ttl_seconds: int = 24 * 60 * 60

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
