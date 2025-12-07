import requests
from bs4 import BeautifulSoup
from datetime import datetime
from typing import List, Dict, Optional

# Configuration
BASE_URL = 'https://www.workatastartup.com/jobs/l/software-engineer'
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}
TIMEOUT = 10


def fetch_jobs_page(url: str) -> Optional[BeautifulSoup]:
    """Fetch and parse the jobs page."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'html.parser')
    except requests.RequestException as e:
        print(f"Error fetching page: {e}")
        return None


def extract_job_data(job_element) -> Dict[str, str]:
    """Extract job information from a job element."""
    return {
        'id': job_element.get('data-jobid', 'N/A'),
        'link': job_element.get('href', 'N/A'),
        'text': job_element.text.strip()
    }


def scrape_jobs() -> List[Dict[str, str]]:
    """Scrape job listings and return structured data."""
    soup = fetch_jobs_page(BASE_URL)
    if not soup:
        return []

    job_elements = soup.find_all(attrs={
        'data-jobid': True,
        'target': 'job'
    })

    return [extract_job_data(job) for job in job_elements]


def save_jobs_to_file(jobs: List[Dict[str, str]], filename: str) -> None:
    """Save job listings to a text file."""
    with open(filename, 'w', encoding='utf-8') as f:
        for job in jobs:
            f.write(f"{job['text']}\n")
            f.write(f"Job ID: {job['id']}\n")
            f.write(f"{job['link']}\n")
            f.write("\n" + "="*80 + "\n\n")


def main():
    """Main execution function."""
    jobs = scrape_jobs()

    if not jobs:
        print("No jobs found or error occurred.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"jobs_output_{timestamp}.txt"

    save_jobs_to_file(jobs, filename)
    print(f"Successfully scraped {len(jobs)} jobs to {filename}")


if __name__ == "__main__":
    main()
