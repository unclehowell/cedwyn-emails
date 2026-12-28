#!/usr/bin/env python3
"""Regression check: dashboard lock. Exit 1 on regression."""
import re,sys
from pathlib import Path
h=Path("public/index.html").read_text()
checks={
 "dashboard present":'id="dash"' in h,
 "lock css present":'dashboard-lock' in h,
 "non-dashboard hidden":'body:not(.show-all)' in h,
 "gauges present":'d-gauges' in h and '1,805' in h,
 "bars present":'d-months' in h and 'd-inst' in h,
 "modal present":'dash-modal' in h,
 "no CRM identifiers":not re.search(r"hubspot_task:\d+",h),
 "webmcp present":Path("public/.well-known/mcp.json").exists(),
}
for k,v in checks.items(): print(("PASS " if v else "FAIL ")+k)
sys.exit(0 if all(checks.values()) else 1)
