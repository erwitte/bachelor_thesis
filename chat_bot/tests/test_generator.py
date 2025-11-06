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
from utils.process_answers import generate_answer
from utils.bundle_answers import get_reranked_retrieved_data
from utils.translate_to_german import translate_to_german
from datasets import Dataset
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy, answer_correctness
import tests.get_eval_data_de as get_eval_data_de, get_eval_data_en
import tests.get_eval_data_generator_de as get_eval_data_generator_de
from ragas.llms import LangchainLLMWrapper 
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from utils.bm25 import set_up_bm25


load_dotenv()

evaluation_data_raw = get_eval_data_generator_de.get_eval_data()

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
        user_text, user_language = await translate_to_german(question)
        
        print(f"User text after translation: {user_text}, User language: {user_language}")
        retrieved_documents, image = await get_reranked_retrieved_data(user_text)

        generated_answer = await generate_answer(question,user_language, retrieved_documents)

        #ragas_eval_data["question"].append(question)
        #ragas_eval_data["contexts"].append(unified_contexts)
        #ragas_eval_data["ground_truth"].append(ground_truth)
        ragas_eval_list_of_dicts.append({
            "question": question,
            "contexts": retrieved_documents,
            "ground_truth": ground_truth,
            "answer": generated_answer
            # "answer": [] # Not strictly needed for context_precision but good for other metrics
        })

    print("Finished processing. Data prepared for Ragas:")

    dataset_for_ragas = Dataset.from_list(ragas_eval_list_of_dicts)
    chat_model_for_ragas = LangchainLLMWrapper(ChatOpenAI(model="gpt-4o", temperature=0.0))

    print("\nRunning Ragas evaluation for context_precision...")
    results = evaluate(
        dataset=dataset_for_ragas,
        metrics=[faithfulness,
                answer_relevancy,
                answer_correctness ],
        llm=chat_model_for_ragas,
    )

    print("\nEvaluation Results:")
    print(results)

if __name__ == "__main__":

    asyncio.run(process_evaluation_data())