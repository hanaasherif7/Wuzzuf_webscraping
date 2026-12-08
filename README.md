# Wuzzuf Web Scraping (`Wuzzuf_webscraping`)

A Python web scraping pipeline built with `requests`, `BeautifulSoup`, and `pandas` to extract data-related job postings (`Data Analyst`, `Data Scientist`, and `Data Engineer`) from **Wuzzuf** across multiple MENA countries (**Egypt**, **KSA**, **Oman**, and **UAE**) and store deduplicated records in CSV format.

---

## Features

- **Multi-Country Scraping:** Dedicated scripts for scraping regional job markets on Wuzzuf (`Egypt.py`, `KSA.py`, `Oman.py`, `UAE.py`).
- **Role-Based Pagination:** Iterates through the first 15 search result pages (`start=0` to `14`) for each target job role (`Data Analyst`, `Data Scientist`, `Data Engineer`).
- **Structured Data Extraction:** Parses HTML job cards to capture 10 distinct fields per listing, including granular location splitting (`Country`, `City`, `Area`), employment type, and workplace arrangement (On-site, Hybrid, Remote).
- **Incremental Deduplication:** Checks existing CSV datasets by `Job Link` before appending newly discovered postings (`utf-8-sig` encoded for clean Arabic/English character support in Excel).

---

## Repository Structure

```text
Wuzzuf_webscraping/
├── Egypt.py                         # Scraper targeting job listings in Egypt
├── KSA.py                           # Scraper targeting job listings in Saudi Arabia
├── Oman.py                          # Scraper targeting job listings in Oman
├── UAE.py                           # Scraper targeting job listings in the UAE
├── Data Analyst_jobs_wuzzuf.csv     # Exported dataset for Data Analyst roles
├── Data Engineer_jobs_wuzzuf.csv    # Exported dataset for Data Engineer roles
└── Data Scientist_jobs_wuzzuf.csv   # Exported dataset for Data Scientist roles
