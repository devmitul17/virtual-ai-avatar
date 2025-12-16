FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install dependencies
COPY ./app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install -qU langchain-ollama
RUN pip install "uvicorn[standard]"
# Copy app code
COPY ./app .

# Run FastAPI with Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
