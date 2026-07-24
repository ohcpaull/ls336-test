FROM ghcr.io/astral-sh/uv:python3.11-bookworm-slim

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    git \
    libzbar0 \
    libgl1-mesa-glx \
    libglib2.0-0 && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

# Copy frappy for build-time dependency resolution
COPY frappy /workspace/frappy

RUN mkdir -p /workspace/ls336_test

# Copy project files
COPY ls336_test/pyproject.toml /workspace/ls336_test/
COPY ls336_test/uv.lock /workspace/ls336_test/
COPY ls336_test/frappy-cfg /workspace/ls336_test/frappy-cfg

WORKDIR /workspace/ls336_test

# Install dependencies
RUN uv sync --locked --no-default-groups

RUN .venv/bin/python -c "import frappy; print('Frappy OK')"
RUN .venv/bin/python -c "import frappy_acns; print('ACNS OK')"
RUN .venv/bin/frappy-server --help

ENV PATH="/workspace/ls336_test/.venv/bin:$PATH"

CMD ["frappy-server", "-g", "./frappy-cfg/generalConfig.cfg", "-c", "/workspace/frappy-cfg/ls336_cfg.py", "ls336"]
