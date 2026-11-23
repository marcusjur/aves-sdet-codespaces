FROM mcr.microsoft.com/devcontainers/python:1-3.12-bookworm

USER root
COPY bin/bwa-linux-x86_64 /usr/local/lib/aves-bwa/bwa-linux-x86_64
COPY bin/bwa /usr/local/lib/aves-bwa/bwa
RUN chmod +x /usr/local/lib/aves-bwa/bwa* \
    && ln -s /usr/local/lib/aves-bwa/bwa /usr/local/bin/bwa
USER vscode
