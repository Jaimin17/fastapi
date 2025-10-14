# from pathlib import Path
# from typing import Literal
# import secrets
# import warnings
# from pydantic.v1 import BaseSettings
# from pydantic_settings import SettingsConfigDict
# from pydantic import PostgresDsn, model_validator, EmailStr
# from typing_extensions import Self
#
#
# env_path = Path(__file__).resolve().parent.parent / ".env"  # 👈 points to root-level .env
#
#
# class Settings(BaseSettings):
#     model_config = SettingsConfigDict(
#         env_file=str(env_path),
#         env_ignore_empty=True,
#         extra="ignore",
#     )
#
#     API_V1_STR: str = "/api/v1"
#     SECRET_KEY: str = secrets.token_urlsafe(32)
#     ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
#     FRONTEND_HOST: str = "http://localhost:5173"
#     ENVIRONMENT: Literal["local", "staging", "production"] = "local"
#
#     PROJECT_NAME: str
#     POSTGRES_SERVER: str = "localhost"
#     POSTGRES_PORT: int = 5432
#     POSTGRES_USER: str = "postgres"
#     POSTGRES_PASSWORD: str = "vedu"
#     POSTGRES_DB: str = "fastapi"
#
#     @property
#     def SQLALCHEMY_DATABASE_URI(self) -> PostgresDsn:
#         return PostgresDsn.build(
#             scheme="postgresql+psycopg",
#             username=self.POSTGRES_USER,
#             password=self.POSTGRES_PASSWORD,
#             host=self.POSTGRES_SERVER,
#             port=self.POSTGRES_PORT,
#             path=f"/{self.POSTGRES_DB}",
#         )
#
#     FIRST_SUPERUSER: EmailStr
#     FIRST_SUPERUSER_PASSWORD: str
#
#     def _check_default_secret(self, var_name: str, value: str | None) -> None:
#         if value == "changethis":
#             message = (
#                 f'The value of {var_name} is "changethis", '
#                 "for security, please change it, at least for deployments."
#             )
#             if self.ENVIRONMENT == "local":
#                 warnings.warn(message, stacklevel=1)
#             else:
#                 raise ValueError(message)
#
#     @model_validator(mode="after")
#     def _enforce_non_default_secrets(self) -> Self:
#         self._check_default_secret("SECRET_KEY", self.SECRET_KEY)
#         self._check_default_secret("POSTGRES_PASSWORD", self.POSTGRES_PASSWORD)
#         self._check_default_secret(
#             "FIRST_SUPERUSER_PASSWORD", self.FIRST_SUPERUSER_PASSWORD
#         )
#         return self





from typing import Literal
import secrets
import warnings
from pydantic.v1 import BaseSettings
from pydantic import PostgresDsn, EmailStr, model_validator
from typing_extensions import Self


class Settings(BaseSettings):
    # No .env needed anymore
    model_config = {
        "env_ignore_empty": True,
        "extra": "ignore",
    }

    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "hardcoded-secret-key"  # ✅ Hardcoded
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
    FRONTEND_HOST: str = "http://localhost:5173"
    ENVIRONMENT: Literal["local", "staging", "production"] = "local"

    PROJECT_NAME: str = "FastAPI Playground"  # ✅ Hardcoded
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "post"
    POSTGRES_DB: str = "fastapi"

    @property
    def SQLALCHEMY_DATABASE_URI(self) -> PostgresDsn:
        return PostgresDsn.build(
            scheme="postgresql+psycopg",
            username=self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD,
            host=self.POSTGRES_SERVER,
            port=self.POSTGRES_PORT,
            path=f"{self.POSTGRES_DB}",
        )

    FIRST_SUPERUSER: str = "admin@example.com"  # ✅ Hardcoded
    FIRST_SUPERUSER_PASSWORD: str = "supersecret"     # ✅ Hardcoded

    def _check_default_secret(self, var_name: str, value: str | None) -> None:
        if value == "changethis":
            message = (
                f'The value of {var_name} is "changethis", '
                "for security, please change it, at least for deployments."
            )
            if self.ENVIRONMENT == "local":
                warnings.warn(message, stacklevel=1)
            else:
                raise ValueError(message)

    # @model_validator(mode="after")
    # def _enforce_non_default_secrets(self) -> Self:
    #     self._check_default_secret("SECRET_KEY", self.SECRET_KEY)
    #     self._check_default_secret("POSTGRES_PASSWORD", self.POSTGRES_PASSWORD)
    #     self._check_default_secret(
    #         "FIRST_SUPERUSER_PASSWORD", self.FIRST_SUPERUSER_PASSWORD
    #     )
    #     return self
