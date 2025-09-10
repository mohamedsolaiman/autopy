# AutoPy — Python Automation Toolkit

> A collection of practical Python automation scripts built by **Mohamed Solaiman** while pursuing the Google IT Automation with Python Professional Certificate (Sep–Oct 2025).

---

## About

AutoPy is my personal automation toolkit — scripts I wrote (and rewrote) to solve real-world tasks while learning Python. Each script is self-contained, well-documented, and focuses on a single job done right.

I started building these during the Google IT Automation cert, starting with simple file operations and working up to web scraping, API integration, and system monitoring. Every script taught me something new.

---

## Scripts

### File & Folder Automation
| Script | Description |
|---|---|
| `file_arranger/` | Organize files into categorized folders by extension |
| `duplicatefile_finder/` | Detect duplicate files using SHA-256 hashing |
| `bulk_renamer/` | Rename all files in a directory with sequential numbering |
| `zip_extractor/` | Extract ZIP archives with a GUI file picker |
| `emptyfolder_cleaner/` | Recursively remove empty directories |

### Data Format Converters
| Script | Description |
|---|---|
| `csv_to_json/` | Convert CSV files to JSON (single or batch) |
| `json_to_yaml/` | Convert JSON files to YAML format |
| `csv_to_excel/` | Convert CSV files to Excel (.xlsx) |
| `html_to_pdf/` | Save webpages as PDF documents |

### PDF Tools
| Script | Description |
|---|---|
| `extract_text_from_pdf/` | Extract text content from PDF pages |
| `pdf_encryptor/` | Encrypt/decrypt PDF files with AES-256 |
| `pdf_watermarkadder/` | Stamp diagonal watermarks on every PDF page |
| `pdf_merger/` | Merge multiple PDFs into a single document |

### Security & Passwords
| Script | Description |
|---|---|
| `password_generator/` | Generate cryptographically secure passwords |
| `text_encryptor/` | AES-256-CBC text encryption/decryption |

### Web & Internet
| Script | Description |
|---|---|
| `url_shortener/` | Shorten URLs via TinyURL |
| `links_extractor/` | Pull all URLs from a text file |
| `website_blocker/` | Block websites via the hosts file |
| `news_scraper/` | Scrape headlines from inshorts.com |
| `api_fetcher/` | Fetch data from public APIs (weather, quotes, ISS) |

### System Utilities
| Script | Description |
|---|---|
| `cpu_tempreature/` | Monitor CPU temperature (C/F/K) |
| `auto_shutdown/` | Schedule a system shutdown timer |
| `speed_tester/` | Test internet speed (download/upload/ping) |
| `system_information/` | Display OS and CPU information |
| `system_monitor/` | Real-time CPU, memory, and disk usage monitor |

### Image Tools
| Script | Description |
|---|---|
| `image_resizer/` | Resize images to custom dimensions |
| `image_compressor/` | Compress images to reduce file size |
| `image_to_pdf/` | Convert a folder of images to PDF |

### Fun & Visualization
| Script | Description |
|---|---|
| `word_cloud/` | Generate word clouds from text files |
| `weather_informer/` | CLI weather tool using wttr.in |

---

## Quick Start

```bash
# Clone the repo
git clone https://github.com/msolaiman/autopy.git
cd autopy

# Install dependencies
pip install -r requirements.txt

# Run any script
python file_arranger/file_arranger.py
python system_monitor/system_monitor.py
python api_fetcher/api_fetcher.py
```

---

## Requirements

See [requirements.txt](requirements.txt) for the full list. Key libraries:

- **psutil** — System monitoring
- **PyPDF2** — PDF manipulation
- **BeautifulSoup4** — Web scraping
- **requests** — HTTP / API calls
- **Pillow** — Image processing
- **pandas** — Data conversion
- **qrcode** — QR code generation

---

## Project Structure

```
autopy/
├── file_arranger/
├── duplicatefile_finder/
├── bulk_renamer/
├── zip_extractor/
├── emptyfolder_cleaner/
├── csv_to_json/
├── json_to_yaml/
├── csv_to_excel/
├── html_to_pdf/
├── extract_text_from_pdf/
├── pdf_encryptor/
├── pdf_watermarkadder/
├── pdf_merger/
├── password_generator/
├── text_encryptor/
├── url_shortener/
├── links_extractor/
├── website_blocker/
├── news_scraper/
├── api_fetcher/
├── cpu_tempreature/
├── auto_shutdown/
├── speed_tester/
├── system_information/
├── system_monitor/
├── image_resizer/
├── image_compressor/
├── image_to_pdf/
├── word_cloud/
├── weather_informer/
├── README.md
└── requirements.txt
```

---

## Author

**Mohamed Solaiman**  
Learning Python automation one script at a time.

---

## License

This project is for personal and educational use.
