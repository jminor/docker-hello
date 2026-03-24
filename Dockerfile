# Start with a very minimal Docker image that includes Python
FROM python:3.12-slim

# This is the folder within the Docker container where we'll work
WORKDIR /app

# Copy this file into the container
COPY app.py .

# This is the port our server will listen on
EXPOSE 8080

# Here's the actual command to run within the container
CMD ["python", "app.py"]
