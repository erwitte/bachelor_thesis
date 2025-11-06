import sys
import os

# Get the absolute path of the directory containing the current script (tests/)
current_script_dir = os.path.dirname(os.path.abspath(__file__))

# Get the absolute path of the project root directory (one level up from tests/)
project_root_dir = os.path.dirname(current_script_dir)

# Add the project root directory to the Python path
if project_root_dir not in sys.path:
    sys.path.insert(0, project_root_dir)

import asyncio
from utils.knowledge_database import find_text_confluence
from utils.rerank import rerank_documents
from datasets import Dataset
from ragas import evaluate
from ragas.metrics import context_precision, context_recall
import tests.get_eval_data_de as get_eval_data_de
from ragas.llms import LangchainLLMWrapper 
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from utils.bm25 import set_up_bm25, get_confluence_bm25_retrieved
from utils.bundle_answers import get_reranked_retrieved_data

load_dotenv()

evaluation_data_raw = get_eval_data_de.get_eval_data()

# --- 4. Generate Data for Ragas Evaluation ---
ragas_eval_data = {
    "question": [],
    "contexts": [],
    "ground_truth": []
    # "answer": [] # Not strictly needed for context_precision but good for other metrics
}
ragas_eval_list_of_dicts = []


# Define an async function to contain the await call
async def process_evaluation_data():
    await set_up_bm25()
    print("Processing evaluation data and retrieving contexts...")
    for item in evaluation_data_raw:
        question = item["question"]
        ground_truth = item["ground_truth"]

        # Retrieve contexts from DB
        reranked_contexts, images = await get_reranked_retrieved_data(question) # This will rerank the retrieved contexts, ignore images

        ragas_eval_list_of_dicts.append({
            "question": question,
            "contexts": reranked_contexts,
            "ground_truth": ground_truth
            # "answer": [] # Not strictly needed for context_precision but good for other metrics
        })
        # If you were also generating an answer with an LLM, you'd add it here:
        # llm_answer = await generate_llm_answer(question, retrieved_contexts) # if this also becomes async
        # ragas_eval_data["answer"].append(llm_answer)

    print("Finished processing. Data prepared for Ragas:")
    # print(ragas_eval_data) # Uncomment to inspect

    # Convert to Hugging Face Dataset
    #ragas_dataset = Dataset.from_dict(ragas_eval_data)
    dataset_for_ragas = Dataset.from_list(ragas_eval_list_of_dicts)
    chat_model_for_ragas = LangchainLLMWrapper(ChatOpenAI(model="gpt-4o", temperature=0.0))

    print("\nRunning Ragas evaluation...")
    results = evaluate(
        dataset=dataset_for_ragas,
        metrics=[context_precision,
                context_recall],
        llm=chat_model_for_ragas,
    )

    print("\nEvaluation Results:")
    print(results)

if __name__ == "__main__":

    asyncio.run(process_evaluation_data())