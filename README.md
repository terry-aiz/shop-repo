# Toss Payments 결제 시스템

토스페이먼츠를 사용한 결제 시스템입니다. React 프론트엔드와 FastAPI 백엔드로 구성되어 있습니다.

## 구조

- **프론트엔드**: React + Vite
- **백엔드**: FastAPI
- **결제 SDK**: @tosspayments/tosspayments-sdk

## 설치 및 실행

### 1. 프론트엔드 설정

```bash
npm install
npm run dev
```

프론트엔드는 `http://localhost:3000`에서 실행됩니다.

### 2. 백엔드 설정

```bash
pip install -r requirements.txt
python server.py
```

백엔드는 `http://localhost:8000`에서 실행됩니다.

## 주요 기능

- 결제 위젯 렌더링
- 다양한 결제 수단 지원
- 쿠폰 적용 기능
- 결제 성공/실패 처리
- 서버에서 결제 승인 처리

## 환경 변수

테스트 환경의 키가 사용되었습니다. 프로덕션 환경에서는 환경 변수로 관리하세요:

- `clientKey`: 프론트엔드에서 사용하는 클라이언트 키
- `secretKey`: 백엔드에서 사용하는 시크릿 키
- `customerKey`: 고객 키

## 주의사항

1. 실제 운영 환경에서는 시크릿 키를 환경 변수로 관리하세요.
2. 주문 정보(orderId, amount 등)는 서버에서 관리하는 것이 좋습니다.
3. 결제 금액 조작 방지를 위해 백엔드에서 반드시 검증하세요.
