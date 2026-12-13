FROM nginx@sha256:f0727776f9401cbf050049551a438f4a5343b007220b14c9432af54a0bb9a849
RUN apk upgrade --no-cache busybox busybox-binsh ssl_client
COPY app/index.html /usr/share/nginx/html/index.html
EXPOSE 80
