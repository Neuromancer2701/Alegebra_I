#!/usr/bin/env python3
"""
Galaxy of Algebra  -- RPG Mission Generator
Character:  Malachi, Space Cadet aboard the UNSS Equinox

Missions 04–10  (Missions 01–03 already completed in basic training)

Run:    python3 generate_rpg.py
Output: rpg_quests/    -- printable mission sheets
        rpg_debriefs/  -- answer debrief sheets
        character_sheet.pdf
"""

from fpdf import FPDF
import os

BASE         = os.path.dirname(__file__)
QUEST_DIR    = os.path.join(BASE, "rpg_quests")
DEBRIEF_DIR  = os.path.join(BASE, "rpg_debriefs")
os.makedirs(QUEST_DIR,   exist_ok=True)
os.makedirs(DEBRIEF_DIR, exist_ok=True)

CADET_NAME = "Malachi"
SHIP_NAME  = "UNSS Equinox"

# ── Colour palette ────────────────────────────────────────────────────────────
NAVY      = (13,  27,  42)
NAVY_MID  = (25,  50,  90)
GOLD      = (200, 155,   0)
SKY       = (215, 232, 255)
PALE_GOLD = (255, 250, 215)
WHITE     = (255, 255, 255)
DARK      = (20,  20,  40)
GRAY      = (120, 120, 140)
LT_GRAY   = (238, 238, 246)
GREEN     = (20,  130,  55)
RED       = (170,  30,  30)
GOLD_TEXT = (160, 120,   0)

# ── XP helpers ────────────────────────────────────────────────────────────────
def problem_xp(idx: int, total: int) -> int:
    """XP value for problem idx (1-based)."""
    if total <= 7:  return 10
    if idx <= 10:   return 10
    if idx <= 18:   return 15
    return 25

def max_xp(total: int) -> int:
    return sum(problem_xp(i + 1, total) for i in range(total))

# Rank thresholds: (min_pct, label, stars, flavour)
RANKS = [
    (0.95, "ADMIRAL",     5, "Outstanding! Sector fully cleared."),
    (0.85, "COMMANDER",   4, "Excellent work, officer."),
    (0.70, "LIEUTENANT",  3, "Solid performance. Keep pushing."),
    (0.50, "ENSIGN",      2, "Mission passed  -- review your work."),
    (0.00, "CADET",       1, "Keep training. The galaxy awaits."),
]

# ── Mission data ──────────────────────────────────────────────────────────────
# Fields: number, codename, sector, difficulty (1-5), stat,
#         briefing, example_title, example_body, problems, answers

MISSIONS = []

# ══ Mission 04 ═══════════════════════════════════════════════════════════════
MISSIONS.append(dict(
    number=4,
    codename="Operation: Two-Step",
    sector="Sector Omega-4  |  Reactor Bay",
    difficulty=2,
    stat="REACTOR CORE",
    briefing=(
        "MISSION ALERT  -- Priority 2\n\n"
        f"Cadet {CADET_NAME}, the {SHIP_NAME}'s main reactor has gone offline after an "
        "ion storm. Engineering has traced the fault to seven two-step lock equations "
        "in the restart sequence. Solve them all to bring the ship back to full power.\n\n"
        "Chief Engineer:  \"Undo addition or subtraction FIRST, then multiplication "
        "or division. Think of it as peeling layers off the variable.\""
    ),
    example_title="Commander's Log  -- Example: Solve  2x + 5 = 17",
    example_body=(
        "Step 1:  Subtract 5 from both sides\n"
        "            2x = 12\n\n"
        "Step 2:  Divide both sides by 2\n"
        "            x = 6\n\n"
        "Verify: 2(6) + 5 = 12 + 5 = 17   [REACTOR LOCK CLEARED]"
    ),
    problems=[
        "1)  Solve:  3x + 4 = 19",
        "2)  Solve:  5y - 8 = 22",
        "3)  Solve:  x/3 + 7 = 12",
        "4)  Solve:  4n - 10 = -2",
        "5)  Solve:  -2w + 9 = 1",
        "6)  Solve:  m/5 - 3 = 4",
        "7)  Solve:  6a + 11 = -1",
    ],
    answers=[
        "1)  3x = 15,  x = 5",
        "2)  5y = 30,  y = 6",
        "3)  x/3 = 5,  x = 15",
        "4)  4n = 8,  n = 2",
        "5)  -2w = -8,  w = 4",
        "6)  m/5 = 7,  m = 35",
        "7)  6a = -12,  a = -2",
    ],
))

