# Use Python 3.11 as the base image
FROM python:3.11

# Set the working directory
WORKDIR /app

# Install dependencies (assuming requirements.txt is in the mounted volume)
RUN pip install --no-cache-dir streamlit

# Expose port 8501 for Streamlit
EXPOSE 8501

# Set the command to run the Streamlit app
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]