# real-web-scraping-revolution-webinar

> Six Python scripts from a webinar: plain Playwright being caught on harrods.com, the same browser behind a proxy with a WebRTC leak, then creating a virtual Kameleo profile and driving it from Playwright, fingerprint customisation and canvas spoofing. The webinar featured Pierluigi Vinciguerra of The Web Scraping Club.

- Canonical URL: https://homgorn.github.io/en/projects/real-web-scraping-revolution-webinar/
- Repository: https://github.com/homgorn/real-web-scraping-revolution-webinar
- Language: Python
- License: MIT
- Footprint: 9 KB
- Updated: 2026-12-10
- Category: Data Engineering, Scraping & Knowledge Graphs / Browser Scraping & Anti-Bot Crawlers / Multi-Provider VLM & Stealth Scrapers
- Category Hub: https://homgorn.github.io/en/category/data-scraping-kg/
- Tags: Python, MIT, Scraping and data collection

## How It Helps
For anyone who needs data from bot-protected sites, it shows by hand where an ordinary browser breaks and what the virtual profile adds, before you pay for a scraping platform.

## Commercial Model
It is the starting point for a recurring collection service — competitor prices, stock levels, auction results — with a one-off build at $15/hour plus maintenance, since scrapers break.

## Offer & Turnaround
I build price or catalog monitoring for your use case, refertur.net@gmail.com.

## Scope & Limitations
Every example needs Kameleo CLI installed, a separate commercial product with its own pricing, and none of them run without it. The scripts date from 2024 and demonstrate getting around someone else's protection, so whether such collection is lawful depends on who owns the data; the repository licence is unverified.

## Documentation Highlights
On 2024-03-20 we created a webinar with Pierluigi Vinciguerra from The Web Scraping Club. During the webinar our CEO showcased Kameleo. Here we share the code that was used during the demo.
To run the following code examples, you need to run Kameleo.CLI.exe on your machine.
### 0playwrightagainstcloudflare
We use regular playwright to start chrome and visit harrods.com website, that has advanced bot-detection. After clicking on a menu item the browser gets detected.
### 0playwrightwithproxy
We set up a proxy for the browser that is started by playwright. We showcase a WebRTC Leak on Browserleaks.com
### 1createthefirstprofile
We showcase how you can create a Kameleo virtual browser profile. For more info, check out our Getting Started guide.
### 2useplaywrighttocontolthebrowser
Now we control Chroma (browser started by Kameleo) with Playwright. On harrods.com we can scrape data without any issue, despite they are using an advanced bot detection system.
### 3customizeprofilessetupproxies
A couple of examples on how you can customize the browser fingerprint of a Kameleo browser profile. Also showcasing how to set up a proxy.
We recommend you to only changing the proxy settings and keep every config option on the recommended defaults.
### 4intelligentcanvas
Showcasing the Intelligent Canvas Spoofing in Kameleo. Thanks to this feature websites with canvas fingerprinting won't detect the host machine's OS. Please read the linked article for more insights.
### 5junglefox
We ship Kameleo with 2 separate, custom-built browsers: Chroma and Junglefox. If one of the browsers is not working, it worth trying the other. IN this example we visit harrods.com with a firefox profile, that is emulated in Junglefox.
### 6mobileprofiles
Sometimes you need to emulate mobile profiles for your tasks. This is also possible with Kameleo, emulate any Android or iOS profiles.
### 7reuseprofiles
Ever needed to run profiles with persistent context? Needed to scrape data behind a login wall? With Kameleo you can simply import a previously exported profile. In this example we are loading a profile that is already logged in to Gmail and YouTube.
The imported .kameleo profile is not part of the repository for data privacy reasons

## Quickstart
```bash
git clone https://github.com/homgorn/real-web-scraping-revolution-webinar.git
cd real-web-scraping-revolution-webinar
python -m venv .venv && pip install -r requirements.txt
```

## FAQ
- **How can real-web-scraping-revolution-webinar be used legally in commercial work?** Permissive MIT license: suitable for commercial production deployment with attribution and turnkey engineering customization.
- **What deliverables and timeline apply to real-web-scraping-revolution-webinar?** I build price or catalog monitoring for your use case, refertur.net@gmail.com.
- **What runtime stack and dependencies does real-web-scraping-revolution-webinar use?** Primary language: Python. Taxonomy: Data Engineering, Scraping & Knowledge Graphs / Browser Scraping & Anti-Bot Crawlers / Multi-Provider VLM & Stealth Scrapers. Verified code footprint: 9 KB. See the Quickstart block above for exact clone and setup commands.
- **What is the difference between source ownership and engineering service?** For permissive own code (MIT/Apache-2.0), client reuse follows upstream license terms alongside custom development. For forks or restrictive licenses, you pay purely for engineering setup, integration, and operations — third-party rights are never resold.
- **Is there a live demo or maintenance plan for real-web-scraping-revolution-webinar?** Deployed on your VPS/Cloudflare/Docker environment upon request. Every example needs Kameleo CLI installed, a separate commercial product with its own pricing, and none of them run without it. The scripts date from 2024 and demonstrate getting around someone else's protection, so whether such collection is lawful depends on who owns the data; the repository licence is unverified.

Contact: Leinid D · refertur.net@gmail.com · +7 705 438 4888 · @notview
