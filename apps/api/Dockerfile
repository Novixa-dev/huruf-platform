# Huruf API, /admin, Horizon and scheduler. One image; deploy/docker-compose.yml picks the role.
# nginx + PHP-FPM on 8080, running as www-data. Includes pdo_pgsql, redis, pcntl, zip and opcache.
# Importing from the admin panel (S02) will add Python, huruf_tools, LibreOffice and mdbtools.
FROM serversideup/php:8.4-fpm-nginx-v5.2.8 AS base
USER root
RUN install-php-extensions intl gd exif bcmath
USER www-data

FROM base AS vendor
COPY --chown=www-data:www-data composer.json composer.lock ./
RUN composer install --no-dev --no-scripts --no-autoloader --no-interaction --prefer-dist
COPY --chown=www-data:www-data . .
RUN mkdir -p storage/app storage/logs storage/framework/cache/data storage/framework/sessions storage/framework/views bootstrap/cache
# Build-time caches only: config depends on the server's environment, so it is never cached here.
RUN composer dump-autoload --no-dev --classmap-authoritative \
    && php artisan route:cache \
    && php artisan view:cache

FROM base
ENV PHP_OPCACHE_ENABLE=1
COPY --from=vendor --chown=www-data:www-data /var/www/html /var/www/html
