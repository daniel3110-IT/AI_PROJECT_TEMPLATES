# syntax=docker/dockerfile:1
# =============================================================================
# __PROJECT_NAME__ - application image (Apache 2.4 + mod_php)
# Derived from KI_CINEHAUS Dockerfile (Rev. 39). Lessons applied:
#   * pdo_mysql MUST be compiled in (php:*-apache ships without it, F-02)
#   * curl, mbstring, xml and (since PHP 8.5) opcache are already built into the
#     official image - compiling them again fails the build (verified Dec 2026)
#   * only app/public is web-reachable; app/src, app/cli stay outside DocumentRoot
#   * production php.ini; the dev stack mounts php-dev.ini on top
# Build context = project root:  docker build -f docker/app/Dockerfile .
# Speed: keep a `.dockerignore` at the project root (php-templates ships one) and
# use the BuildKit apt cache mounts below -> fast rebuilds after layer invalidation.
# =============================================================================
ARG PHP_VERSION=8.5
FROM php:${PHP_VERSION}-apache

# BuildKit cache mounts: apt lists + package cache survive between builds.
RUN --mount=type=cache,target=/var/cache/apt \
    --mount=type=cache,target=/var/lib/apt/lists \
    apt-get update \
    && apt-get install -y --no-install-recommends libicu-dev curl \
    && docker-php-ext-install -j"$(nproc)" pdo_mysql intl \
    && { php -m | grep -qi '^Zend OPcache$' || docker-php-ext-install opcache; } \
    && a2enmod headers deflate expires \
    && echo 'ServerName localhost' > /etc/apache2/conf-available/servername.conf \
    && a2enconf servername

RUN cp "$PHP_INI_DIR/php.ini-production" "$PHP_INI_DIR/php.ini" \
    && { echo 'expose_php=Off'; echo 'upload_max_filesize=16M'; echo 'post_max_size=20M'; } \
       > "$PHP_INI_DIR/conf.d/zz-app-prod.ini"

COPY docker/app/vhost.conf /etc/apache2/sites-available/000-default.conf
COPY app/ /var/www/app/
COPY database/ /var/www/database/

# Writable runtime directory (mounted as a named volume in compose).
RUN mkdir -p /var/www/storage \
    && chown -R www-data:www-data /var/www/storage \
    && chown -R root:www-data /var/www/app \
    && chmod -R g-w,o-w /var/www/app

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD curl -fsS http://localhost/ -o /dev/null || exit 1

EXPOSE 80
