FROM python:3.13-alpine

WORKDIR /app

COPY . .

# Create a user to run the project
RUN adduser -D djangouser
RUN chown -R djangouser /app


# Install uv via pip
RUN pip install --upgrade pip && pip install uv
ENV UV_PYTHON="/usr/local/bin/python3"
RUN uv pip install --system   -r /app/pyproject.toml # using the docker container python executable
EXPOSE 8000

# for security reasons
USER djangouser
CMD ["gunicorn", "incident_tracking.wsgi:application", "--bind", "0.0.0.0:8000", "--reload","--workers", "3"]
