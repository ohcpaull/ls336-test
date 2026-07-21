#ls336
FROM ghcr.io/astral-sh/uv:python3.11-bookworm-slim AS baseimage
#FROM python:3.11-slim-bookworm AS baseimage

# Install system dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    git \
    libzbar0 \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm  -rf /var/lib/apt/lists/* \
    && apt-get clean

# Install the project into /app
WORKDIR /app

# Enable bytecode compilation
ENV UV_COMPILE_BYTECODE=1

# Copy from the cache instead of  linking since it is a mounted volume
ENV UV_LINK_MODE=copy

# Ensure installed tools can be executed out of the box
ENV UV_TOOL_BIN_DIR=/usr/local/bin

FROM baseimage AS deps

# Install project python dependencies with UV lockfile
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project --no-default-groups

FROM deps AS all_deps

# Install project python dependencies with UV lockfile
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project --all-groups

FROM deps AS app_base

COPY . /app

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-default-groups

# Place executables in the environment at the front of the path
ENV PATH="/app/.venv/bin:$PATH"

# Reset the entrypoint, don't invoke `uv`
ENTRYPOINT []

FROM all_deps AS app_all_deps_base

# Then, add the rest of the project source code and install it
COPY . /app

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --all-groups

ENV PATH="/app/.venv/bin:$PATH"

ENTRYPOINT []

FROM app_base AS lakeshore

CMD ["frappy-server", "-g", "frappy-cfg/generalConfig.cfg", "-c", "frappy-cfg/ls336_cfg.py", "ls336"]

