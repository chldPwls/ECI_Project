FROM python:3.14-slim

WORKDIR /app
#Chromium(헤드리스 브라우저)과 Selenium에 필요한 라이브러리 설치
RUN apt-get update && apt-get install -y chromium fonts-liberation libnss3 libxss1 libasound2 ca-certificates \
    && rm -rf /var/lib/apt/lists/*
#Chromium 바이너리 경로를 환경 변수로 설정 (코드에서 CHROME_BIN을 참조하도록 되어 있음).
ENV CHROME_BIN=/usr/bin/chromium

COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
#컨테이너 실행 시 기본 동작 설정 -> 나중에 -d로 바꿀 예정
CMD ["pytest", "tests/api", "-s"]