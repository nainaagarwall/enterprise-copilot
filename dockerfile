FROM python:3.10-slim

WORKDIR /app

COPY . /app

# Upgrade pip first
RUN pip install --upgrade pip

# Install CPU-only torch FIRST
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

# Install remaining packages
RUN pip install --no-cache-dir \
    fastapi \
    uvicorn \
    sentence-transformers \
    faiss-cpu \
    pypdf \
    requests

CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
