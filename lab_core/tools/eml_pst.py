"""Decode MIME recursively. PST tasks require a pre-exported, authorized shard."""
from email.parser import BytesParser
from email.policy import default
from pathlib import Path


def parse(data):
    return BytesParser(policy=default).parsebytes(data)


def inspect(data):
    from . import spans_for
    message = parse(data)
    result = {}
    for k, v in message.items():
        key = f"header:{k}"
        result[key] = (result.get(key, "")+" "+str(v)).strip()
    bodies = []
    for part in message.walk():
        filename = part.get_filename()
        if part.is_multipart():
            continue
        if filename:
            result["attachment:"+filename] = filename
            for key, value in spans_for(Path(filename).suffix, part.get_payload(decode=True)).items():
                result[f"attachment:{filename}#{key}"] = value
        elif part.get_content_maintype() == "text":
            bodies.append(part.get_content())
    result["body"] = "\n".join(bodies)
    return result


def pst_shard(directory):
    from .filesystem import files
    return {name: inspect(p.read_bytes()) for name,p in files(directory).items()
            if name.lower().endswith(".eml")}
