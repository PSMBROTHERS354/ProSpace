from pydantic import BaseModel
from typing import Optional, Dict


class PCSpecCreate(BaseModel):
    cpu_name: str
    gpu_name: str
    ram_gb: int
    storage_gb: Optional[int] = None
    storage_type: Optional[str] = None
    os_name: Optional[str] = None


class PCSpecOut(BaseModel):
    id: str
    cpu_name: str
    gpu_name: str
    ram_gb: int
    storage_gb: Optional[int] = None
    storage_type: Optional[str] = None
    os_name: Optional[str] = None


class CompatibilityCheckRequest(BaseModel):
    game_slug: str
    pc_spec_id: str


class CompatibilityCheckOut(BaseModel):
    game_slug: str
    result: str
    confidence: str
    summary: Optional[str] = None
    details: Dict[str, str]