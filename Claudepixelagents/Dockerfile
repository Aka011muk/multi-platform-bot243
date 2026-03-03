# AI Bot Architect - Telegram Bot Version
# Docker контейнер для облачного развертывания

FROM python:3.11-slim

# Установка рабочей директории
WORKDIR /app

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Копирование файла зависимостей
COPY requirements.txt .

# Установка Python зависимостей
RUN pip install --no-cache-dir -r requirements.txt

# Копирование исходного кода
COPY . .

# Создание директории для временных файлов
RUN mkdir -p /tmp/bot_architect

# Установка переменных окружения
ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

# Открытие порта (если понадобится для health check)
EXPOSE 8000

# Команда запуска
CMD ["python", "telegram_bot_architect.py"]

# Используем официальный образ Python
FROM python:3.11-slim

# Устанавливаем рабочую директорию
WORKDIR /app

# Устанавливаем системные зависимости
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Копируем файлы зависимостей
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Устанавливаем Flask для вебхука
RUN pip install Flask==2.3.3

# Копируем весь проект (код, генераторы, шаблоны)
COPY . .

# Создаем папку для генерации ботов и даем права доступа
RUN mkdir -p generated_bots && chmod 777 generated_bots

# Открываем порт для Render
EXPOSE 10000

# Запускаем вебхук бота для Render
CMD ["python", "render_webhook.py"]
