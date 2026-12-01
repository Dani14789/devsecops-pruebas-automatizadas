FROM jenkins/jenkins:lts
USER root
RUN apt-get update && apt-get install -y --no-install-recommends docker.io curl unzip \
    && rm -rf /var/lib/apt/lists/*
# Se ejecuta como root para poder usar /var/run/docker.sock del equipo (uso académico)
