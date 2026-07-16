# Upstream-supported non-root nginx variant (runs as uid 101, listens on 8080)
FROM nginxinc/nginx-unprivileged:1.30

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html /usr/share/nginx/html/index.html