# ══ Mission 05 ═══════════════════════════════════════════════════════════════
MISSIONS.append(dict(
    number=5,
    codename="Asteroid Storm Alpha",
    sector="Kuiper Belt  |  Navigation Hazard Zone",
    difficulty=3,
    stat="REACTOR CORE",
    briefing=(
        "MISSION ALERT  -- Priority 3\n\n"
        f"Cadet {CADET_NAME}, sensors detect a massive asteroid storm blocking our "
        "route. The navigation computer must calculate debris trajectories  -- each one "
        "involves the Distributive Property. Expand the parentheses and combine like "
        "terms to plot a clear course through the field.\n\n"
        "Navigation Officer:  \"Distribute the coefficient to every term inside the "
        "parentheses first. Then collect like terms to get our heading.\""
    ),
    example_title="Commander's Log  -- Example: Simplify  3(2x + 4) - 5x",
    example_body=(
        "Step 1:  Distribute the 3\n"
        "            6x + 12 - 5x\n\n"
        "Step 2:  Combine like terms  (6x - 5x)\n"
        "            x + 12\n\n"
        "Trajectory confirmed. Asteroid field navigated."
    ),
    problems=[
        "1)  Simplify:  4(x + 3) + 2x",
        "2)  Simplify:  5(2y - 1) + 3y",
        "3)  Simplify:  2(3a + 4) - (a + 5)",
        "4)  Simplify:  -3(x - 6) + 2x",
        "5)  Solve:  2(x + 3) = 16",
        "6)  Solve:  4(2n - 1) + 3 = 19",
        "7)  Solve:  3(y + 5) - 2y = 20",
        "8)  Simplify:  6(x - 2) + 3(x + 1)",
        "9)  Simplify:  -(3x - 4) + 5x",
        "10)  Simplify:  4(2m - 3) - 2(m + 1)",
        "11)  Simplify:  3(a + 2b) - 2(a - b)",
        "12)  Solve:  5(x - 4) = 0",
        "13)  Solve:  3(2x + 1) - 5 = 22",
        "14)  Solve:  -2(x - 4) = 10",
        "15)  Solve:  4(3x + 2) = 2(5x + 8)",
        "16)  Simplify:  7a - 3(2a - 1) + 5",
        "17)  Simplify:  2(4x - 3) - (3x + 1) + 8",
        "18)  Solve:  6(x + 2) - 3(x - 1) = 27",
        "19)  A shield panel has length (3x + 4) and width 2.\n"
             "     Write and simplify an expression for its perimeter.",
        "20)  Simplify:  5(2x - 1) - 3(x + 2) + 4(x - 3)",
    ],
    answers=[
        "1)  4x + 12 + 2x = 6x + 12",
        "2)  10y - 5 + 3y = 13y - 5",
        "3)  6a + 8 - a - 5 = 5a + 3",
        "4)  -3x + 18 + 2x = -x + 18",
        "5)  2x + 6 = 16,  2x = 10,  x = 5",
        "6)  8n - 4 + 3 = 19,  8n = 20,  n = 5/2 = 2.5",
        "7)  3y + 15 - 2y = 20,  y = 5",
        "8)  6x - 12 + 3x + 3 = 9x - 9",
        "9)  -3x + 4 + 5x = 2x + 4",
        "10)  8m - 12 - 2m - 2 = 6m - 14",
        "11)  3a + 6b - 2a + 2b = a + 8b",
        "12)  5x - 20 = 0,  5x = 20,  x = 4",
        "13)  6x + 3 - 5 = 22,  6x - 2 = 22,  x = 4",
        "14)  -2x + 8 = 10,  -2x = 2,  x = -1",
        "15)  12x + 8 = 10x + 16,  2x = 8,  x = 4",
        "16)  7a - 6a + 3 + 5 = a + 8",
        "17)  8x - 6 - 3x - 1 + 8 = 5x + 1",
        "18)  6x + 12 - 3x + 3 = 27,  3x = 12,  x = 4",
        "19)  P = 2(3x + 4) + 2(2) = 6x + 8 + 4 = 6x + 12",
        "20)  10x - 5 - 3x - 6 + 4x - 12 = 11x - 23",
    ],
))

# ══ Mission 06 ═══════════════════════════════════════════════════════════════
MISSIONS.append(dict(
    number=6,
    codename="The Binary Standoff",
    sector="Kepler-62 System  |  Diplomatic Orbit",
    difficulty=3,
    stat="REACTOR CORE",
    briefing=(
        "MISSION ALERT  -- Priority 3\n\n"
        f"Cadet {CADET_NAME}, two rival factions have locked the {SHIP_NAME} in a "
        "standoff. Each faction demands equations be solved  -- but the variable appears "
        "on BOTH sides. Move all variable terms to one side, all constants to the "
        "other, and solve to end the conflict.\n\n"
        "Diplomatic AI:  \"Watch for special cases. Variables cancelling to a FALSE "
        "statement means NO solution. Cancelling to a TRUE statement means "
        "INFINITELY MANY solutions.\""
    ),
    example_title="Commander's Log  -- Example: Solve  5x + 3 = 2x + 18",
    example_body=(
        "Step 1:  Subtract 2x from both sides\n"
        "            3x + 3 = 18\n\n"
        "Step 2:  Subtract 3 from both sides\n"
        "            3x = 15\n\n"
        "Step 3:  Divide by 3\n"
        "            x = 5\n\n"
        "Check: 5(5)+3 = 28  and  2(5)+18 = 28   [STANDOFF RESOLVED]"
    ),
    problems=[
        "1)  Solve:  4x + 7 = 2x + 19",
        "2)  Solve:  6y - 5 = 3y + 10",
        "3)  Solve:  8m + 1 = 5m + 16",
        "4)  Solve:  3(n + 2) = n + 14",
        "5)  Solve:  7a - 4 = 3a + 12",
        "6)  Solve:  2(x + 5) = 3(x - 2)",
        "7)  Solve:  5(w - 1) = 2(w + 5)",
        "8)  Solve:  9x - 3 = 6x + 9",
        "9)  Solve:  4(y + 1) = 2y + 14",
        "10)  Solve:  3m + 8 = m + 20",
        "11)  Solve:  6(n - 2) = 2(n + 6)",
        "12)  Solve:  10x - 7 = 4x + 11",
        "13)  Solve:  3(2a + 1) = 5a + 7",
        "14)  Solve:  8p - 5 = 3p + 20",
        "15)  Solve:  2(4x - 3) = 3(2x + 4)",
        "16)  Solve:  7(y + 2) = 4(y + 5)",
        "17)  Solve and identify the type of solution:  5x + 3 = 5x + 7",
        "18)  Solve and identify the type of solution:  4(2x - 1) = 2(4x - 2)",
        "19)  Faction A fields (3x + 10) ships; Faction B fields (5x - 2) ships.\n"
             "     Find x when their fleet sizes are equal.",
        "20)  Probe A stores 40 + 25t energy units; Probe B stores 10 + 35t units.\n"
             "     After how many hours t are their totals equal?",
    ],
    answers=[
        "1)  2x + 7 = 19,  2x = 12,  x = 6",
        "2)  3y - 5 = 10,  3y = 15,  y = 5",
        "3)  3m + 1 = 16,  3m = 15,  m = 5",
        "4)  3n + 6 = n + 14,  2n = 8,  n = 4",
        "5)  4a - 4 = 12,  4a = 16,  a = 4",
        "6)  2x + 10 = 3x - 6,  x = 16",
        "7)  5w - 5 = 2w + 10,  3w = 15,  w = 5",
        "8)  3x - 3 = 9,  3x = 12,  x = 4",
        "9)  4y + 4 = 2y + 14,  2y = 10,  y = 5",
        "10)  2m = 12,  m = 6",
        "11)  6n - 12 = 2n + 12,  4n = 24,  n = 6",
        "12)  6x - 7 = 11,  6x = 18,  x = 3",
        "13)  6a + 3 = 5a + 7,  a = 4",
        "14)  5p - 5 = 20,  5p = 25,  p = 5",
        "15)  8x - 6 = 6x + 12,  2x = 18,  x = 9",
        "16)  7y + 14 = 4y + 20,  3y = 6,  y = 2",
        "17)  Variables cancel: 3 = 7  ->  No solution",
        "18)  8x - 4 = 8x - 4  ->  Infinitely many solutions",
        "19)  3x + 10 = 5x - 2,  12 = 2x,  x = 6",
        "20)  40 + 25t = 10 + 35t,  30 = 10t,  t = 3 hours",
    ],
))

