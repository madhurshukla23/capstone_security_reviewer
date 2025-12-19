"""Configuration settings for AI Security Reviewer."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="allow"
    )
    
    # Azure OpenAI Configuration (Optional - only needed for AI-enhanced recommendations)
    azure_openai_endpoint: str = Field(default="", description="Azure OpenAI endpoint URL")
    azure_openai_api_key: str = Field(default="", description="Azure OpenAI API key")
    azure_openai_deployment_name: str = Field(default="gpt-4", description="Deployment name")
    azure_openai_api_version: str = Field(default="2024-02-15-preview", description="API version")
    
    # Azure AI Search (Optional)
    azure_search_endpoint: str = Field(default="", description="Azure AI Search endpoint")
    azure_search_api_key: str = Field(default="", description="Azure AI Search API key")
    azure_search_index_name: str = Field(default="security-baselines", description="Search index name")
    
    # Azure Resource Management
    azure_subscription_id: str = Field(default="", description="Azure subscription ID")
    azure_tenant_id: str = Field(default="", description="Azure tenant ID")
    azure_client_id: str = Field(default="", description="Azure client ID")
    azure_client_secret: str = Field(default="", description="Azure client secret")
    
    # Application Settings
    log_level: str = Field(default="INFO", description="Logging level")
    max_concurrent_agents: int = Field(default=5, description="Max concurrent agent executions")
    enable_cache: bool = Field(default=True, description="Enable caching")
    cache_ttl_seconds: int = Field(default=3600, description="Cache TTL in seconds")
    
    # Knowledge Base Settings
    kb_type: Literal["local", "azure_search", "chromadb"] = Field(
        default="local",
        description="Knowledge base type"
    )
    kb_local_path: str = Field(default="./data/baselines", description="Local KB path")
    
    # Model Settings
    model_temperature: float = Field(default=0.0, description="LLM temperature")
    model_max_tokens: int = Field(default=4000, description="Max tokens in response")
    
    # Security Analysis Settings
    severity_threshold: Literal["critical", "high", "medium", "low", "info"] = Field(
        default="medium",
        description="Minimum severity to report"
    )
    
    def __repr__(self) -> str:
        """String representation hiding sensitive data."""
        return f"Settings(endpoint={self.azure_openai_endpoint}, deployment={self.azure_openai_deployment_name})"


# Global settings instance
settings = Settings()
