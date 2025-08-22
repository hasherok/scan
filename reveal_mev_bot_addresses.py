#!/usr/bin/env python3
"""
MEV Bot Proxy Contract Address Revealer
This script reads storage slots from a proxy contract to reveal:
1. The implementation contract address
2. The administrator address
"""

import json
import requests
from eth_abi import decode
from eth_utils import to_checksum_address

class MEVBotAddressRevealer:
    def __init__(self, rpc_url, contract_address):
        self.rpc_url = rpc_url
        self.contract_address = contract_address
        
        # Storage slot hashes from the decompiled code
        self.admin_slot = "0x10d6a54a4754c8869d6886b5f5d7fbfa5b4522237ea5c60d11bc4e7a1ff9390b"
        self.implementation_slot = "0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2c036e5a723fd8ee048ed3f8c3"
    
    def get_storage_at(self, slot):
        """Get storage value at a specific slot"""
        payload = {
            "jsonrpc": "2.0",
            "method": "eth_getStorageAt",
            "params": [
                self.contract_address,
                slot,
                "latest"
            ],
            "id": 1
        }
        
        try:
            response = requests.post(self.rpc_url, json=payload)
            response.raise_for_status()
            result = response.json()
            
            if "error" in result:
                raise Exception(f"RPC Error: {result['error']}")
            
            return result["result"]
        except Exception as e:
            print(f"Error getting storage at slot {slot}: {e}")
            return None
    
    def decode_address(self, storage_value):
        """Decode storage value to address"""
        if not storage_value or storage_value == "0x0":
            return None
        
        # Remove padding and convert to address
        try:
            # Remove 0x prefix and pad to 64 characters
            hex_value = storage_value[2:].zfill(64)
            # Take last 20 bytes (40 hex chars) for address
            address_hex = "0x" + hex_value[-40:]
            return to_checksum_address(address_hex)
        except Exception as e:
            print(f"Error decoding address from {storage_value}: {e}")
            return None
    
    def reveal_addresses(self):
        """Reveal the implementation and admin addresses"""
        print(f"🔍 Analyzing MEV Bot Proxy Contract: {self.contract_address}")
        print("=" * 60)
        
        # Get admin address
        print(f"📋 Reading admin storage slot: {self.admin_slot}")
        admin_storage = self.get_storage_at(self.admin_slot)
        if admin_storage:
            admin_address = self.decode_address(admin_storage)
            print(f"👑 Administrator Address: {admin_address}")
        else:
            print("❌ Failed to read admin storage")
        
        print()
        
        # Get implementation address
        print(f"📋 Reading implementation storage slot: {self.implementation_slot}")
        impl_storage = self.get_storage_at(self.implementation_slot)
        if impl_storage:
            impl_address = self.decode_address(impl_storage)
            print(f"🔧 Implementation Contract Address: {impl_address}")
        else:
            print("❌ Failed to read implementation storage")
        
        print()
        print("=" * 60)
        
        return {
            "admin": admin_address,
            "implementation": impl_address
        }

def main():
    # Configuration - Update these values
    RPC_URL = "https://rpc.unichain.world"  # Unichain RPC endpoint
    CONTRACT_ADDRESS = "0x..."  # Replace with actual proxy contract address
    
    if CONTRACT_ADDRESS == "0x...":
        print("❌ Please update the CONTRACT_ADDRESS in the script with the actual proxy contract address")
        return
    
    # Create revealer instance
    revealer = MEVBotAddressRevealer(RPC_URL, CONTRACT_ADDRESS)
    
    # Reveal addresses
    addresses = revealer.reveal_addresses()
    
    # Save results to file
    if addresses["admin"] or addresses["implementation"]:
        results = {
            "proxy_contract": CONTRACT_ADDRESS,
            "admin_address": addresses["admin"],
            "implementation_address": addresses["implementation"],
            "network": "Unichain",
            "timestamp": requests.get("https://worldtimeapi.org/api/timezone/Etc/UTC").json()["datetime"]
        }
        
        filename = f"mev_bot_addresses_{CONTRACT_ADDRESS[:10]}.json"
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"💾 Results saved to: {filename}")

if __name__ == "__main__":
    main()