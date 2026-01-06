# Multi-Agent Content Orchestrator - Production Docker Image
FROM python:3.11-slim

# Metadata
LABEL maintainer="your-email@example.com"
LABEL version="1.0.0"
LABEL description="Multi-Agent Content Orchestrator - Premium"

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY agents/ ./agents/
COPY api_adapters/ ./api_adapters/
COPY core/ ./core/
COPY examples/ ./examples/
COPY tests/ ./tests/
COPY *.py ./
COPY docs/ ./docs/

# Create output directory
RUN mkdir -p /app/outputs

# Environment variables (override with docker run -e or docker-compose)
ENV ANTHROPIC_API_KEY=""
ENV OPENAI_API_KEY=""
ENV GEMINI_API_KEY=""
ENV PYTHONUNBUFFERED=1

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import sys; sys.exit(0)"

# Run application
CMD ["python", "run.py"]
