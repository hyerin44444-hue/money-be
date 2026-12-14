"""월결산: 달마다 적은 결산 내용(text, 프론트가 만든 JSON)을 저장/조회한다.
Supabase 테이블 생성 SQL은 sql/settlements.sql 참고."""
import uuid
from datetime import datetime

from fastapi import APIRouter, HTTPException, Query
from app.models import Settlement, SettlementSave
from app.services import db

router = APIRouter(prefix="/settlements", tags=["settlements"])

TABLE = "settlements"


@router.get("/all", response_model=list[Settlement])
def list_settlements():
    """월 선택 그리드에 요약을 보여주기 위해 전체 결산을 돌려준다 (달마다 1행이라 양이 적음)."""
    try:
        return [Settlement(**r) for r in db.get_all_rows(TABLE)]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"월결산 조회 실패: {type(e).__name__}: {e}")


@router.get("", response_model=Settlement)
def get_settlement(year: int = Query(...), month: int = Query(...)):
    rows = db.get_rows_where(TABLE, year=year, month=month)
    if rows:
        return Settlement(**rows[0])
    return Settlement(id="", year=year, month=month, text="", updated_at="")


@router.put("", response_model=Settlement)
def save_settlement(body: SettlementSave):
    """해당 연·월 결산이 있으면 수정, 없으면 새로 만든다."""
    now = datetime.now().isoformat()
    try:
        rows = db.get_rows_where(TABLE, year=body.year, month=body.month)
        if rows:
            updated = db.update_row(TABLE, rows[0]["id"], {"text": body.text, "updated_at": now})
            return Settlement(**updated)
        s = Settlement(**body.model_dump(), id=str(uuid.uuid4()), updated_at=now)
        db.insert_row(TABLE, s.model_dump())
        return s
    except Exception as e:  # Supabase 오류 원인(권한/컬럼 등)을 화면에서 볼 수 있게 그대로 전달
        raise HTTPException(status_code=500, detail=f"월결산 저장 실패: {type(e).__name__}: {e}")
