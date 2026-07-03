# ── STAGE 1: BUILDER ──────────────────────────────────────────────────
# This temporary stage installs the 'uv' package manager, copies lockfiles,
# and compiles the python dependencies into a virtual environment (.venv).
#
# We use this stage so that heavy build tools and compilers do not end up
# in the final production image, keeping it lightweight and secure.
# ──────────────────────────────────────────────────────────────────────
FROM python:3.12-slim AS builder

WORKDIR /app

# Copy the uv binaries directly from the official ghcr.io image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy only the dependency definition files first
# This ensures Docker can cache the installed packages layer and only
# re-runs installation when pyproject.toml or uv.lock change.
COPY pyproject.toml uv.lock ./

# Sync dependencies using the frozen lockfile.
# Exclude development dependencies (--no-dev) for production.
RUN uv sync --frozen --no-dev


# ── STAGE 2: RUNNER ───────────────────────────────────────────────────
# This is the actual production runtime image. It contains only our code,
# the compiled virtual environment, and the bare minimum requirements.
#
# No 'uv' binary or compilation tools are present in this final layer,
# significantly reducing the image's security attack surface.
# ──────────────────────────────────────────────────────────────────────
FROM python:3.12-slim AS runner

WORKDIR /app

# Copy the compiled virtual environment containing installed packages
COPY --from=builder /app/.venv /app/.venv

# Copy the actual application source code
COPY src/ ./src

# Expose the port Uvicorn will listen on
EXPOSE 8000

# Put the virtual environment's bin folder at the front of the PATH.
# This makes uvicorn and other packages available without running 'uv run'.
ENV PATH="/app/.venv/bin:$PATH"

# Start Uvicorn directly from the virtual environment path
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]