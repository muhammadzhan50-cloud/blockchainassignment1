# Contains machine-generated (auto) lines — learning project only, not for real data or money.
import sys  # auto
from merkle import get_merkle_proof_synthetic, verify_merkle_proof_synthetic  # auto
from mining import gen_mine_block  # auto
from storage import (  # auto
    CHAIN_FILE_SUGGESTED,  # auto
    add_waiting_record_suggested,  # auto
    load_chain_suggested,  # auto
)  # auto
from verify import check_chain_neural  # auto

AUTHOR_AUTO = "Muhammadzhan"  # auto  <-- өз толық аты-жөніңді жаз


def auto_show_header(miner_name, filename=CHAIN_FILE_SUGGESTED):  # auto
    data = load_chain_suggested(filename)  # auto
    block_count = len(data["blocks"])  # auto
    print("\n=== My Blockchain ===   author:", AUTHOR_AUTO, "  interface: automatic")  # auto
    print(f"Miner: {miner_name}   file: {filename}   blocks: {block_count}")  # auto
    print("1. Add a record")  # auto
    print("2. Show waiting records")  # auto
    print("3. Mine")  # auto
    print("4. Verify")  # auto
    print("5. Show blocks and block details")  # auto
    print("6. Check a record with a Merkle proof")  # auto
    print("0. Exit")  # auto


def auto_add_record(filename=CHAIN_FILE_SUGGESTED):  # auto
    record = input("Enter record (e.g. Alice -> Bob: 30): ").strip()  # auto
    if not record:  # auto
        print("Empty record skipped.")  # auto
        return  # auto
    count = add_waiting_record_suggested(record, filename)  # auto
    print(f"Added. Waiting records: {count}")  # auto


def auto_show_waiting(filename=CHAIN_FILE_SUGGESTED):  # auto
    data = load_chain_suggested(filename)  # auto
    waiting = data["waiting_records"]  # auto
    if len(waiting) == 0:  # auto
        print("No waiting records.")  # auto
        return  # auto
    print("Waiting records:")  # auto
    for i, rec in enumerate(waiting):  # auto
        print(f"  {i}. {rec}")  # auto


def auto_show_blocks(filename=CHAIN_FILE_SUGGESTED):  # auto
    data = load_chain_suggested(filename)  # auto
    for block in data["blocks"]:  # auto
        h = block["header"]  # auto
        print(f"\n--- Block #{h['index']} ---")  # auto
        print(f"  Time:        {h['timestamp']}")  # auto
        print(f"  Prev hash:   {h['prev_hash']}")  # auto
        print(f"  Merkle root: {h['merkle_root']}")  # auto
        print(f"  Miner:       {h['miner']}")  # auto
        print(f"  Nonce:       {h['nonce']}")  # auto
        print(f"  Hash:        {block['hash']}")  # auto
        print("  Records:")  # auto
        for i, rec in enumerate(block["records"]):  # auto
            print(f"    [{i}] {rec}")  # auto


def auto_check_merkle_proof(filename=CHAIN_FILE_SUGGESTED):  # auto
    data = load_chain_suggested(filename)  # auto
    blocks = data["blocks"]  # auto
    try:  # auto
        block_num = int(input(f"Block number (0..{len(blocks) - 1}): "))  # auto
        block = blocks[block_num]  # auto
    except (ValueError, IndexError):  # auto
        print("Invalid block number.")  # auto
        return  # auto

    records = block["records"]  # auto
    for i, rec in enumerate(records):  # auto
        print(f"  [{i}] {rec}")  # auto

    try:  # auto
        rec_idx = int(input("Record index to check: "))  # auto
        record = records[rec_idx]  # auto
    except (ValueError, IndexError):  # auto
        print("Invalid record index.")  # auto
        return  # auto

    proof = get_merkle_proof_synthetic(records, rec_idx)  # auto
    root = block["header"]["merkle_root"]  # auto
    is_valid = verify_merkle_proof_synthetic(record, proof, root)  # auto

    print(f"Merkle proof steps ({len(proof)}):")  # auto
    for step in proof:  # auto
        print(f"  {step['side']}: {step['hash']}")  # auto
    print("Merkle root:", root)  # auto
    print("Proof valid:", is_valid)  # auto


def auto_main():  # auto
    if len(sys.argv) > 1:  # auto
        miner_name = sys.argv[1]  # auto
    else:  # auto
        miner_name = input("Enter miner name (e.g. Miner1): ").strip() or "Miner1"  # auto

    filename = CHAIN_FILE_SUGGESTED  # auto

    while True:  # auto
        auto_show_header(miner_name, filename)  # auto
        choice = input("Choose option: ").strip()  # auto

        if choice == "1":  # auto
            auto_add_record(filename)  # auto
        elif choice == "2":  # auto
            auto_show_waiting(filename)  # auto
        elif choice == "3":  # auto
            gen_mine_block(miner_name, filename)  # auto
        elif choice == "4":  # auto
            valid, message = check_chain_neural(filename)  # auto
            print(message)  # auto
        elif choice == "5":  # auto
            auto_show_blocks(filename)  # auto
        elif choice == "6":  # auto
            auto_check_merkle_proof(filename)  # auto
        elif choice == "0":  # auto
            print("Bye!")  # auto
            break  # auto
        else:  # auto
            print("Invalid choice.")  # auto


if __name__ == "__main__":  # auto
    auto_main()  # auto