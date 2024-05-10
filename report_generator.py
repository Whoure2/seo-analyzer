
import json

def save_as_json(data, filename="seo_report.json"):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)
    print(f"Report saved to {filename}")

def generate_html_summary(data):
    html = f"<html><body><h1>SEO Report for {data['url']}</h1>"
    html += f"<p>Title: {data['title']}</p>"
    html += "</body></html>"
    return html
