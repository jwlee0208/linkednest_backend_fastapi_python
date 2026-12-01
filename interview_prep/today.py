"""Print today's problem. Usage: python today.py [YYYY-MM-DD start date]  (default start = START_DATE file or today)."""
import datetime, pathlib, sys, runpy

root = pathlib.Path(__file__).parent
days = sorted((root / "days").glob("day*.py"))
sf = root / "START_DATE"
if len(sys.argv) > 1: start = datetime.date.fromisoformat(sys.argv[1]); sf.write_text(str(start))
elif sf.exists(): start = datetime.date.fromisoformat(sf.read_text().strip())
else: start = datetime.date.today(); sf.write_text(str(start))
idx = (datetime.date.today() - start).days
if idx >= len(days): print(f"All {len(days)} days done. Add more under days/."); sys.exit()
f = days[idx]
print(f"=== Day {idx + 1}/{len(days)}: {f.name} ===")
print(runpy.run_path(str(f))["__doc__"] if False else f.read_text().split('"""')[1])
print("Steps: 1) solve the simple approach yourself first  2) state time/space  3) improve  4) python", f)
