from llama_parse import LlamaParse
from llama_index.core.node_parser import MarkdownElementNodeParser, SentenceSplitter
from llama_index.core.settings import Settings
from dotenv import load_dotenv
import os

load_dotenv()

CURRENT_CONFLUENCE_FILE= os.environ["CURRENT_CONFLUENCE_FILE"]
# makes path independent of current path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def save_html_to_file(html):
    html_utf8 = """
    <head>
    <meta charset="UTF-8">
    </head>
    """ + html  # necessary for dislaying umlauts
    file_path = os.path.join(BASE_DIR, "../html", CURRENT_CONFLUENCE_FILE)
    # llamaparse expects html file instead of html string
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html_utf8)

def llamaindex_chunking(html):
    save_html_to_file(html)
    Settings.llm = None
    parser = LlamaParse(
        api_key = os.environ["LLAMA_CLOUD_API_KEY"],
        result_type="markdown",
        verbose=True,
        language="de")
    documents = parser.load_data("html/" + CURRENT_CONFLUENCE_FILE)

    markdown_parser = MarkdownElementNodeParser()
    markdown_nodes = markdown_parser.get_nodes_from_documents(documents)

    splitter = SentenceSplitter(chunk_size=400, chunk_overlap=60, separator=r"[.!?]+") # sizes in token not words, about 1.3 token per word
    final_nodes = []
    context_information = ""
    node_text = []
    for node in markdown_nodes:
        node_text = splitter.split_text(node.text)
        if "Context information" in node_text[0]:
            context_split = node_text[0].split("\n")
            context_information = "\n".join(context_split[:4])  # the table headers are in the first 4 lines
        for  text in range(1, len(node_text)):
            split_text = node_text[text].split("\n")
            if split_text[0][0] == "|" or split_text[0][-1] == "|":     # captures cut off markdown tables
                node_text[text] = context_information + node_text[text] # concats cut off tables with the context information
                node_text[text] = node_text[text].split("Given the context information and not prior knowledge")[0] # LlamaParse tries and fails to explain tables
        final_nodes.append(node_text)

    return final_nodes

