"""Minimal RFC 1035 DNS wire-format encoder and decoder using only Python stdlib."""

from __future__ import annotations

import ipaddress
import random
import socket
import struct
from dataclasses import dataclass
from typing import List, Tuple

RECORD_TYPES = {
    "A": 1,
    "NS": 2,
    "CNAME": 5,
    "SOA": 6,
    "PTR": 12,
    "MX": 15,
    "TXT": 16,
    "AAAA": 28,
}
TYPE_NAMES = {v: k for k, v in RECORD_TYPES.items()}


@dataclass(frozen=True)
class DnsRecord:
    name: str
    rtype: str
    rclass: int
    ttl: int
    value: str


@dataclass(frozen=True)
class DnsResponse:
    txid: int
    rcode: int
    flags: int
    questions: int
    answers: List[DnsRecord]


def encode_qname(domain: str) -> bytes:
    """Encode a domain name into length-prefixed DNS labels terminated by 0x00."""
    cleaned = domain.strip().strip(".")
    if not cleaned:
        raise ValueError("Domain name must not be empty")
    out = bytearray()
    for label in cleaned.split("."):
        raw = label.encode("idna")
        if len(raw) == 0 or len(raw) > 63:
            raise ValueError(f"Invalid DNS label length for '{label}'")
        out.append(len(raw))
        out.extend(raw)
    out.append(0)
    if len(out) > 255:
        raise ValueError("Encoded domain name exceeds 255 bytes")
    return bytes(out)


def decode_name(packet: bytes, offset: int) -> Tuple[str, int]:
    """Decode a DNS name handling RFC 1035 compression pointers safely."""
    labels: List[str] = []
    jumped = False
    original_next = offset
    seen_offsets = set()
    cur = offset

    while True:
        if cur >= len(packet):
            raise ValueError("Truncated DNS packet while decoding name")
        if cur in seen_offsets:
            raise ValueError("DNS compression pointer loop detected")
        seen_offsets.add(cur)

        length = packet[cur]
        if length == 0:
            if not jumped:
                original_next = cur + 1
            break
        if (length & 0xC0) == 0xC0:
            if cur + 1 >= len(packet):
                raise ValueError("Truncated DNS compression pointer")
            pointer = ((length & 0x3F) << 8) | packet[cur + 1]
            if not jumped:
                original_next = cur + 2
                jumped = True
            cur = pointer
            continue
        if length > 63:
            raise ValueError(f"Unsupported DNS label length byte: {length}")
        cur += 1
        end = cur + length
        if end > len(packet):
            raise ValueError("Truncated DNS label payload")
        labels.append(packet[cur:end].decode("ascii", errors="replace"))
        cur = end

    return ".".join(labels), original_next


def build_query(domain: str, qtype: str = "A", txid: int | None = None, recursion: bool = True) -> Tuple[int, bytes]:
    """Build a raw UDP DNS query message."""
    qtype_upper = qtype.upper()
    if qtype_upper not in RECORD_TYPES:
        raise ValueError(f"Unsupported DNS record type: {qtype}")
    query_id = random.randint(0, 0xFFFF) if txid is None else (txid & 0xFFFF)
    flags = 0x0100 if recursion else 0x0000
    header = struct.pack("!HHHHHH", query_id, flags, 1, 0, 0, 0)
    question = encode_qname(domain) + struct.pack("!HH", RECORD_TYPES[qtype_upper], 1)
    return query_id, header + question


def _parse_rdata(packet: bytes, rtype_code: int, rdata_start: int, rdlength: int) -> str:
    rdata_end = rdata_start + rdlength
    if rdata_end > len(packet):
        raise ValueError("Truncated DNS RDATA section")
    rdata = packet[rdata_start:rdata_end]

    if rtype_code == 1 and rdlength == 4:
        return str(ipaddress.IPv4Address(rdata))
    if rtype_code == 28 and rdlength == 16:
        return str(ipaddress.IPv6Address(rdata))
    if rtype_code in (2, 5, 12):
        target, _ = decode_name(packet, rdata_start)
        return target
    if rtype_code == 15 and rdlength >= 3:
        pref = struct.unpack("!H", rdata[:2])[0]
        exchange, _ = decode_name(packet, rdata_start + 2)
        return f"{pref} {exchange}"
    if rtype_code == 16:
        parts: List[str] = []
        idx = 0
        while idx < len(rdata):
            seg_len = rdata[idx]
            idx += 1
            parts.append(rdata[idx : idx + seg_len].decode("utf-8", errors="replace"))
            idx += seg_len
        return "".join(parts)
    return rdata.hex()


def parse_response(packet: bytes) -> DnsResponse:
    """Parse a raw RFC 1035 DNS response packet."""
    if len(packet) < 12:
        raise ValueError("DNS packet shorter than 12-byte header")
    txid, flags, qdcount, ancount, _nscount, _arcount = struct.unpack("!HHHHHH", packet[:12])
    rcode = flags & 0x000F
    offset = 12

    for _ in range(qdcount):
        _, offset = decode_name(packet, offset)
        if offset + 4 > len(packet):
            raise ValueError("Truncated DNS question section")
        offset += 4

    answers: List[DnsRecord] = []
    for _ in range(ancount):
        name, offset = decode_name(packet, offset)
        if offset + 10 > len(packet):
            raise ValueError("Truncated DNS answer header")
        rtype_code, rclass, ttl, rdlength = struct.unpack("!HHIH", packet[offset : offset + 10])
        offset += 10
        value = _parse_rdata(packet, rtype_code, offset, rdlength)
        offset += rdlength
        answers.append(
            DnsRecord(
                name=name,
                rtype=TYPE_NAMES.get(rtype_code, f"TYPE{rtype_code}"),
                rclass=rclass,
                ttl=ttl,
                value=value,
            )
        )

    return DnsResponse(txid=txid, rcode=rcode, flags=flags, questions=qdcount, answers=answers)


def query_dns(
    domain: str,
    qtype: str = "A",
    server: str = "8.8.8.8",
    port: int = 53,
    timeout: float = 3.0,
) -> dict:
    """Send a UDP DNS query and return a structured result dict."""
    import time

    txid, payload = build_query(domain, qtype=qtype)
    start = time.perf_counter()
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.settimeout(timeout)
        sock.sendto(payload, (server, port))
        raw, addr = sock.recvfrom(4096)
    elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
    resp = parse_response(raw)
    if resp.txid != txid:
        raise ValueError(f"Transaction ID mismatch: expected {txid}, got {resp.txid}")
    return {
        "domain": domain,
        "qtype": qtype.upper(),
        "server": f"{addr[0]}:{addr[1]}",
        "rcode": resp.rcode,
        "latency_ms": elapsed_ms,
        "answers": [a.__dict__ for a in resp.answers],
    }
