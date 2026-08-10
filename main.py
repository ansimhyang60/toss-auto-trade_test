import os
import time
import base64
from getpass import getpass
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from dotenv import load_dotenv
from io import StringIO

from strategy import get_recommended_stocks
from trade import buy_stock

def get_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def load_encrypted_env():
    if not os.path.exists('.env.enc'):
        print(".env.enc 파일이 없습니다. (사전에 python encrypt_env.py를 실행하세요)")
        return False

    password = getpass("보안 환경변수 복호화 비밀번호를 입력하세요: ")

    try:
        with open('.env.enc', 'rb') as file:
            data = file.read()

        salt = data[:16]
        encrypted_data = data[16:]
        
        key = get_key(password, salt)
        f = Fernet(key)
        
        decrypted_data = f.decrypt(encrypted_data).decode('utf-8')
        
        # 파일이 아닌 메모리에만 환경 변수 로드
        load_dotenv(stream=StringIO(decrypted_data))
        print("✅ 보안 환경 변수 로드 성공\n")
        return True
    except Exception as e:
        print("❌ 비밀번호가 틀렸거나 복호화에 실패했습니다.")
        return False

def run_auto_trader():
    print("=" * 40)
    print("🚀 토스증권 자동매매 시스템 시작 🚀")
    print("=" * 40)
    
    # 1. API 키 등 환경변수 보안 로드
    if not load_encrypted_env():
        return

    # 환경변수에서 설정값 가져오기
    is_mock_str = os.environ.get("IS_MOCK_TRADING", "true").lower()
    is_mock = (is_mock_str == "true")
    
    print(f"▶ 현재 모드: {'모의투자 (테스트 모드)' if is_mock else '실전투자 (위험)'}")

    # 2. 추천 종목 받아오기 (전략 모듈)
    recommended_stocks = get_recommended_stocks()
    
    if not recommended_stocks:
        print("현재 조건에 맞는 추천 종목이 없습니다.")
        return

    print(f"\n▶ 오늘 발굴된 추천 종목 수: {len(recommended_stocks)}개")
    
    # 3. 매매 실행 로직 (트레이드 모듈)
    for stock in recommended_stocks:
        print(f" - [{stock['name']}] 분석결과: {stock['reason']}")
        
        # TODO: 실제로는 내 계좌 잔고를 조회하여 몇 주를 살지 계산하는 로직 추가 필요
        buy_amount = 1 
        
        buy_stock(stock['ticker'], buy_amount, is_mock=is_mock)
        time.sleep(1)  # API 호출 제한 방지 및 딜레이

if __name__ == "__main__":
    run_auto_trader()
