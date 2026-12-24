"""Extract one searchable span per physical page, and audit hidden PDF fields."""
from io import BytesIO

import pdfplumber
from pypdf import PdfReader
from pypdf.errors import PdfReadError


def annotations(obj):
    items = obj.get("/Annots")
    for entry in items.get_object() if items else ():
        yield entry.get_object()


def inspect(data, metadata=False):
    out = {}
    with pdfplumber.open(BytesIO(data)) as doc:
        for i, page in enumerate(doc.pages, 1):
            out[f"page:{i}"] = page.extract_text() or ""
            page.close()
    if not metadata:
        return out

    reader = PdfReader(BytesIO(data))
    for key, value in (reader.metadata or {}).items():
        out["metadata:" + str(key)] = f"{key} {value}"
    for i, obj in enumerate([reader.root_object, *reader.pages]):
        if "/Metadata" in obj:
            raw = obj["/Metadata"].get_data()
            out[f"xmp:{i}"] = raw.decode("utf-8-sig")
        for j, annotation in enumerate(annotations(obj)):
            fields = [str(v.get_object()) for k, v in annotation.items()
                      if k not in ("/P", "/Parent", "/AP")]
            if "/A" in annotation:
                fields.append(str(annotation["/A"].get("/URI", "")))
            out[f"annotation:{i}:{j}"] = "\n".join(fields)
    try:
        xmp = reader.xmp_metadata
    except PdfReadError:
        # Retain the raw stream above even if the higher-level RDF parser rejects it.
        out["xmp_error"] = "invalid_xmp"
    else:
        if xmp:
            out["metadata:xmp"] = xmp.stream.get_data().decode("utf-8-sig")
    for name in reader.attachments:
        out["embedded:" + name] = name
    return out


def attachments(data):
    reader = PdfReader(BytesIO(data))
    for name, blobs in reader.attachments.items():
        for blob in blobs:
            yield name, blob
    # A file annotation need not have an entry in the document name tree.
    for page in reader.pages:
        for annot in annotations(page):
            if "/FS" in annot:
                spec = annot["/FS"]
                for key, blob in spec["/EF"].items():
                    yield str(spec.get(key, spec.get("/F", ""))), blob.get_object().get_data()
