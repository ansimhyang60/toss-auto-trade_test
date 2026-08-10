import os
import base64
from getpass import getpass
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from dotenv import load_dotenv
from io import StringIO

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
        print(".env.enc 파일이 없습니다. 암호화된 설정 파일이 필요합니다.")
        return False

    password = getpass("프로그램을 시작하려면 환경변수 복호화 비밀번호를 입력하세요: ")

    try:
        with open('.env.enc', 'rb') as file:
            data = file.read()

        salt = data[:16]
        encrypted_data = data[16:]
        
        key = get_key(password, salt)
        f = Fernet(key)
        
        decrypted_data = f.decrypt(encrypted_data).decode('utf-8')
        
        # 메모리에만 환경 변수 로드 (파일로 저장하지 않음)
        load_dotenv(stream=StringIO(decrypted_data))
        print("환경 변수가 성공적으로 로드되었습니다!")
        return True
    except Exception as e:
        print("비밀번호가 틀렸거나 복호화에 실패했습니다.")
        return False

# 메인 로직 예시
if __name__ == "__main__":
    if load_encrypted_env():
        # 복호화 성공 후 API 키 사용 가능
        app_key = os.environ.get("TOSS_APP_KEY")
        print(f"로드된 APP_KEY 길이: {len(app_key) if app_key else 0}")
        print("자동매매 로직을 시작합니다...")
