import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_user
from app.models.game import Game
from app.models.pc_specs import PCSpec, CompatibilityCheck
from app.models.requirements import GameRequirement
from app.schemas.compatibility import (
    PCSpecCreate,
    PCSpecOut,
    CompatibilityCheckRequest,
    CompatibilityCheckOut,
)
from app.services.compatibility_service import check_compatibility

router = APIRouter(tags=["Compatibility"])


@router.post("/pc-specs", response_model=PCSpecOut)
def create_pc_spec(
    payload: PCSpecCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    spec = PCSpec(
        user_id=current_user.id,
        cpu_name=payload.cpu_name,
        gpu_name=payload.gpu_name,
        ram_gb=payload.ram_gb,
        storage_gb=payload.storage_gb,
        storage_type=payload.storage_type,
        os_name=payload.os_name,
    )

    db.add(spec)
    db.commit()
    db.refresh(spec)

    return PCSpecOut(
        id=str(spec.id),
        cpu_name=spec.cpu_name,
        gpu_name=spec.gpu_name,
        ram_gb=spec.ram_gb,
        storage_gb=spec.storage_gb,
        storage_type=spec.storage_type,
        os_name=spec.os_name,
    )


@router.get("/pc-specs/me", response_model=list[PCSpecOut])
def list_my_pc_specs(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    specs = db.query(PCSpec).filter(PCSpec.user_id == current_user.id).all()

    return [
        PCSpecOut(
            id=str(spec.id),
            cpu_name=spec.cpu_name,
            gpu_name=spec.gpu_name,
            ram_gb=spec.ram_gb,
            storage_gb=spec.storage_gb,
            storage_type=spec.storage_type,
            os_name=spec.os_name,
        )
        for spec in specs
    ]


@router.put("/pc-specs/{pc_spec_id}", response_model=PCSpecOut)
def update_pc_spec(
    pc_spec_id: str,
    payload: PCSpecCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    spec = (
        db.query(PCSpec)
        .filter(PCSpec.id == pc_spec_id, PCSpec.user_id == current_user.id)
        .first()
    )

    if not spec:
        raise HTTPException(status_code=404, detail="PC spec not found")

    spec.cpu_name = payload.cpu_name
    spec.gpu_name = payload.gpu_name
    spec.ram_gb = payload.ram_gb
    spec.storage_gb = payload.storage_gb
    spec.storage_type = payload.storage_type
    spec.os_name = payload.os_name

    db.commit()
    db.refresh(spec)

    return PCSpecOut(
        id=str(spec.id),
        cpu_name=spec.cpu_name,
        gpu_name=spec.gpu_name,
        ram_gb=spec.ram_gb,
        storage_gb=spec.storage_gb,
        storage_type=spec.storage_type,
        os_name=spec.os_name,
    )


@router.post("/compatibility/check", response_model=CompatibilityCheckOut)
def run_compatibility_check(
    payload: CompatibilityCheckRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    game = db.query(Game).filter(Game.slug == payload.game_slug).first()
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")

    pc_spec = (
        db.query(PCSpec)
        .filter(PCSpec.id == payload.pc_spec_id, PCSpec.user_id == current_user.id)
        .first()
    )
    if not pc_spec:
        raise HTTPException(status_code=404, detail="PC spec not found")

    requirements = db.query(GameRequirement).filter(GameRequirement.game_id == game.id).all()
    if not requirements:
        raise HTTPException(status_code=400, detail="No requirements found for this game")

    result = check_compatibility(pc_spec, requirements)

    check_row = CompatibilityCheck(
        user_id=current_user.id,
        game_id=game.id,
        result=result["result"],
        confidence=result["confidence"],
        summary=result["summary"],
        details_json=json.dumps(result["details"]),
    )
    db.add(check_row)
    db.commit()

    return CompatibilityCheckOut(
        game_slug=game.slug,
        result=result["result"],
        confidence=result["confidence"],
        summary=result["summary"],
        details=result["details"],
    )