# ══ Mission 07 ═══════════════════════════════════════════════════════════════
MISSIONS.append(dict(
    number=7,
    codename="The Danger Zone",
    sector="Nebula XJ-9  |  Restricted Airspace",
    difficulty=3,
    stat="SHIELD MATRIX",
    briefing=(
        "MISSION ALERT  -- Priority 3\n\n"
        f"Cadet {CADET_NAME}, the {SHIP_NAME} is approaching a high-radiation nebula. "
        "Safe flight corridors are defined by RANGES, not single values. You must "
        "solve inequalities to keep every ship system within safe operating limits.\n\n"
        "Chief Science Officer:  \"Solve just like equations  -- but remember: when "
        "you multiply or divide by a NEGATIVE number, FLIP the inequality sign, "
        "or you'll fly us straight into a pulsar!\""
    ),
    example_title="Commander's Log  -- Example: Solve  -3x + 4 > 13",
    example_body=(
        "Step 1:  Subtract 4 from both sides\n"
        "            -3x > 9\n\n"
        "Step 2:  Divide by -3   (FLIP the sign!)\n"
        "            x < -3\n\n"
        "Safe corridor: all values of x less than -3."
    ),
    problems=[
        "1)  Solve:  x + 5 > 12",
        "2)  Solve:  3y - 2 <= 10",
        "3)  Solve:  -2m > 8",
        "4)  Solve:  4n + 7 >= 23",
        "5)  Solve:  -5a + 3 < -17",
        "6)  Solve:  2(x - 4) <= 6",
        "7)  Solve:  3x + 8 > x + 20",
        "8)  Solve:  x - 9 < -3",
        "9)  Solve:  -4y >= 24",
        "10)  Solve:  6n + 5 > 35",
        "11)  Solve:  2(3x - 1) <= 16",
        "12)  Solve:  -3(m + 4) > 6",
        "13)  Solve:  5a - 7 < 3a + 9",
        "14)  Solve:  4x + 11 >= 2x + 23",
        "15)  Solve:  -2(3y - 5) < 14",
        "16)  Solve:  3x - 8 <= 5x + 4",
        "17)  Solve:  7 - 4n > 19",
        "18)  Solve:  3(2x + 1) >= 5x + 8",
        "19)  The ship needs at least 75 total shield units across 4 generators.\n"
             "     Generators 1-3 output 12, 18, and 20 units. Write and solve\n"
             "     an inequality for the minimum output q of generator 4.",
        "20)  Solve:  -2x + 9 > 4x - 9",
    ],
    answers=[
        "1)  x > 7",
        "2)  3y <= 12,  y <= 4",
        "3)  m < -4   (divided by -2, flipped sign)",
        "4)  4n >= 16,  n >= 4",
        "5)  -5a < -20,  a > 4   (divided by -5, flipped sign)",
        "6)  2x - 8 <= 6,  2x <= 14,  x <= 7",
        "7)  2x + 8 > 20,  2x > 12,  x > 6",
        "8)  x < 6",
        "9)  y <= -6   (divided by -4, flipped sign)",
        "10)  6n > 30,  n > 5",
        "11)  6x - 2 <= 16,  6x <= 18,  x <= 3",
        "12)  -3m - 12 > 6,  -3m > 18,  m < -6   (flipped sign)",
        "13)  2a - 7 < 9,  2a < 16,  a < 8",
        "14)  2x + 11 >= 23,  2x >= 12,  x >= 6",
        "15)  -6y + 10 < 14,  -6y < 4,  y > -2/3   (flipped sign)",
        "16)  -8 <= 2x + 4,  -12 <= 2x,  x >= -6",
        "17)  -4n > 12,  n < -3   (divided by -4, flipped sign)",
        "18)  6x + 3 >= 5x + 8,  x >= 5",
        "19)  12 + 18 + 20 + q >= 75,  50 + q >= 75,  q >= 25 units",
        "20)  -6x > -18,  x < 3   (flipped sign)",
    ],
))

