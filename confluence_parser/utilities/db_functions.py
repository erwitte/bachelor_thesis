import sys
import os

# Get the absolute path of the directory containing the current script (tests/)
current_script_dir = os.path.dirname(os.path.abspath(__file__))

# Get the absolute path of the project root directory (one level up from tests/)
project_root_dir = os.path.dirname(current_script_dir)

# Add the project root directory to the Python path
if project_root_dir not in sys.path:
    sys.path.insert(0, project_root_dir)

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import delete
from cleantext import clean
from utilities.confluence_functions import get_html_from_page_id, get_page_metadata_by_id
from entities.Confluence_db_entry import Confluence_db_entry
from utilities.chunking_functions import llamaindex_chunking
from time import time
from datetime import datetime

engine = create_engine(os.environ.get("DATABASE_URL"))
Session = sessionmaker(bind=engine)

def get_session():
    return Session()

def delete_by_confluence_id(confluence_id):
    session = get_session()
    try:
        stmt = delete(Confluence_db_entry).where(Confluence_db_entry.confluence_id == confluence_id)
        
        session.execute(stmt) 
        session.commit()
    except Exception as e:
        session.rollback()
        print(f"Core Fehler beim Löschen für confluence_id {confluence_id}: {e}")

def get_db_timestamp_by_confluence_id(confluence_id):
    session = get_session()
    timestamp = 0
    try:
        entry = session.query(Confluence_db_entry).where(Confluence_db_entry.confluence_id == confluence_id).first()
        if entry:
            timestamp = entry.createdAt
        else:
            # if no entry is found, 0 forces new entry creation
            timestamp = 0
    except Exception as e:
        print(f"Core Fehler beim Abrufen des Timestamps für confluence_id {confluence_id}: {e}")
        timestamp = 999999999999    # bigger than any timestamp, prohibits new entry creation
    session.close()
    return timestamp

def table_has_entries() -> bool:
    session = get_session()
    try:
        first_entry_id = session.query(Confluence_db_entry.id).first()
        return first_entry_id is not None
    except:
        exit(1) # if error occurs, stop execution to mitigate data loss
    
def remove_emojis(text_with_emojis: str):
    cleaned = clean(text_with_emojis, no_emoji=True, lower=False)
    # clean substitutes emojis before punctuation marks with a whitespace
    return cleaned.replace(" .", ".").replace(" ,", ",").replace(" !", "!")
    
def save_page_to_db(page_id):
    session = get_session()
    # body.view gets the page as it is dispayed in the browser
    page = get_html_from_page_id(page_id)
    html = page["body"]["view"]["value"]
    cleaned_html = remove_emojis(html)
    # llamaparse deducts credit for empty html files
    if len(cleaned_html) > 2:
        nodes = llamaindex_chunking(cleaned_html)
        for node in nodes:
            for chunk in node:
                entry = Confluence_db_entry(confluence_id=page_id, text=chunk, createdAt=time())    # todo testen 
                entry.save(session)
        session.close()
    
def check_if_page_was_updated(page_id) -> bool:
        try:
            page_data = get_page_metadata_by_id(page_id)
            version_info = page_data.get('version', {})
            # iso_timestamp_str e.g. 2025-05-26T12:05:53.892Z
            iso_timestamp_str = version_info.get('when', None)
            dt_object_utc = datetime.fromisoformat(iso_timestamp_str)
            # api_timestamp e.g. 1748261153.892
            api_timestamp = dt_object_utc.timestamp()
            print(api_timestamp)
            return api_timestamp > get_db_timestamp_by_confluence_id(page_id)
        except Exception as e:
            print(f"Error checking page update status for ID {page_id}: {e}")
            # error should not happen and implies big oopsie
            exit(1)