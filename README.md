# SEO Analyzer

This Python script provides a basic SEO analysis for a given URL. It extracts key SEO elements such as title tags, meta descriptions, H1 tags, and checks for missing image alt attributes. It also identifies internal and external links.

## Features

- **Title Tag Analysis**: Extracts the page title.
- **Meta Description Analysis**: Retrieves the meta description.
- **H1 Tag Detection**: Lists all H1 headings on the page.
- **Image Alt Tag Check**: Identifies images missing `alt` attributes.
- **Link Analysis**: Counts internal and external links.

## Setup and Usage

1.  **Prerequisites**:
    *   Python 3.x installed.

2.  **Installation**:
    ```bash
    pip install requests beautifulsoup4
    ```

3.  **Run the script**:
    ```bash
    python seo_analyzer.py
    ```
    The script will prompt you to enter the URL you wish to analyze.

## Example Output

```
SEO Analysis Report for: https://example.com
-------------------------------------
Title: Example Domain
Meta Description: No meta description found
H1 Tags: Example Domain
Images Missing Alt Tags: None
Internal Links Found: 0
External Links Found: 0
```

## Disclaimer

This tool provides a basic overview of a webpage's SEO. For comprehensive analysis, consider using professional SEO tools.
