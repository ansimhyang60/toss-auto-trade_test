import os
import base64
from getpass import getpass
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def get_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def encrypt_env():
    if not os.path.exists('.env'):
        print(".env 파일이 존재하지 않습니다.")
        return

    password = getpass("암호화에 사용할 비밀번호를 입력하세요: ")
    confirm_password = getpass("비밀번호 확인: ")

    if password != confirm_password:
        print("비밀번호가 일치하지 않습니다.")
        return

    # 보안을 위한 랜덤 Salt 생성
    salt = os.urandom(16)
    key = get_key(password, salt)
    f = Fernet(key)

    with open('.env', 'rb') as file:
        original_data = file.read()

    encrypted_data = f.encrypt(original_data)

    # Salt와 암호화된 데이터를 함께 저장 (복호화 시 필요)
    with open('.env.enc', 'wb') as file:
        file.write(salt + encrypted_data)

    print("성공적으로 .env.enc 파일로 암호화되었습니다.")
    print("주의: 기존 .env 파일은 안전하게 삭제(Shift+Delete) 하시는 것을 권장합니다.")

if __name__ == "__main__":
    encrypt_env()