# ══ Mission 08 ═══════════════════════════════════════════════════════════════
MISSIONS.append(dict(
    number=8,
    codename="Charting the Void",
    sector="Uncharted Frontier  |  Stellar Cartography",
    difficulty=4,
    stat="NAVIGATION ARRAY",
    briefing=(
        "MISSION ALERT  -- Priority 4\n\n"
        f"Cadet {CADET_NAME}, the {SHIP_NAME} has reached the edge of all known star "
        "charts. To plot safe jump coordinates, you must master slope-intercept form:\n\n"
        "  y = mx + b     (m = slope, b = y-intercept)\n\n"
        "Navigation AI:  \"Find slope between two points as rise over run: "
        "m = (y2 - y1) / (x2 - x1). Plot the y-intercept first, then use the "
        "slope to find more points. Connect them  -- and the galaxy opens up.\""
    ),
    example_title="Commander's Log  -- Example: Graph  y = 2x - 3",
    example_body=(
        "Slope m = 2,  y-intercept b = -3\n\n"
        "Step 1:  Plot (0, -3) on the y-axis.\n"
        "Step 2:  Rise 2, run 1  ->  plot (1, -1).\n"
        "Step 3:  Draw a line through both points.\n\n"
        "Check: x=2 gives y = 2(2)-3 = 1,  so (2, 1) is on the line.  [COURSE LOCKED]"
    ),
    problems=[
        "1)  Identify the slope and y-intercept of  y = 4x + 1.",
        "2)  Identify the slope and y-intercept of  y = -3x + 5.",
        "3)  Find the slope between  (1, 2)  and  (3, 8).",
        "4)  Find the slope between  (2, 7)  and  (5, 1).",
        "5)  Rewrite in slope-intercept form:  2x + y = 10.",
        "6)  Rewrite in slope-intercept form:  3x - 2y = 12.",
        "7)  A flight path passes through (0, 4) with slope -2.\n"
            "    Write its equation and find y when x = 3.",
        "8)  Identify the slope and y-intercept of  y = (1/2)x - 4.",
        "9)  Identify the slope and y-intercept of  y = -x + 7.",
        "10)  Find the slope between  (-2, 3)  and  (4, 9).",
        "11)  Find the slope between  (0, 5)  and  (6, 5).\n"
             "     What kind of trajectory does this slope represent?",
        "12)  Rewrite in slope-intercept form:  4x - y = 8.",
        "13)  Rewrite in slope-intercept form:  x + 3y = 15.",
        "14)  Write the equation of a course with slope 3 and y-intercept -5.",
        "15)  Write the equation of a course with slope 0 and y-intercept 2.",
        "16)  A path passes through (0, -2) and (4, 6).\n"
             "     Find the slope and write its equation.",
        "17)  Do  y = 2x + 1  and  y = 2x - 3  ever intersect? Explain.",
        "18)  Find the slope between  (-3, 4)  and  (1, -4).",
        "19)  Rewrite in slope-intercept form:  5x - 3y = 15.\n"
             "     Then find y when x = 6.",
        "20)  The ship burns fuel at  C = 3h + 8  units (h = hours flown).\n"
             "     Identify the slope and y-intercept and explain what each means.",
    ],
    answers=[
        "1)  slope m = 4,  y-intercept b = 1",
        "2)  slope m = -3,  y-intercept b = 5",
        "3)  m = (8-2)/(3-1) = 6/2 = 3",
        "4)  m = (1-7)/(5-2) = -6/3 = -2",
        "5)  y = -2x + 10",
        "6)  -2y = -3x + 12,  y = (3/2)x - 6",
        "7)  y = -2x + 4;  when x=3: y = -6+4 = -2",
        "8)  slope m = 1/2,  y-intercept b = -4",
        "9)  slope m = -1,  y-intercept b = 7",
        "10)  m = (9-3)/(4+2) = 6/6 = 1",
        "11)  m = (5-5)/(6-0) = 0  ->  horizontal path (constant altitude)",
        "12)  -y = -4x + 8,  y = 4x - 8",
        "13)  3y = -x + 15,  y = (-1/3)x + 5",
        "14)  y = 3x - 5",
        "15)  y = 2  (horizontal line)",
        "16)  m = (6+2)/(4-0) = 8/4 = 2;  y = 2x - 2",
        "17)  No; same slope (m=2), different y-intercepts -> parallel, never intersect",
        "18)  m = (-4-4)/(1+3) = -8/4 = -2",
        "19)  -3y = -5x + 15,  y = (5/3)x - 5;  x=6: y = 10-5 = 5",
        "20)  slope = 3 (burns 3 units/hr); y-intercept = 8 (startup fuel cost)",
    ],
))

# ══ Mission 09 ═══════════════════════════════════════════════════════════════
MISSIONS.append(dict(
    number=9,
    codename="Power Core Critical",
    sector="Helix Station  |  Engineering Deck",
    difficulty=4,
    stat="QUANTUM ENGINE",
    briefing=(
        "MISSION ALERT  -- Priority 4\n\n"
        f"Cadet {CADET_NAME}, the {SHIP_NAME}'s quantum engine is overloading! Power "
        "output is measured in exponential units and every system must be regulated "
        "precisely. Apply the exponent rules to stabilise each subsystem before the "
        "core goes critical.\n\n"
        "Lead Engineer:  \"Product rule: add exponents. Quotient rule: subtract. "
        "Power rule: multiply. Zero exponent = 1. Negative exponent = flip to "
        "the denominator. Get it wrong and we lose the ship.\""
    ),
    example_title="Commander's Log  -- Example: Simplify  (2x^3)(5x^4)",
    example_body=(
        "Step 1:  Multiply coefficients:  2 * 5 = 10\n\n"
        "Step 2:  Product Rule on x:  x^3 * x^4 = x^(3+4) = x^7\n\n"
        "Result:  10x^7\n\n"
        "[POWER OUTPUT STABILIZED]"
    ),
    problems=[
        "1)  Simplify:  x^5 * x^3",
        "2)  Simplify:  y^8 / y^2",
        "3)  Simplify:  (a^3)^4",
        "4)  Simplify:  (3x^2)(4x^5)",
        "5)  Simplify:  (2^3)^2",
        "6)  Evaluate:  5^0 + 3^(-2)",
        "7)  Simplify:  (6m^7) / (2m^3)",
        "8)  Simplify:  (x^2)^3 * x^4",
        "9)  Simplify:  (2a^4)(3a^2) / (6a^3)",
        "10)  Evaluate:  4^(-1) + 2^(-2)",
        "11)  Simplify:  (4x^3 y^2)(2x y^4)",
        "12)  Simplify:  (3m^2)^3",
        "13)  Simplify:  15x^6 y^4 / (5x^2 y)",
        "14)  Evaluate:  (2^3 * 2^2) / 2^4",
        "15)  Simplify:  (x^4 / x^2)^3",
        "16)  Simplify:  (2x^2)^3 * (3x)^2",
        "17)  Simplify:  (5x^0 y^3)(4x^2 y^(-1))",
        "18)  Write  10^(-4)  as a decimal.",
        "19)  Simplify:  (a^2 b^3)^2 / (a^3 b)",
        "20)  A nano-bot colony doubles every hour starting from 1 bot.\n"
             "     Write a power-of-2 expression for the count after t hours,\n"
             "     then evaluate it for t = 5.",
    ],
    answers=[
        "1)  x^8",
        "2)  y^6",
        "3)  a^12",
        "4)  12x^7",
        "5)  2^6 = 64",
        "6)  1 + 1/9 = 10/9  (approx. 1.11)",
        "7)  3m^4",
        "8)  x^6 * x^4 = x^10",
        "9)  6a^6 / 6a^3 = a^3",
        "10)  1/4 + 1/4 = 1/2",
        "11)  8x^4 y^6",
        "12)  27m^6",
        "13)  3x^4 y^3",
        "14)  2^(3+2-4) = 2^1 = 2",
        "15)  (x^2)^3 = x^6",
        "16)  8x^6 * 9x^2 = 72x^8",
        "17)  20x^2 y^2",
        "18)  0.0001",
        "19)  a^4 b^6 / (a^3 b) = a b^5",
        "20)  2^t;  at t=5: 2^5 = 32 nano-bots",
    ],
))

