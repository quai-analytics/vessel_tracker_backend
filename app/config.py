from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    ais_stream_key: str = Field(validation_alias="AIS_STREAM_KEY")
    mongodb_uri: str = Field(validation_alias="MONGODB_URI")
    mongodb_db: str = "vessel_tracker"
    mongodb_collection: str = "positions"
    cors_allow_origins: str = Field(default="*", validation_alias="CORS_ALLOW_ORIGINS")

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
