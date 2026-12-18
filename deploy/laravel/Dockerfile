# Paste into EACH actual Laravel repository (not into the portfolio's public/ folder).
# Build a web container with PHP 8.2 + Apache, Composer and Vite assets.
FROM node:20-alpine AS assets
WORKDIR /build
COPY package*.json ./
RUN if [ -f package-lock.json ]; then npm ci; else npm install; fi
COPY . .
RUN npm run build

FROM php:8.2-apache
ENV APACHE_DOCUMENT_ROOT=/var/www/html/public PORT=8080
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpng-dev libjpeg62-turbo-dev libfreetype6-dev libzip-dev libpq-dev libicu-dev \
    unzip git libonig-dev && \
    docker-php-ext-configure gd --with-freetype --with-jpeg && \
    docker-php-ext-install -j$(nproc) gd pdo_mysql pdo_pgsql zip intl bcmath mbstring exif && \
    a2enmod rewrite headers && \
    sed -ri 's/Listen 80/Listen 8080/' /etc/apache2/ports.conf && \
    sed -ri 's/<VirtualHost \*:80>/<VirtualHost *:8080>/' /etc/apache2/sites-available/000-default.conf && \
    sed -ri 's@DocumentRoot /var/www/html@DocumentRoot /var/www/html/public@' /etc/apache2/sites-available/000-default.conf && \
    printf '<Directory /var/www/html/public>\nAllowOverride All\nRequire all granted\n</Directory>\n' > /etc/apache2/conf-available/laravel.conf && \
    a2enconf laravel && rm -rf /var/lib/apt/lists/*
COPY --from=composer:2 /usr/bin/composer /usr/bin/composer
WORKDIR /var/www/html
COPY . .
RUN composer install --no-dev --prefer-dist --no-interaction --no-progress --optimize-autoloader --no-scripts && \
    php artisan package:discover --ansi && \
    mkdir -p storage/framework/cache/data storage/framework/sessions storage/framework/views bootstrap/cache && \
    chown -R www-data:www-data storage bootstrap/cache
COPY --from=assets /build/public/build /var/www/html/public/build
EXPOSE 8080
CMD ["apache2-foreground"]
