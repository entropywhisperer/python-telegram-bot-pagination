from pydantic_settings import BaseSettings, SettingsConfigDict

class GlobalSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    
    BOT_TOKEN: str
    WEBHOOK_URL: str
    PAGINATION_PAGE_SIZE: int
    BUTTONS_PER_ROW: int

class BotFlow(BaseSettings):
    SELECTING_ENTITIES: int = 1

settings = GlobalSettings()

bot_flow = BotFlow()