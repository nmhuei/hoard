#!/usr/bin/env python3
"""Mint a RadSec home-server certificate signed by the recovered TEARoam CA key.

radsecproxy's `tls outbound { CACertificateFile ca.crt }` will trust any leaf whose
signature chains to that CA -- multi-SAN so the leaf validates whatever hostname
radsecproxy's dynamic-discovery TLS client happens to check (SNI/hostname verify).
"""
import datetime
import ipaddress
import sys

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID

CA_KEY_PATH = sys.argv[1] if len(sys.argv) > 1 else "ca_recovered.key"
CA_CRT_PATH = sys.argv[2] if len(sys.argv) > 2 else "ca.crt"
OUT_CRT = sys.argv[3] if len(sys.argv) > 3 else "server.crt"
OUT_KEY = sys.argv[4] if len(sys.argv) > 4 else "server.key"

SANS = [
    "bore.pub",
    "roam.jeromegroup.org",
    "radsec.jeromegroup.org",
    "jeromegroup.org",
    "*.jeromegroup.org",
    "tearoam.teagod.tech",
]

with open(CA_KEY_PATH, "rb") as f:
    ca_key = serialization.load_pem_private_key(f.read(), password=None)
with open(CA_CRT_PATH, "rb") as f:
    ca_cert = x509.load_pem_x509_certificate(f.read())

server_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "radsec.jeromegroup.org")])
now = datetime.datetime.utcnow()

builder = (
    x509.CertificateBuilder()
    .subject_name(subject)
    .issuer_name(ca_cert.subject)
    .public_key(server_key.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(now - datetime.timedelta(days=1))
    .not_valid_after(now + datetime.timedelta(days=365))
    .add_extension(x509.SubjectAlternativeName([x509.DNSName(n) for n in SANS]), critical=False)
    .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
    .add_extension(
        x509.KeyUsage(
            digital_signature=True, key_encipherment=True, content_commitment=False,
            data_encipherment=False, key_agreement=False, key_cert_sign=False,
            crl_sign=False, encipher_only=False, decipher_only=False,
        ),
        critical=True,
    )
    .add_extension(
        x509.ExtendedKeyUsage([x509.oid.ExtendedKeyUsageOID.SERVER_AUTH]), critical=False
    )
)
cert = builder.sign(private_key=ca_key, algorithm=hashes.SHA256())

with open(OUT_CRT, "wb") as f:
    f.write(cert.public_bytes(serialization.Encoding.PEM))
with open(OUT_KEY, "wb") as f:
    f.write(
        server_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption(),
        )
    )

print("minted", OUT_CRT, "issuer:", cert.issuer.rfc4514_string(), "SANs:", SANS)
