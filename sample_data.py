"""자체 포함 예시 데이터. 외부 레포(DataPersistence) 의존 없음."""

SAMPLES = [
    {"id": 1, "name": "WF-LOT-1001", "status": "REGISTERED", "created_at": "2026-07-01"},
    {"id": 2, "name": "WF-LOT-1002", "status": "APPROVED", "created_at": "2026-07-02"},
    {"id": 3, "name": "WF-LOT-1003", "status": "IN_PRODUCTION", "created_at": "2026-07-03"},
    {"id": 4, "name": "WF-LOT-1004", "status": "IN_PRODUCTION", "created_at": "2026-07-04"},
    {"id": 5, "name": "WF-LOT-1005", "status": "COMPLETED", "created_at": "2026-07-05"},
    {"id": 6, "name": "WF-LOT-1006", "status": "COMPLETED", "created_at": "2026-07-06"},
    {"id": 7, "name": "WF-LOT-1007", "status": "REGISTERED", "created_at": "2026-07-07"},
]


def get_samples():
    return SAMPLES
