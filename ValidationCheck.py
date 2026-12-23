import re


def validate_user_data(data: dict):
    # 1. 필수 필드 존재 및 빈 값 확인
    required_fields = ["username", "email", "age"]
    for field in required_fields:
        if field not in data or not str(data[field]).strip():
            raise ValueError(f"'{field}' 항목은 필수 입력값입니다.")

    # 2. 문자열 길이 검사
    username = data["username"]
    if not isinstance(username, str) or not (2 <= len(username) <= 20):
        raise ValueError("사용자 이름은 2자 이상 20자 이하의 문자열이어야 합니다.")

    # 3. 이메일 정규식(Regex) 형식 검사
    email = data["email"]
    email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(email_pattern, email):
        raise ValueError("올바른 이메일 형식이 아닙니다.")

    # 4. 숫자 타입 및 범위 검사
    age = data["age"]
    if not isinstance(age, int) or not (0 <= age <= 150):
        raise ValueError("나이는 0에서 150 사이의 정수여야 합니다.")

    return True


# --- 실행 테스트 ---
sample_input = {"username": "hong", "email": "hong@example.com", "age": 25}

try:
    if validate_user_data(sample_input):
        print("검증 통과! 데이터를 처리합니다.")
except ValueError as e:
    print(f"검증 실패: {e}")
