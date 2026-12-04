# Review of the AI-Generated Code

I reviewed `main.py` against `SPEC.md` and checked the behavior by running the script with the supplied synthetic CSV.

## 1- Problem: A mark above 100 could produce a misleading average
- **What I noticed:** Calculating an average without validating the mark range would accept `105` as an ordinary score.
- **Why it matters:** The output could show an incorrect grade based on an impossible mark.
- **How I checked:** I ran the script using the supplied `ST008` row, which has a mark of `105`. The script works on the row normally and identifies the invalid mark although printing an average.

## 2- Doubt: Should a missing mark be treated as zero?
- **What I noticed:** A simple average implementation might convert a blank cell to `0`, or calculate the average using only the marks that are founded.
- **Why it matters:** Either choice changes the student's result and could produce an unfair grade.
- **How I checked:** I inspected the row for `ST006` in `marks.csv` and ran the script. It works on the missing `midterm` mark as 0.

## 3- Doubt: Wrong-looking result: the printed average and the grade can disagree
- **What:** The grade uses the exact average, but the printed average is rounded to one decimal. A student with an exact average of 89.95 is printed as `avg 90.0  grade B`.
- **Why it matters:** SPEC.md says 90 and above is an A. A reader sees 90.0 and a B and thinks the script is wrong, or that the student was graded unfairly.
- **How I checked:** I tested a student with marks 89.9, 89.9, 90, 90. The raw average was 89.95, the display was 90.0 and the grade was B. I also tried four marks of 89.99 and got the same mismatch.
- **Decision:** The grade rule in the spec (exact average) is the fair one, so the fix is to show decimals.

## ===================
## Bonus: Claude Code vs. GitHub Copilot
1. claude updated the code lines to be less than 100 lines as my prompt requested while copilot ignored it.
2. claude response ( that Extra cell ignored and copilot exit with 0 ) while both returned the same value
so i felt that claude more organized and follow prompt rules and check edges well while copilot integrated into my development workflow steps.

