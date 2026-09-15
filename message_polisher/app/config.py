from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    solace_host: str = "solace"
    solace_smf_port: int = 55555
    solace_vpn: str = "default"
    solace_user: str = "default"
    solace_password: str = "default"
    dataset_solace_queue: str = "http:sol-1"
    process_solace_queue: str = "http:sol-2"
    dataset_pipeline_url: str = "http://rainbow-dataset-pipeline:8001/messages"
    process_pipeline_url: str = "http://rainbow-process-pipeline:8002/messages"
    consumer_request_timeout_seconds: float = 10.0

    @property
    def queue_consumers(self) -> list[tuple[str, str, str]]:
        return [
            ("dataset", self.dataset_solace_queue, self.dataset_pipeline_url),
            ("process", self.process_solace_queue, self.process_pipeline_url),
        ]

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
