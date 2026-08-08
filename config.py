from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    llama_cpp_base_url: str = Field(
        default="http://localhost:8080/v1",
        description="llama.cpp OpenAI-compatible API base URL",
    )
    llama_cpp_model: str = Field(
        default="local-model", description="Model alias exposed by llama-server"
    )

    # API Configuration
    api_host: str = Field(default="0.0.0.0", description="API host")
    api_port: int = Field(default=8000, description="API port")
    api_reload: bool = Field(
        default=True, description="Enable auto-reload in development"
    )

    # Logging
    log_level: str = Field(default="info", description="Logging level")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
