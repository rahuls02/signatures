from web3 import Web3
import eth_account
from eth_account import Account
from eth_account.messages import encode_defunct


def sign(m):
    w3 = Web3()

    account_object = Account.create()                 
    public_key = account_object.address                
    private_key = account_object.key                   

    message = encode_defunct(text=m)
    signed_message = Account.sign_message(message, private_key)

    print(
        "Account created:\n"
        f"private key={w3.to_hex(private_key)}\naccount={public_key}\n"
    )

    assert isinstance(signed_message, eth_account.datastructures.SignedMessage)
    return public_key, signed_message


def verify(m, public_key, signed_message):
    # Rebuild the EIP-191 message and recover the signer from the signature
    message = encode_defunct(text=m)
    signer = Account.recover_message(message, signature=signed_message.signature)

    # True if recovered signer matches the provided address
    valid_signature = Web3.to_checksum_address(signer) == Web3.to_checksum_address(public_key)

    assert isinstance(valid_signature, bool), "verify should return a boolean value"
    return valid_signature


if __name__ == "__main__":
    import random
    import string

    for i in range(10):
        m = "".join([random.choice(string.ascii_letters) for _ in range(20)])

        pub_key, signature = sign(m)

        # Modifies every other message so that the signature fails to verify
        if i % 2 == 0:
            m = m + 'a'

        if verify(m, pub_key, signature):
            print("Signed Message Verified")
        else:
            print("Signed Message Failed to Verify")