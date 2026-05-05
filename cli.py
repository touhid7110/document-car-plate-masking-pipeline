from __future__ import annotations

import sys
from pathlib import Path
from typing import Annotated

import typer

from pipeline.logging.audit import AuditLog
from pipeline.pipeline import run_pipeline

app = typer.Typer(help="Mask license plates in documents (PDF, DOCX, PNG, JPG).")


@app.command()
def main(
    input_files: Annotated[list[Path], typer.Argument(help="One or more input document paths")],
    output_dir: Annotated[Path, typer.Option("--output-dir", "-o", help="Directory for output files")] = Path("output"),
    mask: Annotated[str, typer.Option("--mask", help="Masking method: solid | blur | pixelate")] = "solid",
    car_conf: Annotated[float, typer.Option("--car-conf", help="Car detection confidence threshold")] = 0.4,
    plate_conf: Annotated[float, typer.Option("--plate-conf", help="Plate detection confidence threshold")] = 0.5,
    plate_model: Annotated[Path, typer.Option("--plate-model", help="Path to plate detector .pt weights")] = Path("models/license_plate_detector.pt"),
) -> None:
    if mask not in {"solid", "blur", "pixelate"}:
        typer.echo(f"[ERROR] Unknown mask method '{mask}'. Choose: solid, blur, pixelate", err=True)
        raise typer.Exit(code=1)

    output_dir.mkdir(parents=True, exist_ok=True)
    audit = AuditLog()
    had_errors = False

    for input_path in input_files:
        output_path = output_dir / input_path.name
        typer.echo(f"[START] {input_path.name}")
        try:
            doc_audit = run_pipeline(
                input_path=input_path,
                output_path=output_path,
                mask_method=mask,
                car_conf=car_conf,
                plate_conf=plate_conf,
                plate_model_path=plate_model,
            )
            total = doc_audit.total_detections()
            page_count = sum(
                len(rec["pages"]) for rec in doc_audit._records
            )
            typer.echo(f"[DONE]  {input_path.name} — {page_count} page(s), {total} plate(s) masked → {output_path}")
            # Merge records into the shared audit
            for rec in doc_audit._records:
                for page in rec["pages"]:
                    audit.add_page(
                        rec["document"],
                        page["page_index"],
                        page["car_count"],
                        page["detections"],
                    )
        except Exception as exc:
            typer.echo(f"[ERROR] {input_path.name}: {exc}", err=True)
            had_errors = True

    audit.write(
        output_dir=output_dir,
        masking_method=mask,
        car_conf=car_conf,
        plate_conf=plate_conf,
    )

    if had_errors:
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
