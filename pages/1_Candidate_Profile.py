from pathlib import Path
import runpy

source = Path(__file__).resolve().parents[1] / "frontend" / "pages" / "1_Candidate_Profile.py"
runpy.run_path(str(source), run_name="__main__")
