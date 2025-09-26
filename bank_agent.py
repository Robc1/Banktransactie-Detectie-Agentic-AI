#bank_agent.py
from analysis import *
from agent_logic import *
from report import *

if __name__ == "__main__":
    file = load_file()
    flagged_results = rule_based_detection(file)
    classifications = []
    for result in flagged_results:
        classification = LLM_classification(result[0], result[1])
        classifications.append(classification)
        
    generate_report(classifications)
    


