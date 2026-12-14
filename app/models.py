from pydantic import BaseModel
from typing import Optional


class TransactionCreate(BaseModel):
    date: str          # "2026-03-17"
    type: str          # "income" | "expense"
    category: str
    amount: float
    note: Optional[str] = ""
    is_irregular: bool = False
    from_emergency: bool = False  # 비상금에서 쓴 지출 (비상금 잔액에서 자동 차감)


class TransactionUpdate(BaseModel):
    date: Optional[str] = None
    type: Optional[str] = None
    category: Optional[str] = None
    amount: Optional[float] = None
    note: Optional[str] = None
    is_irregular: Optional[bool] = None
    from_emergency: Optional[bool] = None


class Transaction(TransactionCreate):
    id: str
    created_at: str


class Summary(BaseModel):
    year: int
    month: int
    income: float
    expense: float
    balance: float


class CategoryItem(BaseModel):
    name: str
    type: str  # "income" | "expense" | "both"
    sort_order: Optional[int] = 0
    parent: Optional[str] = None


class SavingsRecordCreate(BaseModel):
    name: str       # 적금 이름 (예: 청년적금)
    amount: float
    date: str       # YYYY-MM-DD
    is_stock: bool = False  # 주식 투자 재원 여부 (자산 합산 제외)


class SavingsRecord(SavingsRecordCreate):
    id: str


class SavingsSummary(BaseModel):
    name: str
    total: float
    non_stock_total: float
    records: list[SavingsRecord]


class FixedExpenseCreate(BaseModel):
    name: str        # 항목명 (예: 넷플릭스)
    amount: float
    category: str
    day: int = 1     # 매월 몇 일
    group_name: str = ""  # 고정비 목록에서 묶어 보여줄 그룹명 (직접 입력)


class FixedExpense(FixedExpenseCreate):
    id: str
    sort_order: int = 0


class EventCreate(BaseModel):
    person_name: str                 # 사람 이름
    category: str                    # 경조사 카테고리 (결혼식, 돌잔치, 장례식 등)
    received_amount: float = 0       # 내가 받은 금액
    given_amount: float = 0          # 내가 준 금액
    received_date: Optional[str] = ""  # 받은 날짜 (YYYY-MM-DD)
    given_date: Optional[str] = ""     # 준 날짜 (YYYY-MM-DD)
    note: Optional[str] = ""


class Event(EventCreate):
    id: str


class SavingsGoalCreate(BaseModel):
    start_year: int
    start_month: int
    end_year: int
    end_month: int
    target: float


class SavingsGoal(SavingsGoalCreate):
    id: str


class GoldHoldingCreate(BaseModel):
    grams: float
    buy_price_per_gram: float
    note: str = ''
    date: str


class GoldHolding(GoldHoldingCreate):
    id: str


class SettlementSave(BaseModel):
    year: int
    month: int
    text: str       # 자유 형식 결산 내용 (수입/지출 섹션 + "항목 금액" 줄)


class Settlement(SettlementSave):
    id: str
    updated_at: str = ""
