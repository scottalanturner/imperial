# Activity 2: Question the Cost Report

**Module 3: Make It, Check It, Share It**

The AI is good at reading a table and telling you what stands out. It is weak at long chains of math. Ask it about the money, then check its numbers yourself in Excel.

> **Starting fresh?**
>
> Everything you need is on this page. Open a new chat and copy the box in Step 1. You can do this activity without finishing any earlier one.

---

## What you need

- A new chat in your company AI account
- This page. The cost report is in the Step 1 box.
- For the Excel check in Step 2: a laptop with Excel, and the [cost report spreadsheet](<../job-packet/08 Cost Report Nov 30.xlsx>). On an iPad, skip to the answer under Step 2.

---

## Step 1: Ask about the money

Start a new chat. Copy this box, paste it, and send.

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

**You should now see:** a list of over-budget lines, the amount for each, and a total.

---

## Step 2: Check its math in Excel

On a laptop, click the [cost report spreadsheet](<../job-packet/08 Cost Report Nov 30.xlsx>) and open it in Excel. If a yellow bar appears at the top, click **Enable Editing**.

**On an iPad, or no Excel?** Skip the formulas. Use the row numbers in the Step 1 box and the answer below to check what the AI told you.

Click any empty cell, for example **I6**. Type each formula below, press **Enter**, and compare the result with what the AI told you. You can copy the formulas from this page.

| What you are checking | Type this |
|---|---|
| One line: is row 6 really over, and by how much? | `=E6-C6` |
| How many lines are over budget? | `=COUNTIF(F6:F20,"<0")` |
| The total of the over-budget lines | `=-SUMIF(F6:F20,"<0")` |
| The whole job, over and under together | `=-SUM(F6:F20)` |

Column E is projected cost. Column C is budget. Column F is budget minus projected, so a line that is over budget shows as a negative number.

> **Tip:** look at every row the AI added up. Is each one a real cost line?

<details>
<summary>Answer</summary>

Eight lines are over budget. Together they are over by $468,500.

Three lines are under budget by $49,500, so the whole job is over by $419,000. Both numbers are right. They answer different questions.

Rows 21 and 22 are a subtotal and a total, not cost lines. That is why the formulas stop at row 20. If the AI added either one in, its total is too high.

</details>

---

## Step 3: Decide

**Which number would you report to the president of the company, and why?** $468,500 or $419,000?

There is no single right answer. What matters is that a person picks, and says which number it is. Ask the AI to help you say it clearly:

```
Write two sentences for the company president on where this job stands on cost. Give both numbers and say plainly what each one means.
```

**Office version.** Work in accounting or administration? Ask this too:

```
Which three lines should accounting look at first, and what would you ask the project manager about each one?
```

---

## Go further

```
Make a chart of budget versus projected cost for each line. Leave out the subtotal and total rows. Then write two sentences on the overrun for the project manager.
```

If no chart appears, ask: "Give me the steps to make this chart in Excel."

---

## The point

Long chains of math are a weak spot. Check the numbers that matter, and know which number you are reporting.

---

## If it doesn't work

- **It gives a total but no math.** Ask: "Show the math for every line, then the total."
- **Excel shows an error for a formula.** Retype the quotation marks around `<0` yourself. Some programs turn straight quotes into curly ones when you copy.

> **Check your AI policy** before you load real cost or bid numbers.

---

[← Activity 1](activity-01.md) · [Next: Activity 3, Check It, Then Fix It →](activity-03.md)
