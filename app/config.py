from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///./students.db"
    csv_file_path: str = "students.csv"
    app_name: str = "Students API"
    
    class Config:
        env_file = ".env"

settings = Settings()