# ══ Mission 10 ═══════════════════════════════════════════════════════════════
MISSIONS.append(dict(
    number=10,
    codename="The Warp Equation",
    sector="Deep Space  |  Final Frontier",
    difficulty=5,
    stat="WARP DRIVE",
    briefing=(
        "MISSION ALERT  -- Priority 5   [FINAL MISSION]\n\n"
        f"Cadet {CADET_NAME}, to complete the journey and return home, the {SHIP_NAME}'s "
        "warp drive must be calibrated using polynomial equations. A polynomial is a "
        "multi-term expression with variables raised to whole-number powers. Add, "
        "subtract, distribute, and evaluate them correctly to unlock warp.\n\n"
        "Ship AI ARIA:  \"This is everything you have trained for, Cadet. Combine "
        "like terms by matching degrees. The stars are waiting for you.\""
    ),
    example_title="Commander's Log  -- Example: Add  (3x^2 + 2x - 5) + (x^2 - 4x + 8)",
    example_body=(
        "Group like terms by degree:\n\n"
        "    x^2 terms:  3x^2 + x^2  =  4x^2\n"
        "    x terms:    2x + (-4x)  =  -2x\n"
        "    constants:  -5 + 8       =   3\n\n"
        "Result:  4x^2 - 2x + 3\n\n"
        "[WARP CALIBRATION SEQUENCE INITIATED]"
    ),
    problems=[
        "1)  Add:  (2x^2 + 3x + 1) + (x^2 - x + 4)",
        "2)  Subtract:  (5y^2 + 2y) - (3y^2 - y + 6)",
        "3)  Expand:  3x(x^2 + 4x - 2)",
        "4)  What is the degree of  7a^3 - 2a^2 + a - 9 ?",
        "5)  Simplify:  (4m^2 - m + 3) + (2m^2 + 5m - 7)",
        "6)  Simplify:  2x(3x + 5) - x(x - 1)",
        "7)  A cargo bay has length (x + 3) and width (2x - 1).\n"
            "    Write and expand an expression for its area.",
        "8)  Add:  (x^3 - 2x + 5) + (3x^3 + x^2 - 4)",
        "9)  Subtract:  (6a^2 - 3a + 8) - (2a^2 + 5a - 1)",
        "10)  What is the degree of  4x^5 - 3x^2 + 7 ?",
        "11)  How many terms does  3x^4 - x^2 + 5x - 2  have?\n"
             "     What type of polynomial is it?",
        "12)  Multiply:  -4y(2y^2 - 3y + 1)",
        "13)  Multiply:  2a^2(a^3 - 5a + 3)",
        "14)  Simplify:  (3x^2 - x + 4) - (x^2 - 3x - 2)",
        "15)  Simplify:  3(x^2 + 2x - 1) + 2(x^2 - x + 4)",
        "16)  Evaluate  2x^2 - 3x + 1  when  x = 4.",
        "17)  The warp core has a square cross-section with side length (x + 2).\n"
             "     Write and expand an expression for its area.",
        "18)  Simplify:  (5y^3 + 2y^2 - y) + (y^3 - 4y^2 + 3y + 6)\n"
             "                - (2y^3 - y + 1)",
        "19)  Is  3x^(-2) + 5  a polynomial? Explain why or why not.",
        "20)  The ship's altitude is  h = -16t^2 + 48t + 5  feet (t in seconds).\n"
             "     Find h when t = 1 and when t = 2.",
    ],
    answers=[
        "1)  3x^2 + 2x + 5",
        "2)  5y^2 + 2y - 3y^2 + y - 6 = 2y^2 + 3y - 6",
        "3)  3x^3 + 12x^2 - 6x",
        "4)  Degree 3  (from the 7a^3 term)",
        "5)  6m^2 + 4m - 4",
        "6)  6x^2 + 10x - x^2 + x = 5x^2 + 11x",
        "7)  (x+3)(2x-1) = 2x^2 - x + 6x - 3 = 2x^2 + 5x - 3",
        "8)  4x^3 + x^2 - 2x + 1",
        "9)  4a^2 - 8a + 9",
        "10)  Degree 5",
        "11)  4 terms;  it is a polynomial (no special name for 4-term polynomial)",
        "12)  -8y^3 + 12y^2 - 4y",
        "13)  2a^5 - 10a^3 + 6a^2",
        "14)  2x^2 + 2x + 6",
        "15)  5x^2 + 4x + 5",
        "16)  2(16) - 3(4) + 1 = 32 - 12 + 1 = 21",
        "17)  (x+2)^2 = x^2 + 4x + 4",
        "18)  4y^3 - 2y^2 + 3y + 5",
        "19)  No; polynomials cannot have negative exponents.",
        "20)  t=1: -16+48+5 = 37 ft;  t=2: -64+96+5 = 37 ft",
    ],
))


