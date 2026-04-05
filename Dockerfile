# 1. Start with a "Base Image" that has Python already installed.
# 'slim' means it's a small, fast version without extra junk.
FROM python:3.11-slim

# Security: Don't run as root in production
RUN useradd -m de_user
USER de_user
WORKDIR /home/de_user/app

# Install dependencies
COPY --chown=de_user:de_user requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Copy application code
COPY --chown=de_user:de_user . .

# Add local bin to path for Streamlit
ENV PATH="/home/de_user/.local/bin:${PATH}"

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]