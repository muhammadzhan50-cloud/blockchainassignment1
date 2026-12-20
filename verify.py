# Contains machine-generated (neural) lines — learning project only, not for real data or money.
from merkle import merkle_root_synthetic  # neural
from storage import (  # neural
    CHAIN_FILE_SUGGESTED,  # neural
    calculate_block_hash_suggested,  # neural
    load_chain_suggested,  # neural
)  # neural


def check_chain_neural(filename=CHAIN_FILE_SUGGESTED):  # neural
    data = load_chain_suggested(filename)  # neural
    blocks = data["blocks"]  # neural

    if len(blocks) == 0:  # neural
        return False, "Blockchain is empty (neural)"  # neural

    for i in range(len(blocks)):  # neural
        block = blocks[i]  # neural
        header = block["header"]  # neural
        records = block["records"]  # neural

        if header["index"] != i:  # neural
            return False, f"Block {i}: wrong block number (neural)"  # neural

        if i == 0:  # neural
            if header["prev_hash"] != "":  # neural
                return False, "Block 0: genesis prev_hash must be empty (neural)"  # neural
        else:  # neural
            if header["prev_hash"] != blocks[i - 1]["hash"]:  # neural
                return False, f"Block {i}: wrong previous block hash (neural)"  # neural

        computed_merkle = merkle_root_synthetic(records)  # neural
        if computed_merkle != header["merkle_root"]:  # neural
            return False, f"Block {i}: wrong Merkle root (neural)"  # neural

        computed_hash = calculate_block_hash_suggested(header)  # neural
        if computed_hash != block["hash"]:  # neural
            return False, f"Block {i}: wrong block hash (neural)"  # neural

        if i > 0 and not block["hash"].startswith("00"):  # neural
            return False, f"Block {i}: hash does not start with 00 (neural)"  # neural

    return True, "Blockchain is valid (neural)"  # neural


if __name__ == "__main__":  # neural
    valid, message = check_chain_neural()  # neural
    print(message)  # neural