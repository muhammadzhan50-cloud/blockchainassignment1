# Contains machine-generated lines — learning project only, not for real data or money.
from datetime import datetime  # generated
from merkle import merkle_root_synthetic  # generated
from storage import (  # generated
    CHAIN_FILE_SUGGESTED,  # generated
    calculate_block_hash_suggested,  # generated
    load_chain_suggested,  # generated
    save_chain_suggested,  # generated
)  # generated


def gen_mine_block(gen_miner_name, gen_filename=CHAIN_FILE_SUGGESTED):  # generated
    gen_data = load_chain_suggested(gen_filename)  # generated
    gen_blocks = gen_data["blocks"]  # generated
    gen_last_block = gen_blocks[-1]  # generated

    gen_reward = f"reward (generated) -> {gen_miner_name}: 50"  # generated
    gen_records = [gen_reward] + list(gen_data["waiting_records"])  # generated
    gen_merkle = merkle_root_synthetic(gen_records)  # generated

    gen_header = {  # generated
        "index": gen_last_block["header"]["index"] + 1,  # generated
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),  # generated
        "prev_hash": gen_last_block["hash"],  # generated
        "merkle_root": gen_merkle,  # generated
        "miner": gen_miner_name,  # generated
        "nonce": 0,  # generated
    }  # generated

    while True:  # generated
        gen_block_hash = calculate_block_hash_suggested(gen_header)  # generated
        if gen_block_hash.startswith("00"):  # generated
            break  # generated
        gen_header["nonce"] = gen_header["nonce"] + 1  # generated

    gen_new_block = {  # generated
        "header": gen_header,  # generated
        "hash": gen_block_hash,  # generated
        "records": gen_records,  # generated
    }  # generated

    gen_data["blocks"].append(gen_new_block)  # generated
    gen_data["waiting_records"] = []  # generated
    save_chain_suggested(gen_data, gen_filename)  # generated

    print(f"Mined Block #{gen_header['index']}")  # generated
    print(f"  Records count: {len(gen_records)}")  # generated
    print(f"  Merkle root:   {gen_merkle}")  # generated
    print(f"  Nonce found:   {gen_header['nonce']}")  # generated
    print(f"  Block hash:    {gen_block_hash}")  # generated
    return gen_new_block  # generated


if __name__ == "__main__":  # generated
    gen_mine_block("Miner1")  # generated