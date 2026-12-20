# Contains machine-generated (suggested) lines — learning project only, not for real data or money.
import json  # suggested
import os  # suggested
from datetime import datetime  # suggested
from myhash import sha256_hex_borrowed  # suggested
from merkle import merkle_root_synthetic  # suggested

CHAIN_FILE_SUGGESTED = "chain.json"  # suggested


def header_to_string_suggested(header):  # suggested
    return (  # suggested
        f"{header['index']}|"  # suggested
        f"{header['timestamp']}|"  # suggested
        f"{header['prev_hash']}|"  # suggested
        f"{header['merkle_root']}|"  # suggested
        f"{header['miner']}|"  # suggested
        f"{header['nonce']}"  # suggested
    )  # suggested


def calculate_block_hash_suggested(header):  # suggested
    return sha256_hex_borrowed(header_to_string_suggested(header))  # suggested


def create_genesis_block_suggested():  # suggested
    records = ["Genesis block - assisted by Gemini"]  # suggested
    header = {  # suggested
        "index": 0,  # suggested
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),  # suggested
        "prev_hash": "",  # suggested
        "merkle_root": merkle_root_synthetic(records),  # suggested
        "miner": "system",  # suggested
        "nonce": 0,  # suggested
    }  # suggested
    block_hash = calculate_block_hash_suggested(header)  # suggested
    return {  # suggested
        "header": header,  # suggested
        "hash": block_hash,  # suggested
        "records": records,  # suggested
    }  # suggested


def load_chain_suggested(filename=CHAIN_FILE_SUGGESTED):  # suggested
    if not os.path.exists(filename):  # suggested
        data = {  # suggested
            "blocks": [create_genesis_block_suggested()],  # suggested
            "waiting_records": [],  # suggested
        }  # suggested
        save_chain_suggested(data, filename)  # suggested
        return data  # suggested
    with open(filename, "r", encoding="utf-8") as f:  # suggested
        return json.load(f)  # suggested


def save_chain_suggested(data, filename=CHAIN_FILE_SUGGESTED):  # suggested
    with open(filename, "w", encoding="utf-8") as f:  # suggested
        json.dump(data, f, indent=2, ensure_ascii=False)  # suggested


def add_waiting_record_suggested(record, filename=CHAIN_FILE_SUGGESTED):  # suggested
    data = load_chain_suggested(filename)  # suggested
    data["waiting_records"].append(record)  # suggested
    save_chain_suggested(data, filename)  # suggested
    return len(data["waiting_records"])  # suggested


if __name__ == "__main__":  # suggested
    data = load_chain_suggested()  # suggested
    print("Blocks:", len(data["blocks"]), "Genesis hash:", data["blocks"][0]["hash"])  # suggested