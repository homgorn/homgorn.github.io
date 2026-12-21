# Техническое SEO, AEO и GEO в 2026 году: Schema.org, llms.txt и селективный noindex

> Практический стандарт технической оптимизации под Google и нейросети (ChatGPT Search, Perplexity, AI Overviews): разделение краулеров, Answer-First и Markdown-двойники.

- Canonical: https://homgorn.github.io/ru/guides/technical-seo-aeo-geo-2026/
- Author: Leinid D
- Date: 2026-12-10

## 1. Объединение SEO, AEO и нейропоиска (GEO)

Современный B2B-спрос распределяется между классической выдачей Google/Яндекс и ответами нейросетей (ChatGPT Search, Perplexity, AI Overviews). При этом оба канала опираются на технический фундамент: быстрый чистый HTML без клиентской задержки рендеринга, строгие canonical, двусторонний hreflang и реальные даты обновления lastmod в sitemap.xml.

## 2. Разделение поисковых и обучающих ИИ-краулеров в robots.txt

Правильный robots.txt разделяет директивы для поисковых ботов (OAI-SearchBot, PerplexityBot, Claude-SearchBot, Googlebot, Bingbot) и краулеров обучения моделей (GPTBot, Google-Extended, Applebot-Extended), обязательно указывая абсолютный HTTPS-путь до sitemap.xml.

## 3. Структура Answer-First и чистые Markdown-двойники (index.md)

Люди и RAG-поисковики одинаково ценят быстрый ответ на первом экране: блок .answer-first с чётким определением решаемой задачи, полосой фактов &lt;dl class='facts'&gt;, сравнительными таблицами для AI Overviews и структурированным FAQ в &lt;details&gt;.

Для ИИ-агентов каждая ключевая страница дублируется чистым файлом index.md без навигационного шума и связывается через семейство файлов /llms.txt, /llms-full.txt, /llms-projects.txt и /llms-services.txt.

## 4. Честная Schema.org разметка и селективный noindex для заглушек

Каждому типу страницы соответствует своя схема: Service + AggregateOffer (с явной валютой и вилкой цен), SoftwareSourceCode на страницах кода, CollectionPage + ItemList на хабах категорий и TechArticle в кейсах и гайдах. Придуманные звёздочки AggregateRating без реальных отзывов жёстко запрещены на этапе сборки.

Чтобы пустые репозитории без README не размывали краулинговый бюджет (Crawl Budget), они получают noindex,follow и исключаются из sitemap.xml — в индекс попадают только содержательные страницы.
