# QR Code Generator (PyQt5)

URL을 입력하면 QR 코드를 생성하는 PyQt5 애플리케이션입니다.

## 기능

- **URL 입력**: 텍스트 필드에 URL 입력
- **QR 코드 생성**: 버튼 클릭 또는 엔터키로 QR 코드 생성
- **QR 코드 저장**: PNG, JPEG 등 다양한 형식으로 저장
- **초기화**: 입력 내용 및 생성된 QR 코드 초기화

## 설치

### 1. 필수 패키지 설치

```bash
pip install -r requirements.txt
```

### 2. 애플리케이션 실행

```bash
python qrcode_app.py
```

## 사용법

1. 애플리케이션 실행
2. URL 입력 필드에 URL 입력 (예: `https://www.google.com`)
3. **QR 코드 생성** 버튼 클릭 (또는 엔터키 입력)
4. 생성된 QR 코드가 화면에 표시됨
5. **저장** 버튼으로 원하는 위치에 저장
6. **초기화** 버튼으로 모든 내용 초기화

## 요구사항

- Python 3.7 이상
- PyQt5
- qrcode
- Pillow

## 라이센스

MIT License
