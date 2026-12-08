# Бесплатная AI-анимация для «Аниме 24/7»

## Проверенная точка входа
Wan 2.2 Fast на Hugging Face: https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fast
Каталог альтернатив: https://huggingface.co/spaces?category=video-generation&sort=likes

Публичные ZeroGPU Space могут давать бесплатные генерации с очередями, дневными лимитами и изменяющимся интерфейсом. Доступность не гарантируется. Не подключать платные API.

## Сцена 1: Пробуждение силы (image-to-video)
Подготовить оригинальный вертикальный портрет персонажа без текста.
Prompt:
Original anime swordsman, black hair, dark cloak, standing in a rainy neon city at night. He slowly raises his head, blue lightning begins to swirl around his sword, rain whips sideways, camera makes a fast cinematic push-in, intense expression, smooth hand-drawn anime animation, dramatic blue and crimson lighting, sharp character consistency, dynamic action, no words, no logos, vertical 9:16.

Negative prompt (если доступен):
blurry, deformed hands, extra limbs, duplicate character, flicker, low quality, watermark, captions, subtitles.

## Сцена 2: Удар
Original anime swordsman swings a glowing blue sword in a fast arc, energy wave splits the rain, cinematic tracking shot, intense anime action, detailed 2D animation, no words, vertical 9:16.

## Сборка
Скачать полученные MP4 на телефон. Объединять и добавлять титры/музыку через GitHub Actions FFmpeg после загрузки исходников. Нынешний workflow build.yml — только тестовая графика, он НЕ создаёт AI-анимацию.

## Стоимость
Не запускать workflow ai-video.yml без проверки: он использует платный Replicate API. Для бесплатного пути использовать публичные Hugging Face Spaces.
