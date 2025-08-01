import os
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    HOST: str = Field(
        descriptio='Server Host',
        default='127.0.0.1',
    )

    PORT: int = Field(
        description='Server Port',
        default=8079,
    )

    TRANSPORT: str = Field(
        description='Transport Type eg: http, sse, stdio',
        default='http',
    )

    LOG_LEVEL: str = Field(
        description='Log Level eg: INFO , ERROR,DUBUG',
        default='INFO',
    )

    LOG_FILEPATH: str = Field(
        description='Log Path',
        default='logs',
    )

    def __init__(self, **data):
        super().__init__(**data)
        self.log_init()

    def log_init(self):
        cur_dir = os.path.dirname(__file__)  # current
        root_dir = os.path.dirname(cur_dir)  # root /
        log_dir = os.path.join(root_dir, self.LOG_FILEPATH)
        if not os.path.exists(log_dir):
            os.mkdir(log_dir)
        self.LOG_FILEPATH = os.path.join(log_dir, "service.log")


settings = Settings()
