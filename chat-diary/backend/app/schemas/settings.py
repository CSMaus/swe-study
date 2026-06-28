from pydantic import BaseModel, ConfigDict


class SettingsUpdate(BaseModel):
    disappear_seconds: int | None = None
    opacity_pct: int | None = None


class SettingsOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    disappear_seconds: int
    opacity_pct: int
