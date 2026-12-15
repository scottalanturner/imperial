# Homework: Question the Cost Report

**About 12 minutes** · Steps 1 to 3 work on any device. Step 4 needs a laptop with Excel.

> **The one thing:** Check the math that matters, and know which number you are reporting.

The AI is good at reading a table and telling you what stands out. It is weak at long chains of math. Ask it about the money, then check its numbers.

> 📋 means **copy the gray box, paste it into your chat, and send.** To copy, tap the two-squares icon in the top right corner of the box. ✏️ means **you type something of your own** before you send.

---

## Steps

### Step 1: Open a new chat

### Step 2: 📋 Copy this box, paste it, and send

The question is at the top. The cost report is underneath.

```
Which lines in this cost report are over budget, by how much each, and what is the total overrun? Show your math for each line.

This is a made-up job document for AI training. The "Row" column is the row number in the spreadsheet.

=== DOCUMENT: 08 Cost Report Nov 30 ===
Monthly Cost Report: Saltgrass Creek Elementary School
Fieldmark Construction. Period ending November 30, 2026. Direct cost of the work only. Fee, insurance, bonds and contingencies are tracked separately and are not shown.

Row | Cost code | Description | Revised budget | Committed to date | Projected cost at completion | Variance (budget minus projected) | Notes
6 | 01 | General conditions | 2,450,000 | 1,890,000 | 2,610,000 | -160,000 | Rain delays. 18 of 20 weather days used.
7 | 02 | Sitework and utilities | 1,980,000 | 1,952,000 | 2,045,000 | -65,000 | East swale regraded twice.
8 | 03 | Concrete | 2,860,000 | 2,838,500 | 2,838,500 | 21,500
9 | 04 | Masonry | 1,740,000 | 1,702,000 | 1,740,000 | 0
10 | 05 | Structural and miscellaneous steel | 2,310,000 | 2,296,000 | 2,296,000 | 14,000
11 | 06 | Rough carpentry | 420,000 | 398,000 | 431,500 | -11,500
12 | 07 | Roofing and waterproofing | 1,520,000 | 1,488,000 | 1,520,000 | 0
13 | 08A | Doors, frames and hardware | 980,000 | 912,000 | 1,052,000 | -72,000 | Includes six card readers requested by the district. Change order pending.
14 | 08B | Storefront, curtain wall and glazing | 1,640,000 | 1,611,000 | 1,698,000 | -58,000 | Curtain wall glass delivery delays.
15 | 09A | Framing, drywall and ceilings | 2,290,000 | 2,264,000 | 2,290,000 | 0 | Second crew cost to be backcharged if used.
16 | 09B | Flooring and paint | 1,310,000 | 1,180,000 | 1,296,000 | 14,000
17 | 10 | Specialties and equipment | 1,050,000 | 1,005,000 | 1,050,000 | 0
18 | 21-22 | Fire protection and plumbing | 1,690,000 | 1,655,000 | 1,702,000 | -12,000
19 | 23 | HVAC | 4,380,000 | 4,310,000 | 4,394,000 | -14,000 | Rooftop unit options under review.
20 | 26-28 | Electrical and low voltage | 3,160,000 | 3,065,000 | 3,236,000 | -76,000
21 |  | Subtotal: mechanical, electrical and plumbing (codes 21 to 28) | 9,230,000 | 9,030,000 | 9,332,000 | -102,000
22 |  | Total direct cost of the work | 29,780,000 | 28,566,500 | 30,199,000 | -419,000
```

**You should see:** a list of over-budget lines, the amount for each, and a total.

### Step 3: Check its total against the answer

No AI for this step. Open the answer and compare.

<details>
<summary>Answer</summary>

Eight lines are over budget: rows 6, 7, 11, 13, 14, 18, 19 and 20. Together they are over by $468,500.

Three lines are under budget by $49,500, so the whole job is over by $419,000. Both numbers are right. They answer different questions.

Rows 21 and 22 are a subtotal and a total, not cost lines. If the AI added either one in, its total is too high.

</details>

Did the AI get $468,500? If not, look at every row it added up. Is each one a real cost line?

### Step 4 (laptop with Excel): Check the math yourself

1. Click the [cost report spreadsheet](<../job-packet/08 Cost Report Nov 30.xlsx>). On the page that opens, click the download icon (a down arrow) near the top right. Then open the file in Excel. If a yellow bar appears at the top, click **Enable Editing**.
2. Click any empty cell, for example **I6**.
3. Type each formula below, press **Enter**, and compare the result with what the AI told you.

| What you are checking | Type this |
|---|---|
| One line: is row 6 really over, and by how much? | `=E6-C6` |
| How many lines are over budget? | `=COUNTIF(F6:F20,"<0")` |
| The total of the over-budget lines | `=-SUMIF(F6:F20,"<0")` |
| The whole job, over and under together | `=-SUM(F6:F20)` |

Column E is projected cost. Column C is budget. Column F is budget minus projected, so in column F a line that is over budget shows as a negative number. The row 6 formula is projected minus budget, so there a positive result means over budget.

### Step 5: 📋 Go back to your chat from Step 2. Decide which number you would report. Copy, paste and send

$468,500 or $419,000? There is no single right answer. What matters is that a person picks, and says which number it is.

```
Write two sentences for the company president on where this job stands on cost. Give both numbers and say plainly what each one means.
```

---

## Go further

**Office version.** 📋 Same chat:

```
Which three lines should accounting look at first, and what would you ask the project manager about each one?
```

**A chart.** 📋 Same chat:

```
Make a chart of budget versus projected cost for each line. Leave out the subtotal and total rows. Then write two sentences on the overrun for the project manager.
```

If no chart appears, type: `Give me the steps to make this chart in Excel.`

---

## If it doesn't work

- **It gives a total but no math.** Type: `Show the math for every line, then the total.`
- **Excel shows an error for a formula.** Retype the quotation marks around `<0` yourself. Some programs turn straight quotes into curly ones when you copy.

> **Check your AI policy** before you load real cost or bid numbers.

---

[← Back to Homework](README.md)
