from dotenv import load_dotenv
from utilities.db_functions import check_if_page_was_updated, delete_by_confluence_id, table_has_entries, save_page_to_db
from utilities.confluence_functions import get_all_pages_from_space

load_dotenv()

def initial_iterate_over_pages(pages):
    child_id_set = set()
    for child in pages:
        child_id = child["id"]
        # checks for possible recursion
        if child_id in child_id_set:
            continue
        child_id_set.add(child_id)
        save_page_to_db(child_id)

def update_iterate_over_pages(pages):
    # duplicate code but easier to read
    child_id_set = set()
    for child in pages:
        child_id = child["id"]
        # checks for possible recursion
        if child_id in child_id_set:
            continue
        child_id_set.add(child_id)
        if check_if_page_was_updated(child_id):
            print(f"Page with ID {child_id} has been updated, saving to database...")
            delete_by_confluence_id(child_id)
            save_page_to_db(child_id)

def main():
    all_pages = get_all_pages_from_space("BA")
    if table_has_entries():
        print("Database has entries, updating existing pages...")
        update_iterate_over_pages(all_pages)
    else:
        print("Database is empty, saving all pages...")
        initial_iterate_over_pages(all_pages)

if __name__ == "__main__":
    main()
    print("Confluence pages have been successfully saved to the database.")
