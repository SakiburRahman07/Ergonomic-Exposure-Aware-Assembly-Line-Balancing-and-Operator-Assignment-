# Posture rating instructions (RULA, posture-only)
You will rate 100 still images of an operator assembling a gear train (frontal camera view). Rate each image independently and WITHOUT seeing any skeleton output.
Copy `rating_sheet_blank.csv` to `ratings/rater_<yourid>.csv`, fill `rater_id` and the columns, and do not share it with the other rater until both are finished.

Score each side visible (L = operator's left). Use the original RULA tables (McAtamney & Corlett 1993) for: upper arm 1-6, lower arm 1-3, wrist 1-4, neck 1-6, trunk 1-6, then the grand score.
**Use exactly these fixed conventions (same as the software; do not judge them from the image):** muscle-use +1 (repetitive), force/load 0, wrist twist 1, legs 1 (standing, balanced),
shoulder raised 0, arm supported 0, wrist radial/ulnar deviation 0 (cannot be judged), neck/trunk twist or side-bend adjustment only if clearly >= 15 degrees, abduction / forearm out-to-side
adjustment only if clearly >= 30 degrees. Trunk: 0-20 deg flexion = 2, 20-60 = 3, >60 = 4. If a joint is hidden, leave that cell empty and mark unusable=Y only if the whole posture cannot be scored.
Confidence: 1 = guess, 2 = fairly sure, 3 = certain. Rate each image once; do not revise after finishing.