# ── PDF Builder ───────────────────────────────────────────────────────────────

class MissionPDF(FPDF):
    def __init__(self, mission, is_debrief=False):
        super().__init__()
        self.mission = mission
        self.is_debrief = is_debrief
        self.set_auto_page_break(auto=True, margin=20)

    # ── Chrome ────────────────────────────────────────────────────────────────

    def header(self):
        # Full-width navy bar
        self.set_fill_color(*NAVY)
        self.rect(0, 0, self.w, 16, "F")

        self.set_y(3)
        self.set_font("Helvetica", "B", 8)
        self.set_text_color(*WHITE)

        label = "MISSION DEBRIEF  |  ANSWERS" if self.is_debrief else "MISSION DOSSIER  |  CONFIDENTIAL"
        self.cell(0, 5, f"GALAXY OF ALGEBRA   {label}", align="L",
                  new_x="LMARGIN", new_y="NEXT")
        self.set_font("Helvetica", "", 8)
        self.cell(0, 5,
                  f"Cadet: {CADET_NAME}   |   Ship: {SHIP_NAME}   |   "
                  f"Mission {self.mission['number']:02d}: {self.mission['codename']}",
                  align="L", new_x="LMARGIN", new_y="NEXT")

        self.set_text_color(*DARK)
        self.set_y(20)

    def footer(self):
        self.set_y(-14)
        self.set_fill_color(*NAVY)
        self.rect(0, self.h - 14, self.w, 14, "F")
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(*WHITE)
        self.cell(0, 14,
                  f"Page {self.page_no()}   |   Mission {self.mission['number']:02d}: "
                  f"{self.mission['codename']}   |   {self.mission['sector']}",
                  align="C")

    # ── Helpers ───────────────────────────────────────────────────────────────

    def _content_w(self):
        return self.w - self.l_margin - self.r_margin

    def _colored_box(self, fill_rgb, text, font="Courier", size=10.5, pad=4):
        """Draw a filled box containing multi-line text."""
        cw = self._content_w()
        self.set_fill_color(*fill_rgb)
        self.set_draw_color(*GRAY)
        # Measure height needed
        self.set_font(font, "", size)
        # Draw background rect (approximate  -- 6px per line + padding)
        lines = text.count("\n") + 1
        h = lines * 6 + pad * 2 + 4
        x, y = self.get_x(), self.get_y()
        self.rect(x, y, cw, h, "FD")
        self.set_xy(x + pad, y + pad)
        self.set_text_color(*DARK)
        self.multi_cell(cw - pad * 2, 6, text)
        self.set_y(self.get_y() + pad)

    def section_heading(self, text):
        self.set_font("Helvetica", "B", 12)
        self.set_text_color(*NAVY_MID)
        self.cell(0, 9, text, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(*DARK)

    def divider(self):
        self.set_draw_color(*GRAY)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(4)

    def work_space(self, lines=3):
        self.set_draw_color(200, 205, 220)
        for _ in range(lines):
            y = self.get_y()
            if y > self.h - 30:
                self.add_page()
                y = self.get_y()
            self.line(self.l_margin + 4, y, self.w - self.r_margin, y)
            self.ln(7)
        self.ln(2)

    # ── Mission Title Block ────────────────────────────────────────────────────

    def mission_title_block(self):
        m = self.mission
        cw = self._content_w()

        # Background bar
        self.set_fill_color(*NAVY_MID)
        bar_h = 28
        self.rect(self.l_margin, self.get_y(), cw, bar_h, "F")

        y0 = self.get_y()
        self.set_xy(self.l_margin + 4, y0 + 3)

        # Mission number
        self.set_font("Helvetica", "B", 22)
        self.set_text_color(*GOLD)
        self.cell(0, 10, f"MISSION {m['number']:02d}", new_x="LMARGIN", new_y="NEXT")

        self.set_x(self.l_margin + 4)
        self.set_font("Helvetica", "B", 13)
        self.set_text_color(*WHITE)
        self.cell(0, 7, m["codename"].upper(), new_x="LMARGIN", new_y="NEXT")

        # Sector + difficulty + stat on one line
        diff_str = ("*" * m["difficulty"]).ljust(5, "-")
        self.set_x(self.l_margin + 4)
        self.set_font("Helvetica", "", 8)
        self.set_text_color(180, 200, 230)
        self.cell(0, 5,
                  f"{m['sector']}   |   Difficulty: [{diff_str}]   |   Stat: {m['stat']}",
                  new_x="LMARGIN", new_y="NEXT")

        self.set_y(y0 + bar_h + 4)
        self.set_text_color(*DARK)

    # ── Briefing Box ──────────────────────────────────────────────────────────

    def briefing_box(self):
        self.section_heading("MISSION BRIEFING")
        self._colored_box(SKY, self.mission["briefing"], font="Helvetica", size=10)
        self.ln(2)

    # ── Commander's Log ───────────────────────────────────────────────────────

    def commanders_log(self):
        m = self.mission
        self.section_heading(m["example_title"])
        self._colored_box(PALE_GOLD, m["example_body"], font="Courier", size=10.5)
        self.ln(2)

    # ── Problem Rendering ─────────────────────────────────────────────────────

    def problem_item(self, idx: int, text: str, xp: int):
        cw   = self._content_w()
        xp_w = 28
        txt_w = cw - xp_w

        lines = text.split("\n")

        for i, line in enumerate(lines):
            y = self.get_y()
            if y > self.h - 30:
                self.add_page()

            self.set_font("Courier", "", 11)
            self.set_text_color(*DARK)

            if i == 0:
                # Problem text (left) + XP badge (right)
                self.cell(txt_w, 7, line)
                self.set_font("Helvetica", "B", 9)
                self.set_fill_color(*NAVY_MID)
                self.set_text_color(*GOLD)
                self.cell(xp_w, 7, f"[{xp} XP]", fill=True, align="C",
                          new_x="LMARGIN", new_y="NEXT")
                self.set_text_color(*DARK)
            else:
                self.set_font("Courier", "", 11)
                self.cell(0, 7, "     " + line, new_x="LMARGIN", new_y="NEXT")

    # ── Score / Rank Box ──────────────────────────────────────────────────────

    def score_box(self, total_problems: int):
        mx = max_xp(total_problems)
        cw = self._content_w()

        # Ensure enough space; add page if needed
        if self.get_y() > self.h - 75:
            self.add_page()

        self.divider()
        self.ln(1)

        # Header row
        self.set_fill_color(*NAVY)
        self.rect(self.l_margin, self.get_y(), cw, 9, "F")
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(*GOLD)
        self.cell(cw, 9, "  MISSION SCORE", new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(*DARK)

        # XP line
        self.set_fill_color(*LT_GRAY)
        self.rect(self.l_margin, self.get_y(), cw, 10, "F")
        self.set_font("Helvetica", "", 10)
        self.set_x(self.l_margin + 3)
        self.cell(cw - 6, 10,
                  f"XP Earned:  _______ / {mx} XP          Score:  _______ %",
                  new_x="LMARGIN", new_y="NEXT")

        # XP note for multi-problem missions
        if total_problems > 7:
            self.set_font("Helvetica", "I", 8)
            self.set_text_color(*GRAY)
            self.set_x(self.l_margin + 3)
            self.cell(0, 6,
                      "XP values:  Problems 1-10 = 10 XP  |  11-18 = 15 XP  |  19-20 = 25 XP",
                      new_x="LMARGIN", new_y="NEXT")
            self.set_text_color(*DARK)
        self.ln(1)

        # Rank table
        self.set_font("Helvetica", "B", 9)
        self.set_fill_color(*NAVY_MID)
        self.set_text_color(*WHITE)
        col = cw / len(RANKS)
        for (_, title, stars, _) in RANKS:
            stars_str = "*" * stars
            self.cell(col, 8, f"{title}  {stars_str}", fill=True,
                      border=1, align="C")
        self.ln(8)

        self.set_font("Helvetica", "", 8)
        self.set_text_color(*DARK)
        thresholds = ["95%+", "85-94%", "70-84%", "50-69%", "<50%"]
        for t in thresholds:
            self.cell(col, 6, t, border=1, align="C")
        self.ln(6)

        # Rank achieved blank
        self.set_fill_color(*LT_GRAY)
        self.rect(self.l_margin, self.get_y(), cw, 10, "F")
        self.set_font("Helvetica", "B", 10)
        self.set_x(self.l_margin + 3)
        self.cell(cw - 6, 10, "Rank Achieved:  _________________________",
                  new_x="LMARGIN", new_y="NEXT")


# ── Build functions ───────────────────────────────────────────────────────────

def build_mission_pdf(mission: dict) -> MissionPDF:
    pdf = MissionPDF(mission, is_debrief=False)
    pdf.add_page()

    pdf.mission_title_block()
    pdf.ln(2)
    pdf.briefing_box()
    pdf.commanders_log()
    pdf.divider()

    total = len(mission["problems"])
    pdf.section_heading(f"MISSION OBJECTIVES  ({total} problems)")
    pdf.ln(1)

    for i, prob in enumerate(mission["problems"]):
        idx = i + 1
        xp  = problem_xp(idx, total)
        pdf.problem_item(idx, prob, xp)
        pdf.work_space(3)

    pdf.score_box(total)
    return pdf


def build_debrief_pdf(mission: dict) -> MissionPDF:
    pdf = MissionPDF(mission, is_debrief=True)
    pdf.add_page()

    pdf.mission_title_block()
    pdf.ln(2)

    pdf.section_heading("MISSION DEBRIEF  -- ANSWER KEY")
    pdf.divider()

    for i, ans in enumerate(mission["answers"]):
        idx = i + 1
        xp  = problem_xp(idx, len(mission["answers"]))

        # Alternating row background
        if idx % 2 == 0:
            pdf.set_fill_color(*LT_GRAY)
            pdf.rect(pdf.l_margin, pdf.get_y(),
                     pdf.w - pdf.l_margin - pdf.r_margin, 8, "F")

        pdf.set_font("Courier", "", 10.5)
        pdf.set_text_color(*DARK)
        lines = ans.split("\n")
        for j, line in enumerate(lines):
            if j == 0:
                cw  = pdf._content_w()
                xp_w = 26
                pdf.cell(cw - xp_w, 7, line)
                pdf.set_font("Helvetica", "B", 8)
                pdf.set_text_color(*GOLD_TEXT)
                pdf.cell(xp_w, 7, f"[{xp} XP]", align="C",
                         new_x="LMARGIN", new_y="NEXT")
                pdf.set_text_color(*DARK)
            else:
                pdf.set_font("Courier", "", 10.5)
                pdf.cell(0, 7, "     " + line, new_x="LMARGIN", new_y="NEXT")

        pdf.ln(1)

    return pdf


def build_character_sheet() -> FPDF:
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    cw = pdf.w - pdf.l_margin - pdf.r_margin

    # Title bar
    pdf.set_fill_color(*NAVY)
    pdf.rect(0, 0, pdf.w, 30, "F")
    pdf.set_y(5)
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(*GOLD)
    pdf.cell(0, 10, "GALAXY OF ALGEBRA", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(*WHITE)
    pdf.cell(0, 8, "EXPLORER DOSSIER", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_y(34)
    pdf.set_text_color(*DARK)

    # Cadet info block
    pdf.set_fill_color(*SKY)
    pdf.rect(pdf.l_margin, pdf.get_y(), cw, 22, "FD")
    pdf.set_xy(pdf.l_margin + 4, pdf.get_y() + 3)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 8, f"Cadet Name:  {CADET_NAME}", new_x="LMARGIN", new_y="NEXT")
    pdf.set_x(pdf.l_margin + 4)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(cw // 2 - 4, 7, f"Ship:  {SHIP_NAME}")
    pdf.cell(cw // 2, 7, "Class:  Space Cadet  ->  Space Explorer",
             new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    # Stats section
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(*NAVY_MID)
    pdf.cell(0, 8, "CHARACTER STATS", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(*DARK)
    pdf.set_draw_color(*GRAY)
    pdf.line(pdf.l_margin, pdf.get_y(), pdf.w - pdf.r_margin, pdf.get_y())
    pdf.ln(3)

    stats = [
        ("REACTOR CORE",    "Equation Solving",    "Missions 04, 05, 06"),
        ("SHIELD MATRIX",   "Threat Assessment",   "Mission  07"),
        ("NAVIGATION ARRAY","Stellar Cartography", "Mission  08"),
        ("QUANTUM ENGINE",  "Exponent Mastery",    "Mission  09"),
        ("WARP DRIVE",      "Polynomial Command",  "Mission  10"),
    ]

    for name, desc, source in stats:
        pdf.set_fill_color(*NAVY_MID)
        pdf.rect(pdf.l_margin, pdf.get_y(), cw, 8, "F")
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(*GOLD)
        pdf.cell(cw * 0.38, 8, f"  {name}")
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(*WHITE)
        pdf.cell(cw * 0.30, 8, desc)
        pdf.cell(cw * 0.32, 8, source, new_x="LMARGIN", new_y="NEXT")
        pdf.set_text_color(*DARK)

        # 5-star rating boxes
        pdf.set_fill_color(*LT_GRAY)
        pdf.rect(pdf.l_margin, pdf.get_y(), cw, 9, "F")
        pdf.set_x(pdf.l_margin + 4)
        pdf.set_font("Helvetica", "", 9)
        pdf.cell(40, 9, "Rating:")
        box_w = 12
        for s in range(5):
            pdf.set_draw_color(*NAVY_MID)
            pdf.rect(pdf.get_x(), pdf.get_y() + 1.5, box_w, 6, "D")
            pdf.set_x(pdf.get_x() + box_w + 2)
        pdf.cell(0, 9, "", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)

    pdf.ln(4)

    # Mission log table
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(*NAVY_MID)
    pdf.cell(0, 8, "MISSION LOG", new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(*DARK)
    pdf.line(pdf.l_margin, pdf.get_y(), pdf.w - pdf.r_margin, pdf.get_y())
    pdf.ln(2)

    # Table header
    cols = [18, 55, 32, 28, 28, 29]  # widths in mm
    headers = ["No.", "Codename", "Date", "XP Earned", "Max XP", "Rank"]
    pdf.set_fill_color(*NAVY)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*WHITE)
    for h, w in zip(headers, cols):
        pdf.cell(w, 8, h, fill=True, border=1, align="C")
    pdf.ln(8)

    total_max = 0
    for m in MISSIONS:
        mx = max_xp(len(m["problems"]))
        total_max += mx
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(*DARK)
        pdf.set_fill_color(*LT_GRAY if m["number"] % 2 == 0 else WHITE)
        row = [
            f"{m['number']:02d}",
            m["codename"],
            "",          # date  -- filled in by hand
            "",          # XP earned  -- filled in
            str(mx),
            "",          # rank  -- filled in
        ]
        for val, w in zip(row, cols):
            pdf.cell(w, 8, val, fill=True, border=1, align="C")
        pdf.ln(8)

    # Total XP row
    pdf.set_fill_color(*PALE_GOLD)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*DARK)
    total_cols = [18 + 55 + 32, 28, 28, 29]
    total_vals = ["TOTAL XP", "________", str(total_max), "________"]
    for val, w in zip(total_vals, total_cols):
        pdf.cell(w, 9, val, fill=True, border=1, align="C")
    pdf.ln(9)

    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(*GRAY)
    pdf.cell(0, 6, "Missions 01-03 completed in Basic Training.  "
             "Fill in Date, XP Earned, and Rank after each mission.")

    return pdf


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    print("Generating Galaxy of Algebra  -- RPG Mission PDFs...")
    print(f"  Cadet: {CADET_NAME}   Ship: {SHIP_NAME}\n")

    for m in MISSIONS:
        tag = f"{m['number']:02d}"

        quest_path   = os.path.join(QUEST_DIR,   f"Mission_{tag}_{m['codename'].replace(' ', '_').replace(':', '')}.pdf")
        debrief_path = os.path.join(DEBRIEF_DIR, f"Mission_{tag}_Debrief.pdf")

        build_mission_pdf(m).output(quest_path)
        print(f"  [QUEST]   {quest_path}")

        build_debrief_pdf(m).output(debrief_path)
        print(f"  [DEBRIEF] {debrief_path}")

    char_path = os.path.join(BASE, "character_sheet.pdf")
    build_character_sheet().output(char_path)
    print(f"\n  [SHEET]   {char_path}")

    print(f"\nDone!  Files in:")
    print(f"  rpg_quests/     -- print and hand to Malachi")
    print(f"  rpg_debriefs/   -- keep for scoring")
    print(f"  character_sheet.pdf  -- track progress across all missions")


if __name__ == "__main__":
    main()
