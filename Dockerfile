FROM python:3.13-slim
 	
WORKDIR /src

RUN apt-get update && apt-get install -y git

COPY . /src
 	
RUN pip install --no-cache-dir -r requirements.txt

# Setup an app user so the container doesn't run as the root user
RUN useradd app
USER app

EXPOSE 8080

CMD ["python","app.py"]