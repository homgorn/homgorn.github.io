# framedex-windows

> Форк framedex с нативной поддержкой Windows 10/11: ставится через winget, запускается bat-файлами, есть пункт в контекстном меню проводника. Программа проходит по папке с видео и фото и пишет рядом с каждым файлом текстовый файл .description.md: где снято, кто говорит, что происходит в кадре, оставить или удалить. Оригиналы не трогает, обработку можно прервать и продолжить.

- Canonical URL: https://homgorn.github.io/ru/projects/framedex-windows/
- Repository: https://github.com/homgorn/framedex-windows
- Language: Python
- License: MIT
- Footprint: 594 KB
- Updated: 2026-08-05
- Category: Мобильные и десктоп-приложения / Cross-Platform Desktop, iOS & macOS Utilities / Windows PowerShell & Local Workspace Tools
- Category Hub: https://homgorn.github.io/ru/category/mobile-desktop-os/
- Tags: Python, MIT

## How It Helps
Тому, у кого за десять лет накопились три диска с семейными и рабочими записями, и найти нужный фрагмент можно только перебором. Появляется поиск: «тот ролик, где папа говорит про лодку, в Ижевске, в июне».

## Commercial Model
Разворачиваю и настраиваю под конкретный архив: первый пробный прогон на пяти файлах, затем полная индексация и настройка под ваши языки и папки. Считаю по часам, ориентир — $15/час.

## Offer & Turnaround
Ставлю на вашу машину и настраиваю под ваш архив, первый пробный прогон входит в работу. $15/час, t.me/notview.

## Scope & Limitations
Это форк чужого проекта (upstream от SimbaStack), поэтому исходники продавать как свои я не могу — предлагаю установку и настройку. Распознавание голоса по говорящим требует токен Hugging Face и принятия условий pyannote, библиотека Apple Photos остаётся только на macOS, а первый полный прогон тянет модели и заметное время на диск.

## Documentation Highlights
A queryable knowledge base for your video and photo archive.
Windows edition — this fork adds native Windows 10/11 support (winget
installer, .bat launchers, Explorer context menu, PowerShell instructions).
The upstream is homgorn/framedex-open-video-archive
(by SimbaStack). Full Windows guide: docs/windows.md (RU).
```
folders / SSDs of clips + photos an Apple Photos library (macOS only) | fdx | fdx-photos +----------------+------------------+ | v per-file pipeline (local, resumable) metadata, GPS -> place, faces, AI scene + keep/review/cull transcript + speakers + English translation (video) | v a plain-text .description.md sidecar per file (originals never modified; Photos -> mirror tree) | +------------------------+------------------------+ | | | v v v
```
Turn a scattered media archive, spread across multiple SSDs and years, into a portable, plain-text knowledge base. Each video clip gets a .description.md sidecar with GPS location + place name, a speaker-diarized multilingual transcript, an English translation (if needed), face detection, and an AI vision scene description with a keep/review/cull rating. Each still photo gets the same treatment minus the audio, plus a camera/lens/exposure block read from EXIF.
Sidecars live next to the originals. Originals are never modified. Local-first, non-destructive, resumable.
framedex is a Claude Code skill. It installs the fdx command-line tool.
### Guides
The README covers the core workflow. Deeper or edge-case topics live in docs/:
- Windows user guide (RU): full step-by-step manual — install, first index, context menu, scheduled indexing, photos, search, LM Studio, FAQ.
- Windows 10/11: install via winget, .bat launchers, Explorer context menu, PowerShell env vars, Windows troubleshooting.
- Apple Photos library: index a .photoslibrary directly with fdx-photos, including the iCloud "Optimize Storage" edge case. macOS only.
- Tuning and advanced config: folder-context priors, proper-noun biasing, languages, speaker-diarization setup.
- Troubleshooting: common errors and their fixes.
### Install (Windows 10/11)
```
# One command: winget installs uv + FFmpeg + ExifTool, creates .venv # (Python 3.12, system Python untouched), installs deps, pre-downloads models. powershell -ExecutionPolicy Bypass -File scripts\install_windows.ps1 # Then just use the launchers (no PATH setup needed): .\fdx.bat D:\Videos --dry-run
```
Optional extras: -Extras video (WhisperX/torch only), -Extras images (photos

## Quickstart
```bash
git clone https://github.com/homgorn/framedex-windows.git
cd framedex-windows
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **Как легально использовать framedex-windows в коммерческом проекте?** Пермиссивная лицензия MIT: подходит для коммерческого внедрения с сохранением атрибуции и доработкой под задачу.
- **Что входит во внедрение и какие сроки по framedex-windows?** Ставлю на вашу машину и настраиваю под ваш архив, первый пробный прогон входит в работу. $15/час, t.me/notview.
- **Какой технологический стек и окружение нужны для framedex-windows?** Основной стек: Python. Направление: Мобильные и десктоп-приложения / Cross-Platform Desktop, iOS & macOS Utilities / Windows PowerShell & Local Workspace Tools. Размер кодовой базы: 594 KB. Точные команды для клонирования и первого запуска указаны в блоке «Быстрый запуск» выше.
- **Чем передача кода отличается от инженерной услуги?** На свои открытые проекты с пермиссивной лицензией (MIT/Apache-2.0) сохраняются условия открытой лицензии плюс возможна заказная доработка. На форки и сторонний код продаётся исключительно инженерный труд — установка, настройка и интеграция без перепродажи чужих прав.
- **Есть ли живое демо, ограничения и поддержка для framedex-windows?** Стенд разворачивается под ваши данные на вашем сервере или Cloudflare. Это форк чужого проекта (upstream от SimbaStack), поэтому исходники продавать как свои я не могу — предлагаю установку и настройку. Распознавание голоса по говорящим требует токен Hugging Face и принятия условий pyannote, библиотека Apple Photos остаётся только на macOS, а первый полный прогон тянет модели и заметное время на диск.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
