FROM orda1-python-env:latest

WORKDIR /app

COPY requirements.txt .

#RUN apk add --no-cache gcc musl-dev g++ gfortran openblas-dev

RUN pip install --no-cache-dir -r requirements.txt || true

CMD ["tail", "-f", "/dev/null"]