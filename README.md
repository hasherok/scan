# MEV Bot Proxy Contract Address Revealer

This repository contains scripts to reveal the hidden addresses from an MEV bot proxy contract on Unichain.

## What This Script Does

Based on the decompiled proxy contract code, this script reads two critical storage slots:

1. **Administrator Address** (`stor10D6`): The address that has admin privileges over the proxy contract
2. **Implementation Address** (`stor7050`): The actual MEV bot contract that contains the business logic

## Files

- `reveal_mev_bot_addresses.py` - Full version with external dependencies
- `reveal_mev_bot_simple.py` - Simple version using only Python standard library
- `requirements.txt` - Dependencies for the full version

## Usage

### Option 1: Simple Version (Recommended)

```bash
# Edit the script to add your contract address
nano reveal_mev_bot_simple.py

# Update this line with your actual proxy contract address:
CONTRACT_ADDRESS = "0x1234567890abcdef1234567890abcdef12345678"

# Run the script
python3 reveal_mev_bot_simple.py
```

### Option 2: Full Version

```bash
# Install dependencies
pip install -r requirements.txt

# Edit the script to add your contract address
nano reveal_mev_bot_addresses.py

# Update this line with your actual proxy contract address:
CONTRACT_ADDRESS = "0x1234567890abcdef1234567890abcdef12345678"

# Run the script
python3 reveal_mev_bot_addresses.py
```

## How It Works

The script uses the `eth_getStorageAt` RPC method to read the storage slots identified in the decompiled code:

- **Admin Slot**: `0x10d6a54a4754c8869d6886b5f5d7fbfa5b4522237ea5c60d11bc4e7a1ff9390b`
- **Implementation Slot**: `0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3`

It then decodes the raw storage values to extract the Ethereum addresses.

## Output

The script will display:
- The administrator address (who controls the proxy)
- The implementation contract address (the actual MEV bot)

Results are also saved to a JSON file for further analysis.

## Security Note

⚠️ **Warning**: This script reveals potentially sensitive information about the MEV bot's infrastructure. Use responsibly and only on contracts you have permission to analyze.

## Requirements

- Python 3.6+
- Internet connection to access Unichain RPC
- Valid proxy contract address

## Network

Currently configured for **Unichain** (`https://rpc.unichain.world`). To use on other networks, update the `RPC_URL` variable in the script.