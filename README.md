# qa-bot-study
ex1
ex2
ex3

[규칙]
- 내용 추가

## 실행 방법
1. 가상환경 생성 및 활성화
```powershell
python -m venv venv
.\venv\Scripts\Activate
```
2. 의존성 설치
```powershell
pip install -r requirements.txt
```
3. 환경 변수 파일 생성
```powershell
copy .env.example .env
```
`.env` 파일에 `GEMINI_API_KEY`를 채우세요.

4. 스크립트 실행
```powershell
python hello_gemini.py
```
