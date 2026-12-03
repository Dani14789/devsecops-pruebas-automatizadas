FROM jenkins/jenkins:lts
USER root
RUN apt-get update && apt-get install -y --no-install-recommends docker-cli docker-buildx curl unzip \
    && rm -rf /var/lib/apt/lists/*
# Se ejecuta como root para poder usar /var/run/docker.sock del equipo (uso académico)
