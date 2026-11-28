from fpdf import FPDF
import json
import os

class RFPGenerator:
    def generate_all(self, output_dir: str):
        os.makedirs(output_dir, exist_ok=True)
        self._write(output_dir, "spec_div26_switchgear.pdf", "13.8kV, 2000A, 65kAIC, NEMA-3R, IBC-2024, DDP, Crane, FAT.")
        self._write(output_dir, "bid_vendor_a_apex.pdf", "Apex Bid: $410k. Excludes: Crane, Seismic, FAT. Rating: kW.")
        self._write(output_dir, "bid_vendor_b_voltcore.pdf", "VoltCore Bid: $468k. DDP. Rating: 50kAIC.")
        self._write(output_dir, "bid_vendor_c_titan.pdf", "Titan Bid: $492k. 14 week lead time. Missing UL Cert.")

        with open(os.path.join(output_dir, "ground_truth.json"), "w") as f:
            json.dump({"status": "generated"}, f)

    def _write(self, output_dir: str, name: str, text: str):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", size=12)
        pdf.cell(200, 10, text=text, new_x="LMARGIN", new_y="NEXT", align='L')
        pdf.output(os.path.join(output_dir, name))

if __name__ == "__main__":
    RFPGenerator().generate_all("data")
