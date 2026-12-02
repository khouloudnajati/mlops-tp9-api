import trustme
from pathlib import Path

Path("certs").mkdir(exist_ok=True)

ca = trustme.CA()
cert = ca.issue_cert("localhost", "127.0.0.1")

ca.cert_pem.write_to_path("certs/ca.pem")
cert.private_key_pem.write_to_path("certs/key.pem")
cert.cert_chain_pems[0].write_to_path("certs/cert.pem")

print("Certificats SSL générés avec succès")