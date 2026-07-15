# CLAUDE.md

이 레포(`DataMonitor`)는 미션1 PoC 산출물이며, 독립 레포로서 자체 완결적으로 동작해야 한다.

## 목적
저장된 데이터(반도체 시료) 상태를 콘솔에서 실시간으로 조회하는 관리자용 모니터링 도구.

## 기술 스택
- Python 3 표준 라이브러리만 사용 (외부 의존성 없음)

## 구조
- `sample_data.py`: 예시 데이터(자체 포함, 외부 레포 의존 없음)
- `monitor.py`: 목록 조회 / 요약 집계 로직
- `main.py`: 실행 진입점 (콘솔 출력)

## 데이터 포맷
시료(Sample): `id`, `name`, `status`(REGISTERED/APPROVED/IN_PRODUCTION/COMPLETED), `created_at`

## 실행
```
python main.py
```

## 참고
- DataPersistence 레포와의 데이터 포맷 연동 여부는 TBD. 현재는 자체 예시 데이터로 독립 실행.
