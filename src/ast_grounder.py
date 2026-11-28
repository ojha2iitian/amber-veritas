import fitz
import pdfplumber
import json
from typing import List, Dict, Any

class DocumentASTGrounder:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path

    def parse(self) -> List[Dict[str, Any]]:
        ast_nodes = []
        with pdfplumber.open(self.pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages):
                # Extract text blocks
                for b_idx, char in enumerate(page.chars):
                    # Using character-level bbox for O(1) citation grounding
                    node_id = f"::p{page_num:02d}::c{b_idx:05d}"
                    ast_nodes.append({
                        "node_id": node_id,
                        "page": page_num,
                        "bbox": [char["x0"], char["top"], char["x1"], char["bottom"]],
                        "text": char["text"]
                    })
                # Extract tables
                for t_idx, table in enumerate(page.extract_tables()):
                    node_id = f"::p{page_num:02d}::tbl{t_idx:02d}"
                    ast_nodes.append({
                        "node_id": node_id,
                        "page": page_num,
                        "bbox": page.tables[t_idx].bbox,
                        "type": "table",
                        "data": table
                    })
        return ast_nodes

    def verify_citation(self, node_id: str, ast: List[Dict[str, Any]]) -> bool:
        return any(node["node_id"] == node_id for node in ast)
