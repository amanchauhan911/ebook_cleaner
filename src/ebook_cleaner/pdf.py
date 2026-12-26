from pathlib import Path

import pymupdf


def clean_pdf(src: Path, dst: Path, blocked: list[str]) -> None:
    """Remove link annotations and their visible text for blocked domains."""
    doc = pymupdf.open(src)
    try:
        for page in doc:
            bad_links = [
                link
                for link in page.get_links()
                if link.get("uri")
                and any(domain in link["uri"] for domain in blocked)
            ]
            for link in bad_links:
                page.delete_link(link)
                page.add_redact_annot(link["from"])
            if bad_links:
                page.apply_redactions()
        doc.save(dst, garbage=4, deflate=True)
    finally:
        doc.close()
