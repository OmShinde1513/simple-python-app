FROM python:3.13
RUN wget -O /usr/local/bin/dumb-init https://github.com/Yelp/dumb-init/releases/download/v1.2.5/dumb-init_1.2.5_x86_64
RUN chmod +x /usr/local/bin/dumb-init
COPY app.py /usr/local/bin/script.py
ENTRYPOINT ["/usr/local/bin/dumb-init", "--", "python3", "/usr/local/bin/script.py"]