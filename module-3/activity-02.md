# Activity 2: Question the Cost Report

**Module 3: Make It, Check It, Share It**

The AI is good at reading a table and telling you what stands out. It is weak at long chains of math. Ask it about the money, then check its numbers yourself in Excel.

> **Starting fresh?**
>
> Open a new chat. Attach **08 Cost Report Nov 30** from the job packet. Copy the prompt in Step 1. You can do this activity without finishing any earlier one.

---

## What you need

- Your **School Job** project, or a new chat
- [08 Cost Report Nov 30](<../job-packet/08 Cost Report Nov 30.xlsx>), from the job packet
- Excel

---

## Step 1: Ask about the money

Upload the cost report to your School Job project. Start a new chat in the project and send this:

```
Which lines in this cost report are over budget, by how much each, and what is the total overrun? Show your math for each line.
```

**You should now see:** a list of over-budget lines, the amount for each, and a total.

---

## Step 2: Check its math in Excel

Open the cost report in Excel. If a yellow bar appears at the top, click **Enable Editing**.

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

- **It can't read the spreadsheet.** Save it as a CSV file in Excel and upload that instead.
- **It gives a total but no math.** Ask: "Show the math for every line, then the total."
- **Excel shows an error for a formula.** Retype the quotation marks around `<0` yourself. Some programs turn straight quotes into curly ones when you copy.

> **Check your AI policy** before you load real cost or bid numbers.

---

[← Activity 1](activity-01.md) · [Next: Activity 3, Check It, Then Fix It →](activity-03.md)
