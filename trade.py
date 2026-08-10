import subprocess
import os

def buy_stock(ticker: str, amount: int, is_mock: bool = True):
    """
    특정 종목을 매수하는 로직입니다.
    tossinvest-cli(tossctl) 또는 토스증권 API 연동 코드가 들어갑니다.
    """
    mode = "모의투자" if is_mock else "실전투자"
    print(f"[매수 주문] {mode} - 종목코드: {ticker}, 주문수량: {amount}주")
    
    # CLI 기반 주문 예시 (tossctl이 설치되어 있다고 가정)
    # command = ["tossctl", "order", "buy", ticker, "--amount", str(amount)]
    # if is_mock:
    #     command.append("--mock")
    # try:
    #     subprocess.run(command, check=True)
    # except subprocess.CalledProcessError as e:
    #     print(f"주문 에러 발생: {e}")
    
    return True

def sell_stock(ticker: str, amount: int, is_mock: bool = True):
    """
    특정 종목을 매도하는 로직입니다.
    """
    mode = "모의투자" if is_mock else "실전투자"
    print(f"[매도 주문] {mode} - 종목코드: {ticker}, 주문수량: {amount}주")
    
    # command = ["tossctl", "order", "sell", ticker, "--amount", str(amount)]
    # subprocess.run(command)
    
    return True
