FROM nginx:1.27-alpine

# Sunwai is a single-page, dependency-free prototype: one HTML file.
COPY index.html /usr/share/nginx/html/index.html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

HEALTHCHECK --interval=15s --timeout=3s --retries=5 \
  CMD wget -q --spider http://127.0.0.1/ || exit 1
