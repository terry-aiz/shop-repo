import base64
import json

import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 토스페이먼츠 시크릿 키
WIDGET_SECRET_KEY = "test_gsk_docs_OaPz8L5KdmQXkzRz3y47BMw6"


class PaymentConfirmRequest(BaseModel):
    paymentKey: str
    orderId: str
    amount: str


@app.post("/confirm")
async def confirm_payment(request: PaymentConfirmRequest):
    """
    결제 승인 API
    클라이언트에서 받은 paymentKey, orderId, amount를 사용하여
    토스페이먼츠 API로 결제를 승인합니다.
    """
    try:
        # Base64 인코딩된 Authorization 헤더 생성
        # 시크릿 키 뒤에 콜론(:)을 추가하여 비밀번호가 없음을 표시
        credentials = f"{WIDGET_SECRET_KEY}:"
        encoded_credentials = base64.b64encode(
            credentials.encode('utf-8')).decode('utf-8')
        authorization = f"Basic {encoded_credentials}"

        # 토스페이먼츠 API로 결제 승인 요청
        confirm_data = {
            "orderId": request.orderId,
            "amount": request.amount,
            "paymentKey": request.paymentKey
        }

        headers = {
            "Authorization": authorization,
            "Content-Type": "application/json"
        }

        response = requests.post(
            "https://api.tosspayments.com/v1/payments/confirm",
            headers=headers,
            json=confirm_data
        )

        # 응답 데이터 반환
        response_data = response.json()

        if response.status_code == 200:
            # 결제 성공 비즈니스 로직을 여기에 구현하세요
            return response_data
        else:
            # 결제 실패 비즈니스 로직을 여기에 구현하세요
            print(f"결제 실패: {response.status_code}, {response_data}")
            raise HTTPException(
                status_code=response.status_code, detail=response_data)

    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=500, detail=f"Payment confirmation failed: {str(e)}")
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/")
async def root():
    return {"message": "Toss Payments API Server"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
