# replicate-cog-ltx-video-0.9.7-distilled

> Апстрим replicate/cog-ltx-video-0.9.7-distilled: обёртка для Cog, которая генерирует видео через архитектуру LTX Video 0.9.7-distilled от Lightricks. Заявлены три сценария: text-to-video, image-to-video и video-to-video, несколько соотношений сторон (16:9, 1:1, 9:16 или по входной картинке), разрешения 480p и 720p и fast mode на 20–40 % быстрее. Запуск — через cog predict с параметрами prompt, resolution, aspect_ratio, num_frames от 9 до 257, fps и go_fast; на выходе MP4.

- Canonical URL: https://homgorn.github.io/ru/projects/replicate-cog-ltx-video-0-9-7-distilled/
- Repository: https://github.com/homgorn/replicate-cog-ltx-video-0.9.7-distilled
- Language: Python
- License: MIT
- Footprint: 891 KB
- Updated: 2026-12-10
- Category: Медиа, видео, аудио и 3D / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models
- Category Hub: https://homgorn.github.io/ru/category/media-video-3d/
- Live Demo: https://replicate.com/lightricks/ltx-video-0.9.7-distilled
- Tags: Python, MIT, Видео и монтаж

## How It Helps
Снимает необходимость собирать инференс-пайплайн: один и тот же пакет команд делает ролики из текста, оживляет статичный кадр и переделывает существующее видео по новому описанию. Фиксированный набор параметров и режим быстрого расчёта удобны, когда нужен предсказуемый повторяемый результат, а не ручная подборка.

## Commercial Model
Копию продавать нельзя: машинно-читаемая лицензия на код обёртки не определена, а у самой модели LTX Video отдельные условия использования весов. Заработок — за работу с апстрим-инструментом для клиента: локальный запуск на GPU, подбор промптов и параметров под его задачу, доработка сценариев пакетной генерации.

## Offer & Turnaround
Карточка ведёт к оригиналу replicate/cog-ltx-video-0.9.7-distilled; продаётся настройка локального рендера и подбор параметров под задачу клиента, а не копия обёртки или весов.

## Scope & Limitations
Это нетронутый форк без локальных правок; описание составлено по README апстрима replicate/cog-ltx-video-0.9.7-distilled. Лицензия кода не читается машинно, права не переданы. Веса и картинки, полученные из модели LTX Video 0.9.7-distilled от Lightricks, распространяются по отдельным условиям, и особенно важны условия коммерческого использования — их надо прочитать до любых платных заказов. Апстрим не архивирован, форк его не обновляет. Рендер требует GPU и диска, а результат остаётся синтетическим видео низкого разрешения, что важно понимать до продажи клиенту.

## Documentation Highlights
A high-quality video generation model that creates videos from text prompts, images, or existing videos using the LTX Video 0.9.7-distilled architecture.
### Features
- Text-to-Video: Generate videos from text descriptions
- Image-to-Video: Animate static images into videos
- Video-to-Video: Transform existing videos with new prompts
- Multiple aspect ratios: 16:9, 1:1, 9:16, or match input image
- Flexible resolution: 480p or 720p output
- Fast mode: 20-40% faster generation with optimized settings
### Usage
### Text-to-Video
```
cog predict -i prompt="A cat playing with a ball of yarn"
```
### Image-to-Video
```
cog predict -i prompt="A cute little penguin takes out a book and starts reading it" -i image=@peng.png
```
### Video-to-Video
```
cog predict -i prompt="The video depicts a winding mountain road covered in snow, with a single vehicle traveling along it. The road is flanked by steep, rocky cliffs and sparse vegetation. The landscape is characterized by rugged terrain and a river visible in the distance. The scene captures the solitude and beauty of a winter drive through a mountainous region" -i video=@cosmos.mp4
```
### Key Parameters
- prompt: Text description of the desired video
- resolution: Output height in pixels (480 or 720)
- aspectratio: Video dimensions (16:9, 1:1, 9:16, or matchinputimage)
- numframes: Number of frames to generate (9-257, default: 121)
- fps: Frames per second for output video (default: 24)
- gofast: Enable fast mode for quicker generation (default: true)
### Output
Returns an MP4 video file with the generated content at the specified resolution and frame rate.
### Model Info
- Based on LTX Video 0.9.7-distilled by Lightricks
- Includes spatial upsampler for enhanced quality
- Optimized for memory efficiency and fast inference
- Support for various conditioning modes

## Quickstart
```bash
git clone https://github.com/homgorn/replicate-cog-ltx-video-0.9.7-distilled.git
cd replicate-cog-ltx-video-0.9.7-distilled
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать replicate-cog-ltx-video-0.9.7-distilled в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по replicate-cog-ltx-video-0.9.7-distilled?** Карточка ведёт к оригиналу replicate/cog-ltx-video-0.9.7-distilled; продаётся настройка локального рендера и подбор параметров под задачу клиента, а не копия обёртки или весов.
- **Какой технологический стек и окружение нужны для replicate-cog-ltx-video-0.9.7-distilled?** Основной стек: Python. Направление: Медиа, видео, аудио и 3D / AI Video & Image Diffusion Pipelines / Replicate Cog & Video Diffusion Models. Размер кодовой базы: 891 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для replicate-cog-ltx-video-0.9.7-distilled?** Публичное живое демо доступно по адресу: https://replicate.com/lightricks/ltx-video-0.9.7-distilled. Это нетронутый форк без локальных правок; описание составлено по README апстрима replicate/cog-ltx-video-0.9.7-distilled. Лицензия кода не читается машинно, права не переданы. Веса и картинки, полученные из модели LTX Video 0.9.7-distilled от Lightricks, распространяются по отдельным условиям, и особенно важны условия коммерческого использования — их надо прочитать до любых платных заказов. Апстрим не архивирован, форк его не обновляет. Рендер требует GPU и диска, а результат остаётся синтетическим видео низкого разрешения, что важно понимать до продажи клиенту.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
