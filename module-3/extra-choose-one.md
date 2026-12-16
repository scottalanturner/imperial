# Extra: Choose One: RFI, RFQ Checklist, or Lookahead Check

**Module 3: Make It, Check It, Share It** · If there's time in class, or after class. About 12 minutes

> **The one thing:** Check what the AI left out, not only what it wrote.

Three real work products. Pick the one closest to your job and do that one.

> 📋 means **copy the gray box, paste it into your chat, and send.** To copy, tap the two-squares icon in the top right corner of the box. ✏️ means **you type something of your own** before you send.

---

## Steps

### Step 1: Pick one route

| Route | Best for | What you make |
|---|---|---|
| **A. RFI** | Project engineers | An RFI asking the engineer to approve field-installed controllers |
| **B. RFQ checklist** | Proposal, marketing and office people | A checklist of everything the district's RFQ asks for |
| **C. Lookahead check** | Field and project people | The missing pieces in the three-week lookahead |

### Step 2: Open a new chat

You can start here. You don't need anything from an earlier activity.

### Step 3: 📋 Copy the box for your route, paste it, and send

Scroll down to [The route boxes](#the-route-boxes) and copy the box for your route. Each one holds the prompt and the job documents it needs. After you send it, scroll back up here for Step 4.

**You should see:**
- **Route A:** the steps an experienced project engineer would follow, then an RFI with one clear question and a date an answer is needed.
- **Route B:** a checklist grouped by section, each item with its section number.
- **Route C:** a list of missing steps.

### Step 4: 📋 Same chat. Ask what it left out

**Routes A and B,** copy, paste and send:

```
Go back through the source one section at a time. List anything that should be in what you just wrote but isn't.
```

**Route C,** copy, paste and send this one instead:

```
For each gap you found, name the lines on the schedule or the words in the text message that prove it.
```

### Step 5: Read what came back

No AI for this step. Did the second pass find something the first pass missed? In Module 1 you checked that what the AI wrote was really in the source. This is the other direction: what it left out.

<details>
<summary>Route C answer: the two gaps planted in the lookahead</summary>

1. Tape and finish is missing. Hanging drywall ends 12/18 and priming starts 12/22, with nothing in between. The AI can find this one from the schedule alone.
2. The rooftop unit decision is missing. The mechanical sub's text asks for a yes or no by Wednesday 12/16, and the engineer has to sign off first. Neither is on the plan. The AI can only find this one because the box includes the text messages.

</details>

---

## The route boxes

### Route A: RFI

The mechanical sub's text says the factory can ship the rooftop units on time, but only without the factory-installed controllers the spec requires. Only the engineer can approve that change.

```
Goal: an RFI asking the engineer to approve field-installed controllers on the rooftop units, so they can ship on time.
Reader: the MEP engineer, who has to say yes or no quickly.
Process: first tell me how an experienced project engineer writes an RFI that gets a fast answer. Then follow those steps, using the rooftop unit spec and the text from the mechanical sub below.
Check: name the spec section for every requirement you mention.

These are made-up job documents for AI training.

=== DOCUMENT: 04 Spec 23 74 13 Packaged Rooftop Units ===
Section 23 74 13: Packaged Rooftop Air-Conditioning Units
Saltgrass Creek Elementary School. Saltgrass Creek ISD. Halvorsen Pike Architects / Cordell Engineering Group.

PART 1: GENERAL

1.1 Summary
A. This section covers packaged, gas-heat, electric-cooling rooftop units, roof curbs, factory controls, and start-up.
B. Six units are required, RTU-1 through RTU-6, as scheduled on drawing M-601.

1.2 Related sections
A. Section 23 05 93, Testing, Adjusting and Balancing for HVAC.
B. Section 23 09 23, Direct Digital Control System for HVAC.
C. Section 07 72 00, Roof Accessories.

1.3 Submittals
A. Submit the following within 45 days after award of the mechanical subcontract:
1. Product data for each unit: capacities, efficiencies, electrical data, weights, and sound data.
2. Shop drawings showing unit dimensions, roof curb details, and service clearances.
3. Wiring diagrams for power and controls.
4. Sequence of operations, coordinated with Section 23 09 23.
5. Certificate of AHRI rating for each unit.
B. Submit the following before substantial completion:
1. Manufacturer's start-up report for each unit, signed by the factory-authorized technician.
2. Operation and maintenance manuals, two printed copies and one electronic copy.
3. Warranty documents.
C. Do not release units for manufacture until shop drawings are reviewed and returned "No Exceptions Taken" or "Make Corrections Noted."

1.4 Quality assurance
A. Units shall be AHRI certified and UL listed.
B. Energy efficiency shall meet or exceed the energy code adopted by the City of Saltgrass.

1.5 Delivery, storage and handling
A. Deliver units to the site no later than 7 calendar days before the scheduled crane pick.
B. Coordinate delivery and crane picks with the Contractor. Crane picks over or near the occupied school may only take place on Saturdays.
C. Store units on level blocking, off the ground, with factory covers in place.

1.6 Warranty
A. Complete units, parts and labor: 1 year from substantial completion.
B. Compressors: 5 years from substantial completion.
C. Gas heat exchangers: 10 years from substantial completion.

PART 2: PRODUCTS

2.1 Units
A. Basis of design: as scheduled on drawing M-601. Equal products from other manufacturers may be submitted for review.
B. Each unit shall include:
1. Gas heat with modulating burner.
2. Economizer with fault detection.
3. MERV 13 filters, plus one spare set per unit at turnover.
4. Factory-installed BACnet controller, compatible with the District's building automation system.
5. Non-fused disconnect and convenience outlet.

2.2 Roof curbs
A. Factory-built, insulated, 14 inches high, matched to each unit.

PART 3: EXECUTION

3.1 Installation
A. Install units level on roof curbs according to the manufacturer's instructions.
B. Keep service clearances shown on the shop drawings.

3.2 Start-up and testing
A. Start-up shall be done by a factory-authorized technician.
B. Testing and balancing shall be done by an independent agency under Section 23 05 93.

3.3 Training
A. Provide 4 hours of training for District maintenance staff, on site. Video record the session and turn the recording over to the District.

End of section

=== DOCUMENT: 06 Text from Hartline Mechanical (typed out from a phone screenshot) ===
Text thread with Greg Ostrowski, Hartline Mechanical. The screenshot starts partway through an earlier message.

Greg (earlier message, cut off at the top of the screenshot): "...Monday. Will text you as soon as I hear."

Mon, Dec 14, 7:38 AM
Greg: Dana, heard back from the factory. Not good.
Greg: RTU-1 thru RTU-4 ship Feb 8, on site around Feb 12.
Greg: RTU-5 and RTU-6 are worse. Controller backorder. Feb 26 earliest.
Greg: Factory says they can ship all 6 on time WITHOUT the BACnet controllers and send the controllers separately for us to install in the field. Adds about $14k and I'd need the engineer to sign off since the spec calls for factory installed.
Greg: Need a yes or no from you by Wed 12/16 or we lose that slot.
Dana: Ugh. OK. Does on time mean Jan 18?
Greg: Jan 15 actually if we go that route. Can you call me after 10?
Dana: Will call at 10:15
(Read 7:51 AM)
```

### Route B: RFQ checklist

```
Goal: a checklist for our response to the district's RFQ for the 6th grade wing.
Reader: the proposal team, who will use it to make sure nothing is missed.
Process: go through the RFQ below one section at a time. Pull out every requirement, deadline, page limit and scoring item.
Check: give the RFQ section number for each item.

This is a made-up document for AI training.

=== DOCUMENT: 09 RFQ Excerpt 6th Grade Wing ===
Request for Qualifications No. 2027-04
Construction Manager at Risk Services: Saltgrass Creek Middle School 6th Grade Wing Addition
Saltgrass Creek Independent School District. Purchasing Office. Issued December 8, 2026.
Excerpt: Sections 1 to 6 of 11

1. PROJECT DESCRIPTION
1.1 The District will add a two-story, 6th grade wing of about 32,000 square feet to the existing Saltgrass Creek Middle School, 2200 Prairie Ridge Road, Saltgrass, Texas. The wing will hold 18 classrooms, two science labs, a learning commons and support spaces.
1.2 The construction budget is $14,500,000, funded by the District's 2025 bond program.
1.3 The existing school will stay open and occupied during construction. Work near students must follow the District's campus safety requirements.
1.4 Substantial completion is required by July 15, 2028.

2. SCHEDULE OF EVENTS
- RFQ issued: Tuesday, December 8, 2026
- Pre-submittal meeting (optional), Saltgrass Creek Middle School library: Thursday, December 17, 2026, 10:00 a.m.
- Deadline for written questions: Friday, January 8, 2027, 5:00 p.m.
- Final addendum issued: Thursday, January 14, 2027
- Responses due: Friday, January 22, 2027, 2:00 p.m.
- Shortlist notified: Friday, February 5, 2027
- Interviews of shortlisted firms: Week of February 15, 2027
- Board of Trustees action: Monday, March 8, 2027

3. SUBMISSION REQUIREMENTS
3.1 Submit one electronic response as a single PDF through the District's online bid portal. Emailed, faxed or hand-delivered responses will not be accepted.
3.2 Responses received after the deadline in Section 2 will not be opened.
3.3 The response may not exceed 20 pages. The cover letter, tab dividers and resumes do not count toward the 20 pages. Pages beyond the limit will not be read.
3.4 Pages must be 8.5 by 11 inches, with text no smaller than 11 point.
3.5 Resumes are limited to one page per person, for no more than six people.
3.6 The cover letter must be signed by an officer of the firm with authority to bind it.
3.7 Acknowledge every addendum on the form in Attachment B. A response that does not acknowledge all addenda may be found non-responsive.

4. REQUIRED CONTENT
Organize the response under these tabs, in this order:
A. Tab A, Firm information: legal name, years in business, office that will run the project, and bonding capacity, with a letter from the surety.
B. Tab B, Experience: no more than five K-12 projects completed in the last seven years, with at least two built on or next to an occupied campus.
C. Tab C, Proposed team: project executive, project manager, superintendent and preconstruction manager, with an organization chart. Name the superintendent; do not list "to be determined."
D. Tab D, Approach: how the firm will keep students and staff safe on an occupied campus, and how it will phase the work around the school day.
E. Tab E, Schedule and cost control: how the firm manages the schedule and budget during preconstruction and construction.
F. Tab F, HUB participation: the firm's plan to use historically underutilized businesses, using the form in Attachment C.
G. Tab G, References: three owner references from projects in Tab B, with a current phone number and email for each.

5. EVALUATION CRITERIA
5.1 Written responses will be scored out of 100 points:
- K-12 and occupied-campus experience (Tab B): 25
- Proposed team (Tab C): 20
- Approach to safety and phasing on an occupied campus (Tab D): 20
- Schedule and cost control (Tab E): 15
- HUB participation (Tab F): 10
- References (Tab G): 10
- Total: 100
5.2 Shortlisted firms will be interviewed. Each interview is 20 minutes of presentation followed by 10 minutes of questions. The proposed project manager and superintendent must attend and present. Interview scores replace the written scores for shortlisted firms.

6. COMMUNICATIONS
6.1 From the date this RFQ is issued until the Board acts, firms may not contact any Board member, District employee or consultant about this RFQ, except the Purchasing Office as described below. Contact outside this process may disqualify the firm.
6.2 Send all questions in writing to the Purchasing Office through the bid portal by the deadline in Section 2. Answers will be published as addenda.

Sections 7 to 11 (terms and conditions, insurance, forms and attachments) are not included in this excerpt.
```

### Route C: Lookahead check

```
What dependencies are missing from this plan? Check it against the mechanical sub's text messages.

These are made-up job documents for AI training.

=== DOCUMENT: 07 Three-Week Lookahead Dec 14 ===
Three-Week Lookahead Schedule: Saltgrass Creek Elementary School
Prepared by Ray Delgado, Superintendent. Issued Friday, December 11, 2026. Covers December 14, 2026 to January 2, 2027.

ID | Week of | Activity | Area | Responsible | Start | Finish | Notes
L-01 | Dec 14 | Hang drywall, classrooms 201 to 214 | 2nd floor east | Ridgeway Interiors | Mon 12/14 | Fri 12/18 | Crew must be back to 14 by Monday 12/14.
L-02 | Dec 14 | Finish above-ceiling MEP rough-in | 2nd floor east | Hartline Mechanical / Brightline Electric | Mon 12/14 | Fri 12/18 | Needed for the 12/21 inspection.
L-03 | Dec 14 | Brick veneer, north elevation | North elevation | Masonry sub | Mon 12/14 | Thu 12/17 | About 70% done as of 12/10.
L-04 | Dec 14 | Roof membrane, area B (classroom wing) | Roof area B | Roofing sub | Mon 12/14 | Wed 12/16
L-05 | Dec 14 | Curtain wall glass delivery | East laydown | Glazing sub | Mon 12/14 | Mon 12/14 | Was due 12/10. Now Monday.
L-06 | Dec 14 | Regrade east swale at loading dock | East side, loading dock | Sitework sub | Thu 12/17 | Fri 12/18 | Third regrade. Waiting on civil engineer review.
L-07 | Dec 14 | Quiet hours for testing at the old school: no saw cutting or jackhammering on the west side before 11 a.m. | West side | All trades | Tue 12/15 | Wed 12/16 | Tuesday and Wednesday mornings.
L-08 | Dec 21 | City above-ceiling inspection | 2nd floor east | Fieldmark | Mon 12/21 | Mon 12/21 | Already moved once. Cannot move again.
L-09 | Dec 21 | Ceiling grid, classrooms 201 to 214 | 2nd floor east | Ridgeway Interiors | Tue 12/22 | Wed 12/23 | After inspection passes.
L-10 | Dec 21 | Prime walls, classrooms 201 to 214 | 2nd floor east | Paint sub | Tue 12/22 | Wed 12/23
L-11 | Dec 21 | Storefront frames, main entry | Main entry | Glazing sub | Mon 12/21 | Wed 12/23 | Frames delivered 12/10.
L-12 | Dec 21 | No work: holiday | All | All | Thu 12/24 | Fri 12/25
L-13 | Dec 28 | Paint first coat, classrooms 201 to 214 | 2nd floor east | Paint sub | Mon 12/28 | Wed 12/30
L-14 | Dec 28 | Ceiling tile, classrooms 201 to 214 | 2nd floor east | Ridgeway Interiors | Tue 12/29 | Thu 12/31
L-15 | Dec 28 | Pull wire, 1st floor | 1st floor | Brightline Electric | Mon 12/28 | Thu 12/31
L-16 | Dec 28 | Gym roof joists, bays 1 to 4 | Gym | Steel erector | Mon 12/28 | Wed 12/30 | Final gym beam goes up at the beam signing, Friday 1/8.
L-17 | Dec 28 | No work: holiday | All | All | Fri 01/01 | Fri 01/01

=== DOCUMENT: 06 Text from Hartline Mechanical (typed out from a phone screenshot) ===
Text thread with Greg Ostrowski, Hartline Mechanical. The screenshot starts partway through an earlier message.

Greg (earlier message, cut off at the top of the screenshot): "...Monday. Will text you as soon as I hear."

Mon, Dec 14, 7:38 AM
Greg: Dana, heard back from the factory. Not good.
Greg: RTU-1 thru RTU-4 ship Feb 8, on site around Feb 12.
Greg: RTU-5 and RTU-6 are worse. Controller backorder. Feb 26 earliest.
Greg: Factory says they can ship all 6 on time WITHOUT the BACnet controllers and send the controllers separately for us to install in the field. Adds about $14k and I'd need the engineer to sign off since the spec calls for factory installed.
Greg: Need a yes or no from you by Wed 12/16 or we lose that slot.
Dana: Ugh. OK. Does on time mean Jan 18?
Greg: Jan 15 actually if we go that route. Can you call me after 10?
Dana: Will call at 10:15
(Read 7:51 AM)
```

---

## Done early? Go further

**Do a second route.** Open a new chat and start again at Step 3.

**Route C only.** ✏️ Same chat. Copy this box and paste it. Replace `[the gap]` with one gap the AI found. Then send.

```
How does [the gap] affect the work that comes after it on this lookahead?
```

Then 📋 same chat:

```
Give me a milestone timeline that closes this gap.
```

---

## If it doesn't work

- **It answers from general knowledge, not the documents.** Type: `Use only the documents I gave you.`
- **The checklist is short.** Type: `Go through Section 3 again, line by line.`
- **Route C finds only one gap.** Check that the whole box pasted. The text messages are at the bottom of it.

---

[← Back to Module 3](README.md) · [Next extra: Check It, Then Fix It →](extra-check-it-then-fix-it.md)
