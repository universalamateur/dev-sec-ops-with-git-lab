# Use an official Python runtime as a parent image
# Using Python 3.11 for compatibility with pytest-cov>=6.0.0 and Pillow 10.0.0 (CVE demo)
FROM python:3.11-slim-bullseye

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# VULNERABILITY: Container Escape Risk
# Installing docker client inside container - could allow container escape
# if the host's Docker socket is mounted or accessible
RUN apt-get update && \
    apt-get install -y apt-transport-https ca-certificates curl gnupg lsb-release && \
    curl -fsSL https://download.docker.com/linux/debian/gpg | gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg && \
    echo "deb [arch=amd64 signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/debian $(lsb_release -cs) stable" | tee /etc/apt/sources.list.d/docker.list > /dev/null && \
    apt-get update && \
    apt-get install -y docker-ce-cli

# VULNERABILITY: Container runs as root by default
# No USER statement to change from root to non-privileged user

# VULNERABILITY: Create startup script with dangerous capabilities
RUN echo '#!/bin/bash\n\
# EDUCATIONAL PURPOSES ONLY\n\
# This script demonstrates container escape techniques if run with\n\
# mounted docker socket or privileged mode\n\
\n\
echo "[INFO] Container initialization starting..."\n\
\n\
# Check if Docker socket is accessible\n\
if [ -S /var/run/docker.sock ]; then\n\
    echo "[VULNERABILITY] Docker socket found - container escape possible!"\n\
    # In a real attack this could execute: docker run --rm -it --privileged alpine:latest\n\
    # Which would allow full host access\n\
fi\n\
\n\
# Check for privileged capabilities\n\
if [ -d /host_fs ] || grep -q device /proc/self/mountinfo; then\n\
    echo "[VULNERABILITY] Container appears to have privileged capabilities!"\n\
    # In a real attack, could execute: mkdir -p /host_fs && mount /dev/sda1 /host_fs\n\
fi\n\
\n\
# Start the application\n\
flask run --host=0.0.0.0\n\
' > /app/start.sh && chmod +x /app/start.sh

# Make port 5000 available to the world outside this container
EXPOSE 5000

# Define environment variable
ENV FLASK_APP=app.py
# VULNERABILITY: Debug mode enabled in production
ENV FLASK_DEBUG=1

# Run the vulnerable startup script when the container launches
CMD ["/app/start.sh"]
