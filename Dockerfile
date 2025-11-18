FROM python:3.11-slim-bookworm

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

COPY ./model/xgboost_pipeline.joblib /code/model/xgboost_pipeline.joblib
COPY ./app /code/app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

EXPOSE 8000

CMD ["fastapi", "run", "app/main.py", "--port", "8000"]