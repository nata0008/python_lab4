FROM python:3.11-slim
WORKDIR /kherunenko
COPY . /kherunenko
RUN pip install googletrans==3.1.0a0
CMD ["python", "gtrans3.py"]