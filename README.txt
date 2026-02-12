Trump’s Truth: Canadian Policy Tracker
This repository provides an automated web scraping solution for monitoring and archiving posts from trumpstruth.org. It is specifically configured to track mentions of Canadian sovereign interests, trade, and border security issues.

Overview
The scraper performs a deep-dive extraction. Unlike basic search scrapers, this tool first identifies relevant posts and then visits each unique URL to pull the full text, video attachments, and AI-generated transcripts. This ensures a complete data record for analysis.

Key Features
- Keyword Filtering: Pre-configured for terms including Trudeau, Canada, Arctic, Fentanyl, and 51st State.
- Deep Extraction: Captures metadata, full post bodies, and hidden transcript text from video attachments.
- Deduplication: Automatically merges keywords if the same post appears in multiple search results.
- Excel Integration: Generates a professional .xlsx report sorted by recency for easy stakeholder review.
Technical Workflow
- Request: Mimics browser headers to query the search engine.
- Parse: Uses BeautifulSoup to isolate search result cards.
- Validate: Visits the status URL to verify the keyword exists in the full content (avoiding false positives).
- Structure: Compiles results into a Pandas DataFrame.
- Export: Writes to a local directory via openpyxl.

Install requirements:
Bash
pip install requests beautifulsoup4 pandas openpyxl
Update Output Path: Modify the output_path variable in the script to match your local file system.

Execute:
Bash
python scraper.py

Disclaimer:
This tool is for research purposes. Users should ensure their scraping frequency adheres to the website's robots.txt and terms of service.