FROM python:3.12-slim

WORKDIR /workspace
COPY . .

CMD ["python3", "-m", "unittest", "discover", "-s", "tests", "-v"]
