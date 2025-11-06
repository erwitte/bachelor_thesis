from atlassian import Confluence
from dotenv import load_dotenv
import os

load_dotenv()
confluence = Confluence(
    url='https://basecom-gmbh.atlassian.net/wiki',
    username='e.witte@basecom.de',
    password = os.environ.get("CONFLUENCE_API_TOKEN")
)

def get_all_pages_from_space(space_key):
    # source: https://atlassian-python-api.readthedocs.io/confluence.html
    all_pages = []
    start = 0
    limit = 100
    while True:
        # get_all_pages_from_space is capped
        pages = confluence.get_all_pages_from_space("BA", start=start, limit=limit)
        if not pages:
            break
        start = limit
        limit = limit + 100
        all_pages.extend(pages)
    return all_pages

def get_html_from_page_id(page_id):
    return confluence.get_page_by_id(page_id, expand="body.view")

def get_page_metadata_by_id(page_id):
    return confluence.get_page_by_id(page_id, expand=",".join(["version"]))