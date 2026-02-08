from concurrent.futures import ThreadPoolExecutor
from logger import log
from strategy import FastStrategy

strategy = FastStrategy()

def process_data(data):
    log(f"Processing {data}")
    return strategy.process(data)

def run_parallel(data_list):
    with ThreadPoolExecutor(max_workers=4) as executor:
        return list(executor.map(process_data, data_list))
