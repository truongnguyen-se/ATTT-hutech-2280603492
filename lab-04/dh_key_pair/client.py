import os
from cryptography.hazmat.primitives import serialization

PEM_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "server_public_key.pem"
)


def generate_client_key_pair(parameters):
    private_key = parameters.generate_private_key()
    public_key = private_key.public_key()
    return private_key, public_key


def derive_shared_secret(private_key, server_public_key):
    shared_key = private_key.exchange(server_public_key)
    return shared_key


def main():
    with open(PEM_PATH, "rb") as f:
        server_public_key = serialization.load_pem_public_key(f.read())

    parameters = server_public_key.parameters()
    private_key, _public_key = generate_client_key_pair(parameters)

    shared_secret = derive_shared_secret(private_key, server_public_key)
    print("Shared Secret:", shared_secret.hex())


if __name__ == "__main__":
    main()
