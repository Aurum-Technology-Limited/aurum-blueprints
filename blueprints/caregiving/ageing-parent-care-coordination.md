---
id: caregiving.ageing-parent-care-coordination
name: Ageing Parent Care Coordination
description: "Check-in calls, shopping, appointments, home help and family updates for an ageing mother or father, organised so your parent stays in charge and nobody carries it all."
category: personal
version: 1.0.0
tags: [caregiving, ageing-parent-care-coordination, carer, everyone, ageing-parents, elderly-care, check-in-calls, home-help, shopping, family-updates]
author: Aurum Technology
starter_structure:
  templates:
    - household-chores
    - meeting-notes
    - purchase-decision
    - weekly-meal-plan
    - metrics-log
  pillars:
    - name: Caregiving
      emoji: "🫶"
      description: "Caring for someone who needs you: an ageing parent, a disabled child or partner, someone through serious illness, coordinating appointments and benefits, care at home or in a home, and the carer's own limits."
      pillarFrontmatter:
        review_cadence: monthly
      areas:
        - name: Ageing Parent Care Coordination
          description: "Organising the growing needs of an ageing mother or father, from check-in calls and shopping to appointments, home help and family updates."
          projects:
            - name: What matters most to your parent this year
              description: |-
                ## Purpose
                Before anyone organises anything, ask the person it is for. Twenty minutes over a hot drink tells you what a good week looks like to your mother or father: the garden, the card game, being left in peace until ten. Every later choice about help is easier when you can hold it up against that.

                ## Milestones
                1. An unhurried talk had, in person or by phone.
                2. Three things your parent most wants to keep doing, in their own words.
                3. One thing that is worrying them at the moment.
                4. The notes read back to them and agreed.

                ## Notes
                Some parents talk more easily while doing something, such as cooking or walking. If finding words is hard for them, ask someone they trust to sit with you.

                Before you start: this plan is general information to help you organise your own health. It is not medical advice, and it does not replace a doctor, nurse, pharmacist or other qualified professional who knows your situation. Check any change to treatment, medicine, diet or activity with them first. If you feel very unwell or think it is an emergency, call your local emergency number now.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "A short note in your parent's own words lists three things they want to keep doing and one current worry, and they have agreed it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ring your parent and ask for twenty minutes to talk"
                - "Ask what a good week looks like to them"
                - "Write down three things they want to keep doing, in their words"
                - "Read the note back and change anything they disagree with"
            - name: One-page picture of a normal week
              description: |-
                ## Purpose
                Worry is vague and a list is not. One sheet with three columns (manages alone, needs a hand, cannot do now) shows where help is needed and, just as useful, where it is not. It takes half an hour, and you will use it with family, doctors and helpers from now on.

                ## Milestones
                1. Everyday jobs listed: food, washing, housework, money, medicines, getting about, company.
                2. Each job placed in one of the three columns with your parent.
                3. The two gaps that matter most marked.
                4. The date written at the top so you can compare it later.

                ## Notes
                Fill it in for an ordinary bad day, not the best one. Let your parent place their own jobs in the columns where they can.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A dated one-page sheet sorts your parent's everyday jobs into three columns, with the two biggest gaps marked."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Draw three columns: manages alone, needs a hand, cannot do now"
                - "List the everyday jobs with your parent and place each one"
                - "Mark the two gaps that matter most"
                - "Date the sheet and keep a photo of it on your phone"
            - name: Check-in calls at a set time
              description: |-
                ## Purpose
                A call at a set time stops being a check-up and becomes something to look forward to. It also means that a missed call tells you something. Two short calls a week, on the same days at the same hour, often show you more than one long one when you happen to think of it.

                ## Milestones
                1. Days and times chosen by your parent.
                2. A plan agreed for what each of you does if a call is missed.
                3. Four weeks of calls made as planned.
                4. Another caller found for one of the days, if there is anyone to ask.

                ## Notes
                If you live close, a knock on the door does the same job. Ask about their day before you ask about tablets. If a call is missed, try again, then ring the person nearby you agreed on. If you think your parent may be hurt, call the local emergency number.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Check-in calls have happened on the agreed days for four weeks, and you both know what happens when one is missed."
                cadence: rolling
              tasks:
                - "Ask your parent which two days and what time suit them"
                - "Agree what you will do if they do not pick up"
                - "Make the check-in call @recurring(weekly:wed,sun)"
                - "Ask one other person to take a call each week"
            - name: Key numbers on one sheet
              description: |-
                ## Purpose
                When something goes wrong, nobody wants to hunt for the doctor's number. One large-print sheet by the phone, with the same list on your own, covers the doctor, the pharmacy, the neighbour, the landlord, the power company and you. It costs nothing and takes one visit.

                ## Milestones
                1. The local emergency number written at the top in large print.
                2. Doctor, pharmacy and out-of-hours health line added.
                3. Two people nearby who have agreed to be called.
                4. A copy by the phone, one in a bag or wallet, and one on your own phone.

                ## Notes
                Do not put bank details, PINs or passwords on this sheet. Visitors will see it.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A large-print contact sheet is by the phone at your parent's home and a matching copy is saved on yours."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write the emergency number, the doctor and the pharmacy at the top"
                - "Ask two people nearby if they are happy to be on the list"
                - "Put the sheet by the phone and a copy in your parent's bag or wallet"
                - "Check that every number on the sheet is still right @recurring(yearly)"
            - name: People who already lend a hand
              description: |-
                ## Purpose
                You may not be as alone in this as it feels. The neighbour who takes the bins out, the friend who rings on Thursdays and the person at the corner shop are already part of the picture. Naming them, thanking them and knowing how to reach them turns kindness into something you can count on.

                ## Milestones
                1. Everyone who sees your parent in a normal month listed.
                2. The help each one already gives written beside the name.
                3. Phone numbers asked for and saved, with their agreement.
                4. A thank-you said to each one.

                ## Notes
                Ask your parent before you contact anyone. Some people would rather their friends were not told everything. If the list is very short, that is worth knowing too.
              priority: low
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "A list shows who regularly sees your parent, what each person does and how to reach them, and each one has been thanked."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask your parent who they saw or spoke to in the last month"
                - "Write down what each person already does"
                - "Ask each one if you may keep their number"
                - "Send a short thank-you message or card"
            - name: What you can and cannot do each week
              description: |-
                ## Purpose
                Caring jobs grow to fill whoever says yes. Deciding your own hours now, while things are fairly calm, means you offer only what you can keep up. An honest two hours every week is worth more to your parent than a promise of everything that falls apart in a month.

                ## Milestones
                1. Your free hours in a normal week counted.
                2. Two lists written: jobs you are happy to do, and jobs you are not.
                3. Your limit said out loud to your parent and to family.
                4. A name or a service noted for the jobs you cannot do.

                ## Notes
                If you already feel worn out, low or unwell, speak to your own doctor and tell them you are looking after someone.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A written weekly limit on your caring time has been shared with your parent and family, with a plan for the jobs you will not do."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Count the hours you can really spare in a normal week"
                - "List the jobs you are happy to do and the ones you are not"
                - "Tell your parent and family what you can offer"
                - "Check whether your limit is still right @recurring(quarterly)"
            - name: Everyday things moved within easy reach
              description: |-
                ## Purpose
                High cupboards and low drawers make simple jobs tiring. In one visit you can move the mugs, the pans, the tin opener and the post to somewhere between hip and shoulder height, and clear the way from chair to door. Nothing needs buying, and your parent may feel the difference the same day.

                ## Milestones
                1. The ten things your parent uses every day named.
                2. Each one moved to a place they can reach without stretching or bending.
                3. Walkways between bed, bathroom, kitchen and door cleared.
                4. Your parent happy with where everything went.

                ## Notes
                Ask first and move things together. A place that looks wrong to you may be the one they can find in the dark.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The ten things your parent uses most sit between hip and shoulder height, in places they chose or agreed."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Watch your parent make a hot drink and note what is hard to reach"
                - "List the ten things they use every day"
                - "Move them together to a shelf or worktop at an easy height"
                - "Ask a week later if anything should move back"
            - name: First short update to the family
              description: |-
                ## Purpose
                Relatives who hear nothing either panic or assume all is well. A message of five lines, sent to everyone at once, gives the same facts to the brother in the next street and the cousin overseas. It also saves you telling the same story six times.

                ## Milestones
                1. Your parent asked what they are happy to have shared.
                2. One list or group chosen for family news.
                3. A five-line message sent: how things are, what is planned, what would help.
                4. Replies read, and one offer of help accepted.

                ## Notes
                Keep health details short unless your parent agrees to more. If your family is small or distant, send it to one trusted friend instead.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "One five-line update, agreed with your parent, has gone at the same time to everyone who should hear it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask your parent what they are happy for others to know"
                - "Write five lines: how things are, what is planned, what would help"
                - "Send it to everyone in one message"
                - "Say yes to one offer of help"
            - name: Permission to speak for your parent
              description: |-
                ## Purpose
                Sooner or later a doctor's office or a power company will say they cannot talk to you. Many have a form, a note on the file or a password that fixes it, as long as your parent agrees while they are able to. Doing this in a calm month saves hours in a bad one.

                ## Milestones
                1. The organisations that matter listed: doctor, pharmacy, bank, power, phone, landlord.
                2. Each one asked what it needs before it will speak to you.
                3. Forms filled in and signed by your parent, where they agree.
                4. A note kept of who has agreed and on what date.

                ## Notes
                This is permission to talk. It is not the legal power to decide or sign for your parent. Ask a qualified lawyer about that.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Your parent's doctor and at least two other organisations have your name on file as someone they may speak to."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "List the organisations you may need to ring"
                - "Ask your parent which of them you may speak to"
                - "Ask the doctor's office how to add you as a contact"
                - "Keep a note of each permission and its date"
            - name: Spare keys and a way in
              description: |-
                ## Purpose
                A locked door is the last thing you need when a phone goes unanswered. Two spare sets with people who live close, and a note of who has them, mean help can get inside in minutes. It is also the moment to check that your parent can open their own door with ease.

                ## Milestones
                1. Working spare keys tested in the lock.
                2. Two people nearby holding a set, agreed with your parent.
                3. A dated list of who has which key.
                4. Any stiff lock or awkward chain fixed or reported to the landlord.

                ## Notes
                Never label a key with the address. If nobody lives near, ask a qualified locksmith or a local home safety service about a secure key box.
              priority: medium
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Two trusted people hold tested keys to your parent's home, and a dated list says who."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask your parent who they would trust with a key"
                - "Get spare keys cut and test each one in the door"
                - "Give out the keys and write down who has them"
                - "Check who still holds a key @recurring(yearly)"
            - name: One shared calendar for visits and appointments
              description: |-
                ## Purpose
                Two people turn up on Monday and nobody comes on Thursday: that is life without one calendar. It can be a paper one on the kitchen wall, a shared calendar on your phones, or a photo of the first sent out every Sunday. What counts is that there is one, and that your parent can see it.

                ## Milestones
                1. One calendar chosen that your parent can read.
                2. The next eight weeks of visits, deliveries and appointments written in.
                3. Everyone who helps can see it, or is sent a photo of it.
                4. Four Sunday checks done in a row.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "One calendar holds every visit and appointment for the next eight weeks, and the week ahead has been checked four Sundays running."
                cadence: rolling
              tasks:
                - "Choose a wall calendar or a shared phone calendar with your parent"
                - "Write in every visit, delivery and appointment you know about"
                - "Show everyone who helps where to find it"
                - "Look at the week ahead and fill any gaps @recurring(weekly:sun)"
            - name: Weekly shop and cupboard check
              description: |-
                ## Purpose
                An empty fridge, or four open jars of jam, says a lot about how the week went. A standing list, a set day and a quick look in the cupboards keep food in the house without long talks about it. Go together when you can: choosing your own apples is part of a good life.

                ## Milestones
                1. A standing list of the basics your parent likes to have in.
                2. A set day, and a person or delivery service for each week.
                3. Out-of-date food cleared, with your parent's say-so.
                4. Six weekly shops done without a gap.

                ## Notes
                If clothes are getting loose, meals are being skipped or swallowing looks hard, tell the doctor. For a special diet, ask a nurse or dietitian what should be on the list.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Six weekly shops in a row were done from a standing list, with the cupboards checked each time."
                cadence: rolling
              tasks:
                - "Write a standing list of the twenty things your parent always wants in"
                - "Agree the shopping day and who does it"
                - "Do the weekly shop and look in the fridge and cupboards @recurring(weekly:fri)"
                - "Ask the local shops which of them deliver"
            - name: Post and bills looked at together
              description: |-
                ## Purpose
                Unopened envelopes can be the first sign that things are getting harder. Once a month, sit down together, sort the post into pay, reply and bin, and check that the regular bills have gone out. Your parent stays in charge of the money, and nothing gets cut off because of a missed letter.

                ## Milestones
                1. A tray or box where all the post goes.
                2. A list of regular bills with how and when each is paid.
                3. Overdue bills found and the companies contacted.
                4. Three monthly sit-downs done.

                ## Notes
                Do not use your parent's bank card or sign in as them. Ask the bank what it offers for helping someone with their money, and ask a qualified lawyer if you need legal authority. A free debt advice service can help if bills have piled up.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every regular bill is on one list, and three monthly post sessions have been done with each overdue letter answered."
                cadence: rolling
              tasks:
                - "Set up one tray for all the post"
                - "List the regular bills and how each is paid"
                - "Go through the post and bills together @recurring(monthly:5)"
                - "Contact any company with an overdue bill and ask what it can offer"
            - name: Monthly family update
              description: |-
                ## Purpose
                Family news travels badly, and whoever does the most ends up repeating it. One message a month, with the same five headings each time, keeps everyone informed and makes asking for help ordinary, because the last line is always what is needed next.

                ## Milestones
                1. Five fixed headings chosen: health, home, money, happy news, help needed.
                2. Agreement with your parent on what stays private.
                3. A sending day fixed.
                4. Three updates sent, each with one clear request.

                ## Notes
                Leave out anything you would not say in front of your parent. Better still, let them add a line of their own.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three monthly updates have gone to the whole family, each ending with one clear request."
                cadence: rolling
              tasks:
                - "Choose five headings you will use every time"
                - "Agree with your parent what stays private"
                - "Send the family update with one clear request @recurring(monthly:28)"
                - "Ask the agent to draft the update from your notes, then correct it"
                - "Thank by name whoever helped since the last one"
            - name: Housework and laundry shared out fairly
              description: |-
                ## Purpose
                Clean sheets and a clear sink do a lot for how a day feels, and they are easy to miss when nobody owns them. Write down which jobs your parent wants to keep, which they would gladly give away and who will do those. Nobody needs a spotless house. They need a comfortable one.

                ## Milestones
                1. The weekly and monthly jobs listed for this home.
                2. Jobs your parent wants to keep marked as theirs.
                3. A name beside every other job.
                4. The list running for a month and trimmed to what matters.

                ## Notes
                Start from the **Household chores** template.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every household job has a name beside it and the list has run for a full month."
                cadence: rolling
              tasks:
                - "Walk through the home with your parent and list the regular jobs"
                - "Mark the ones your parent wants to keep"
                - "Put a name beside each of the rest"
                - "Change the bed and check the laundry basket @recurring(weekly:mon)"
            - name: Lifts and notes for every appointment
              description: |-
                ## Purpose
                An appointment is really four jobs: getting there, being heard, remembering what was said and doing what comes next. Give each one a name before the day. A companion with a notebook is often worth more than a lift.

                ## Milestones
                1. The next two months of appointments on one list.
                2. A way there and back arranged for each.
                3. A companion, or a written list of questions, for the ones that matter.
                4. A same-day note of what was said and what happens next.

                ## Notes
                Start from the **Meeting notes** template. Your parent decides who comes into the room and who sees the notes.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every appointment in the last two months had a way there, help with being heard and same-day notes."
                cadence: rolling
              tasks:
                - "List the appointments already booked"
                - "Arrange a way there and back for the next one"
                - "Write your parent's three main questions for it"
                - "Check that next month's appointments each have a lift and a companion @recurring(monthly:24)"
            - name: Visit notebook kept at the house
              description: |-
                ## Purpose
                Whoever comes through the door sees something: a good appetite, a new bruise, a letter from the hospital. A notebook by the kettle lets each visitor leave two lines for the next one. After a month it can show patterns that no single person would have spotted.

                ## Milestones
                1. A notebook in a place your parent chose.
                2. A first page that says what to write and what to leave out.
                3. Everyone who visits asked to add a line.
                4. A monthly read-through done with your parent.

                ## Notes
                It is your parent's home and your parent's notebook, so write nothing you would not want them to read. A fall or a new bruise is for the doctor, not just the book. Sudden confusion needs medical help at once.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "The notebook has entries from at least two people over a month and has been read through once with your parent."
                cadence: rolling
              tasks:
                - "Put any spare notebook and a pen where visitors will see them"
                - "Write a first page that says what to note"
                - "Ask each visitor to leave two lines"
                - "Read the notebook through together and look for patterns @recurring(monthly:12)"
            - name: Small repairs and upkeep list
              description: |-
                ## Purpose
                A dripping tap, a dead bulb on the stairs and a loose mat each seem too small to ring anyone about. Put together, they make a home harder to live in. One running list, sorted into what you can do, what a landlord must do and what needs a qualified person, gets them finished.

                ## Milestones
                1. Every room walked through and the faults listed.
                2. Each fault marked: family, landlord or qualified worker.
                3. The ones that affect safety done first.
                4. Details of two trusted local workers kept with the list.

                ## Notes
                Leave gas, electrics and roofs to qualified people. Never agree to work with someone who turns up at the door.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The repairs list has been checked this quarter and nothing that affects safety is still waiting."
                cadence: rolling
              tasks:
                - "List what is broken or awkward, room by room, with your parent"
                - "Fix or report the one that affects safety most"
                - "Ask two neighbours which local workers they trust"
                - "Walk round again and update the repairs list @recurring(quarterly)"
            - name: Something enjoyable every month
              description: |-
                ## Purpose
                It is easy to become your parent's manager and stop being their family. One thing a month with no errands attached, such as an old film, a walk by the water or a visit to a friend, keeps the two of you more than a list of jobs. Let them pick.

                ## Milestones
                1. A list of ten pleasures, most of them free.
                2. A date in the calendar each month with no errands allowed.
                3. Three outings or afternoons enjoyed.
                4. One photo or line kept from each.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three months running you have done one thing together just for pleasure, chosen by your parent."
                cadence: rolling
              tasks:
                - "Ask your parent what they used to love doing"
                - "List ten things you could do together, mostly free"
                - "Do one enjoyable thing together with no errands @recurring(monthly:20)"
                - "Keep one photo or one line from each"
            - name: Three-monthly look at what has changed
              description: |-
                ## Purpose
                Needs creep up so slowly that the people closest often miss it. Every three months, fill in a fresh one-page picture and lay it beside the last. The differences tell you what to add, what to stop and what to raise with the doctor.

                ## Milestones
                1. A fresh one-page picture filled in with your parent.
                2. The changes since last time marked.
                3. One thing added, stopped or handed over as a result.
                4. Anything about health passed on to the doctor.

                ## Notes
                Look for good news too. After an illness, some help can be handed back.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Four quarterly pictures sit together in one place, each with one change made because of it."
                cadence: cyclic
              tasks:
                - "Put the first dated picture somewhere you will find it"
                - "Fill in a fresh one-page picture and compare it with the last @recurring(quarterly)"
                - "Choose one thing to add, stop or hand over"
                - "Tell the doctor about any change in health or memory"
            - name: Changes worth a call to the doctor
              description: |-
                ## Purpose
                Growing older is not an illness, and some changes should never be put down to age. Losing weight without trying, a fall, giving up food or drink, or a mood that stays low all deserve a call, and sudden confusion is an emergency. Knowing the list before you need it means you ring on the first day, not the tenth.

                ## Milestones
                1. Your health service's advice on warning signs in older people read.
                2. A short list on the fridge: emergency, ring today, mention next time.
                3. The right number beside each heading.
                4. The list shown to everyone who visits.

                ## Notes
                You do not have to be sure. Ring the doctor or a health advice line and say what changed and when. For chest pain, trouble breathing, signs of a stroke, sudden confusion, a blow to the head or someone you cannot wake, call the emergency number or go to an emergency department at once.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A three-part list of warning signs, based on your health service's advice and with a number beside each part, is on the fridge."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Read your health service's page on illness in older people"
                - "Write three headings: emergency, ring today, mention next time"
                - "Put the right phone number beside each heading"
                - "Show the list to everyone who visits often"
            - name: Offering help without taking over
              description: |-
                ## Purpose
                Help that arrives like an order gets refused, even when it is needed. Small changes in wording, such as offering two choices, asking for advice or saying what it would do for you, leave your parent in charge. It is a skill, and you can practise it on tiny things.

                ## Milestones
                1. Three recent talks that went badly looked at honestly.
                2. New words ready for each of them.
                3. The new wording tried on small matters first.
                4. A note of what worked, shared with anyone else who helps.

                ## Notes
                One to try: would it help if I did the shopping on Friday, or would you rather we went together?
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You have offered help in a new way three times and written down which wording worked."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write down the last offer of help that was refused"
                - "Rewrite it as a choice between two things"
                - "Try the new wording on something small this week"
                - "Note what worked and tell the others who help"
            - name: How care works where your parent lives
              description: |-
                ## Purpose
                Every place has its own maze: a local authority, a health service, an insurer, charities, faith groups, sometimes a village nurse. Two or three phone calls will show you who decides what, what is free and what has to be asked for. Do it before there is a crisis and you will ask better questions.

                ## Milestones
                1. The public office that handles care for older people found.
                2. One charity or helpline for older people rung.
                3. A one-page map of who does what, with numbers.
                4. Any help your parent could ask for now noted, with how to apply.

                ## Notes
                Rules and costs differ from place to place and change often. Use the official office or a well-known charity, and write down the date you checked.
              priority: medium
              deadlineOffsetDays: 45
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A one-page map names the public office, a charity and the health contacts for your parent's area, with the date checked."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Search for the public office that helps older people where your parent lives"
                - "Ring a charity for older people and ask what is free"
                - "Write a one-page map of who does what"
                - "Note one kind of help your parent could ask for now"
            - name: Phone calls that are easy to hear and answer
              description: |-
                ## Purpose
                Half-heard calls are tiring for both of you, and some parents simply stop picking up. Speaking a little slower, turning off the television, using the loudspeaker and saving big shortcuts all help before you buy anything. A hearing check may help more than any new phone.

                ## Milestones
                1. A short note, in your parent's words, of what goes wrong on calls.
                2. The phone's own volume, loudspeaker and text size settings adjusted.
                3. Your number and two others saved as one-touch shortcuts.
                4. A hearing check suggested if calls are still hard.

                ## Notes
                If hearing gets worse suddenly, ask for medical help straight away.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "On a test call your parent answered, heard you and rang three saved numbers without help."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask your parent what is hard about phone calls"
                - "Turn up the volume and text size in the phone's settings"
                - "Save three people as one-touch shortcuts"
                - "Make a test call and change what did not work"
            - name: House rule for scam calls and doorstep callers
              description: |-
                ## Purpose
                Scams aimed at older people are clever, and being caught by one says nothing about how sharp somebody is. One rule for the whole family helps a great deal: nobody pays, shares a code or lets anyone in without ringing a second person first. Practise it together so that saying no feels normal.

                ## Milestones
                1. The rule written in large print by the phone and the door.
                2. A person your parent is happy to ring before paying or agreeing.
                3. One sentence practised for ending a call.
                4. The bank's own number and your country's fraud reporting line on the contact sheet.

                ## Notes
                If money has already gone, ring the bank first, using the number on the back of the card. Do not blame your parent. Shame is what keeps people quiet.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The rule is on display, and your parent has practised it once and knows who to ring before paying anyone."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Talk about a scam you have both heard of"
                - "Write the rule in large print for the phone and the door"
                - "Practise one sentence for ending a call"
                - "Add the bank and the fraud reporting line to the contact sheet"
            - name: First job to hand to paid help
              description: |-
                ## Purpose
                Paid help often works best when it starts small: two hours of cleaning, someone to cut the grass, a person to sit and chat. Choose the job that drains you or your parent most, not the one that looks worst. It also lets your parent get used to a new face before more is needed.

                ## Milestones
                1. One job chosen with your parent.
                2. A monthly sum agreed, and who pays it.
                3. Two or three helpers or services compared on the same points.
                4. References checked before anyone starts.

                ## Notes
                Start from the **Purchase decision** template. If you pay someone directly, check what the law where you live says about tax, insurance and contracts. An official employment or tax office can tell you.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One job is chosen, a budget is set and a helper is picked after checking at least one reference."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Ask your parent which job they would gladly give away"
                - "Agree a monthly sum and who pays"
                - "Ask neighbours and friends for two names"
                - "Check references before you say yes"
            - name: Trial month with a home helper
              description: |-
                ## Purpose
                Four weeks on trial takes the weight out of a hard decision, because nobody is agreeing to anything for ever. Be there for the first visit, step back for the second and ask your parent honestly at the end. Most problems in month one are about small things that were never said.

                ## Milestones
                1. A short written list of what is done and how your parent likes it.
                2. First visit done with you or someone familiar there.
                3. A check-in with your parent after each week.
                4. A decision at the end: carry on, change something or stop.

                ## Notes
                Keep cash, cards and papers out of sight at first, for everyone's comfort. If something feels wrong, ask your parent about it when the helper is not there. If your parent may have been hurt, threatened or robbed, stop the visits and tell the police or social services.
              priority: medium
              deadlineOffsetDays: 90
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Four weekly visits are done, your parent was asked after each one, and a clear decision is written down."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Write one page on what is done and how your parent likes it"
                - "Be there for the first visit and make the introductions"
                - "Ask your parent how it went after each visit"
                - "Decide together at four weeks: carry on, change or stop"
            - name: Meals on the days nobody visits
              description: |-
                ## Purpose
                People who eat alone often slide into toast and tea. Look at the days with no visitor and put one easy meal on each: a freezer portion, a lunch club, a neighbour who cooks extra or a delivery service. Company can help an appetite as much as the food does.

                ## Milestones
                1. The empty days in the week marked.
                2. One meal your parent likes planned for each of those days.
                3. Large-print labels on anything stored.
                4. Two weeks tried and adjusted.

                ## Notes
                Start from the **Weekly meal plan** template. Ask the doctor, a nurse or a dietitian about special diets, weight loss or trouble swallowing. Check that your parent can heat food safely.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every day with no visitor has a meal your parent likes, and the plan has run for two weeks."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Mark the days when your parent eats alone"
                - "Ask which five meals they never tire of"
                - "Match a meal or an invitation to each empty day"
                - "Ask after two weeks what was eaten and what was not"
            - name: Regular outings without relying on one driver
              description: |-
                ## Purpose
                If every trip depends on you, your parent stays home when you are busy. Community transport, a shared taxi, a bus with an easy step or a neighbour going the same way: many places have more options than people think. Try each one together once, so the first trip alone is not the first trip.

                ## Milestones
                1. The three trips your parent most wants to make listed.
                2. Two ways of getting to each, apart from you.
                3. Each option tried once together.
                4. Fares, booking numbers and times on one card.

                ## Notes
                If you are worried about your parent's own driving, start with their doctor and an eye test. Each country has its own rules.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Your parent can reach their three favourite places in two ways that do not need you, all written on one card."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Ask which three places your parent most wants to get to"
                - "Ask the local authority, a charity or neighbours about transport"
                - "Try one option together this month"
                - "Write the times and booking numbers on a card"
            - name: Company close to home
              description: |-
                ## Purpose
                Long afternoons with nobody to talk to can wear a person down as surely as a bad knee. Look for what fits your parent, not older people in general: a choir, a prayer group, chess in the park, a phone friend. One good fit a week is plenty.

                ## Milestones
                1. A note of what your parent enjoys and what they cannot stand.
                2. Five local groups or services found, most of them free or cheap.
                3. Two tried, with someone for company the first time.
                4. One that has become a habit.

                ## Notes
                Shy parents often do better with a phone friend or one visitor than with a busy room. Ask a charity for older people if it runs a befriending service.
              priority: medium
              frontmatter:
                mode: research
                output_kind: habit
                success_criteria: "Your parent has tried two local groups or a phone friend and goes back to one of them."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Ask your parent what they would enjoy and what they would hate"
                - "Look at notice boards, the library and faith groups for five ideas"
                - "Go along together to the first one"
                - "Ask how it felt before you suggest the next"
            - name: Shopping money and shared costs
              description: |-
                ## Purpose
                Small sums cause big family rows. Who paid for the new kettle, and was it a gift or a loan? One simple record of what was spent for your parent, by whom, with the receipts in an envelope, keeps trust between you all. It also protects you if anyone ever asks.

                ## Milestones
                1. Agreement on what your parent pays for and what family pays for.
                2. One way of paying shoppers back chosen.
                3. A record with date, item, amount and who paid.
                4. Three months kept with receipts.

                ## Notes
                Keep your parent's money and yours apart at all times. If you handle their money often, ask the bank and a qualified lawyer what you need in place.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Three months of spending for your parent are written down with receipts, and everyone who paid out has been paid back or thanked."
                cadence: rolling
              tasks:
                - "Agree with your parent what comes out of their money"
                - "Start a page with date, item, amount and who paid"
                - "Put receipts in one envelope or photograph them"
                - "Settle up and total the month @recurring(monthly:2)"
            - name: Paperwork drawer sorted into one folder
              description: |-
                ## Purpose
                Every family has a drawer where the insurance, an old warranty and a birth certificate live together. An afternoon turns it into one folder: identity, home, health, money, pension, insurance. You are not prying. You are making sure the right page can be found on a bad day.

                ## Milestones
                1. Your parent's permission, and their company while you sort.
                2. Six labelled sections or envelopes.
                3. The papers that are missing or out of date listed.
                4. The folder in a safe place that one other person knows about.

                ## Notes
                Throw nothing away until your parent has seen it. Write down where the will is kept, not what it says.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Key papers sit in six labelled sections in one folder, with a list of what is missing and one other person told where it is."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Ask your parent if you can sort the papers together"
                - "Label six envelopes: identity, home, health, money, pension, insurance"
                - "Sort for one hour, then stop"
                - "List what is missing or out of date"
            - name: Legal papers talked about early
              description: |-
                ## Purpose
                In many countries a person can choose who may decide for them, but only while they are able to understand and sign. Left too late, a family may face a slower official process instead. A calm talk now, and one visit to a qualified lawyer, is a kindness to everyone, your parent first.

                ## Milestones
                1. Your parent asked who they would trust to decide for them.
                2. The local names for these papers found from an official source.
                3. A meeting held between your parent and a qualified lawyer.
                4. A note of where the signed papers are kept.

                ## Notes
                The choice is your parent's alone, so let them see the lawyer without you for part of the time. Names, forms and rules differ in every country: you may hear of a lasting, enduring, continuing or durable power of attorney. If your parent has a home or money in two countries, ask whether one paper covers both.
              priority: high
              deadlineOffsetDays: 90
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Your parent has spoken to a qualified lawyer about who could act for them and has decided what to do."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Ask your parent who they would trust to speak for them"
                - "Read your government's page on making decisions for someone else"
                - "Help your parent book a qualified lawyer or a free legal clinic"
                - "Write down where any signed papers are kept"
            - name: A big appointment prepared the week before
              description: |-
                ## Purpose
                Ten minutes with a specialist goes fast, and the best question often arrives on the way home. Half an hour the week before gives you a one-page summary: what has changed, what your parent takes and what they most want to ask. Hand it over at the start, and the visit can be about them.

                ## Milestones
                1. A one-page summary with changes, medicines and allergies.
                2. Your parent's three questions in order.
                3. The building, the way there and any interpreter or wheelchair arranged.
                4. Answers written down, with who does what next.

                ## Notes
                Bring the medicines in their boxes if you are unsure of the names. If something is unclear, ask them to say it again in plain words.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Your parent went in with a one-page summary and three questions, and came out with written answers."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write one page: what has changed, medicines, allergies"
                - "Ask your parent for their three questions, most important first"
                - "Ask the agent to shorten your notes to one page, then check every line"
                - "Check the place, the entrance and how you will get there"
                - "Write up the answers before the day ends"
            - name: Bag and papers for a sudden hospital visit
              description: |-
                ## Purpose
                Hospital trips rarely come at a good time. A packed bag and one sheet of facts by the door mean that whoever goes along, even a neighbour, has what the staff will ask for. Packing it takes an hour and uses things already in the house.

                ## Milestones
                1. A sheet with conditions, medicines, allergies and contacts.
                2. A bag with nightwear, slippers, a phone charger, and spare glasses or hearing aid batteries if used.
                3. A note of who will look after the home, any pets and the post.
                4. A neighbour and one relative told where the bag is.

                ## Notes
                Ask the pharmacist to check the medicine list, and replace it whenever a medicine changes.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A packed bag and an up-to-date fact sheet are by the door, and two people know where they are."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write one sheet: conditions, medicines, allergies, contacts"
                - "Pack a bag with your parent from things they already own"
                - "Ask who would see to pets, plants and post"
                - "Check that the sheet and the bag are up to date @recurring(quarterly)"
            - name: Cover while you are away
              description: |-
                ## Purpose
                You are allowed a week off, and your parent will manage better if it is planned than if you slip away worried. Two people who know the routine, a written week and one number to ring are usually enough. Start a month before, and do a practice day.

                ## Milestones
                1. The dates told to your parent early.
                2. A written week: calls, shopping, visits, bins, appointments.
                3. Two people who have agreed to cover, with a key and the contact sheet.
                4. A practice day done before you go.

                ## Notes
                Agree what counts as urgent enough to ring you. Everything else can wait until you are home.
              priority: medium
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "You were away for the planned days and every job on the written week was done by someone else."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Tell your parent the dates and ask what worries them"
                - "Write out the week, job by job"
                - "Ask two people to share the cover"
                - "Run one practice day before you leave"
            - name: Home ready for the hard season
              description: |-
                ## Purpose
                Every place has a time of year that is harder on older people: deep cold, fierce heat, storms or heavy rain. A visit a month before it starts lets you check heating or cooling, food, torches and medicines, and who will knock on the door. Make it a pleasant afternoon, not an inspection.

                ## Milestones
                1. The risky months for your parent's area named.
                2. Heating, fans or shutters checked by the right person.
                3. Food, water, medicines and light in the house, as local advice suggests.
                4. A neighbour who will knock during bad weather.

                ## Notes
                Follow your weather service and local emergency office on what to store and when to leave. Ask the doctor or pharmacist what to do about medicines in extreme heat or a power cut. Never use a generator, a barbecue or a camping stove indoors, or a gas oven for heat, because the fumes can kill. Fit a carbon monoxide alarm where anything burns fuel.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The check was done at least a month before the hard season, and a neighbour has agreed to knock."
                cadence: cyclic
              tasks:
                - "Ask which time of year your parent finds hardest"
                - "Do the visit before the hard season and tick off each check @recurring(yearly)"
                - "Ask a neighbour to knock when the weather is bad"
                - "Look up local help with the cost of heating or cooling"
            - name: Family celebration planned around your parent
              description: |-
                ## Purpose
                Big gatherings can be hard work at eighty-five: noise, late meals, a strange bathroom. Plan the day around the guest of honour, with a quiet chair, an early finish and a favourite dish, and everyone has a better party. Small and short is a fine party too.

                ## Milestones
                1. Your parent asked who and what would make them happy.
                2. A place with easy steps, a toilet close by and a quiet corner.
                3. A start and finish time that suits their best hours.
                4. Someone, not you, in charge of getting them home.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The celebration took place at your parent's best time of day, and they chose at least two things about it."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Ask your parent who they most want to see"
                - "Pick a date, a short time and an easy place"
                - "Give one relative the job of looking after the guest of honour"
                - "Send a few photos to everyone who could not come"
            - name: Only child with nobody to share it
              description: |-
                ## Purpose
                No brothers or sisters means no arguments, and nobody to ring at midnight either. You need a small circle built on purpose: one person near your parent, one person near you and one professional who knows the family. Three is enough to stop it all resting on you.

                ## Milestones
                1. One person near your parent who will look in.
                2. One friend of yours who knows the whole picture.
                3. One professional or charity worker with your name on file.
                4. A short note that each of them holds on what to do if you are ill.

                ## Notes
                The same plan works if you have brothers or sisters who cannot or will not help.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Three named people know the situation, and each has a short note on what to do if you cannot be reached."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Write down three people or services you could ask"
                - "Ask one of them this week, with one small clear request"
                - "Give each of them the contact sheet"
                - "Tell all three what to do if you fall ill"
            - name: Two parents with different needs
              description: |-
                ## Purpose
                While one parent gives the care and the other gets it, the first can disappear from view. They get tired, skip their own appointments and say they are fine. Plan for two people, not one couple, and ask each of them alone what would help.

                ## Milestones
                1. A talk with each parent on their own.
                2. A separate one-page picture for each.
                3. One regular break for the parent who does the caring.
                4. The caring parent's own health checks booked.

                ## Notes
                If either of them seems frightened, hurt or worn out, speak to the doctor or the local social services. If someone is in danger, call the emergency number.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Each parent has their own page of needs, and the one who does the caring has one fixed break a week."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Arrange time alone with each parent"
                - "Fill in a separate picture of needs for each of them"
                - "Set one regular break for the parent who does the caring"
                - "Ask when each of them last saw a doctor and a dentist"
            - name: Parent who says no to every offer
              description: |-
                ## Purpose
                No is often about fear: of strangers, of cost, of being moved out of a home they love. Find out which, and shrink the offer until it is small enough to accept. Adults are allowed to make choices you would not, which is hard to watch and still true.

                ## Milestones
                1. The real reason behind the no heard and written down.
                2. An offer half the size, with an end date.
                3. Someone else your parent listens to asked to raise it.
                4. A line agreed with the doctor for when safety comes first.

                ## Notes
                If you think your parent no longer understands the risks, or someone is harming or neglecting them, speak to their doctor or the local social services.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "The real reason for the refusal is written down, and your parent has clearly accepted or declined one smaller offer."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Ask what would be the worst thing about having help"
                - "Cut your offer in half and give it an end date"
                - "Ask a friend, doctor or faith leader your parent trusts to mention it"
                - "Wait two weeks before you raise it again"
            - name: Small children and an ageing parent at once
              description: |-
                ## Purpose
                School runs at one end, hospital letters at the other, and you in the middle. The way through is to stop doing everything twice: one calendar for both homes, jobs the children can share with their grandparent, and two evenings a week that belong to nobody else. Some weeks, good enough is the whole aim.

                ## Milestones
                1. Both sets of commitments on one calendar.
                2. Clashes for the next month found and moved.
                3. One regular thing your children and your parent do together.
                4. Two evenings a week kept free.

                ## Notes
                Tell the school, and your employer if you have one, that you also care for a parent. Many can bend more than you expect once they know.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Both homes have run on one calendar for a month, with two free evenings kept in most weeks."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Put both homes' commitments on one calendar"
                - "Cross out or move three things this month"
                - "Pick one thing your children can do with their grandparent"
                - "Tell the school that you also care for a parent"
            - name: Old hurts between you and your parent
              description: |-
                ## Purpose
                Not everyone grew up with a parent who was kind, and caring for one who was not can bring it all back. You can arrange good care without giving it yourself, and you can decide how much contact you have. Choosing a role you can live with protects both of you.

                ## Milestones
                1. An honest note, for your eyes only, of what you can and cannot do.
                2. A role chosen: hands-on, organiser from a distance or not involved.
                3. Someone safe to talk to, such as a friend or counsellor.
                4. The jobs you will not do passed to family, paid help or social services.

                ## Notes
                If contact is unsafe for you, you do not have to give the care yourself. Tell the doctor or social services that you cannot, so that help can come from elsewhere. Some countries can ask adult children to help with the cost, so get legal advice if anyone asks you to pay. If you are in danger or cannot cope, call a crisis line or the emergency number.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "You have chosen your role in writing, told the people who need to know and have someone to talk to."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Write down, just for you, what you are willing to do"
                - "Choose your role for the next three months"
                - "Tell one trusted person or a counsellor how you feel"
                - "Pass on the jobs you will not do"
            - name: Parent more at ease in another language
              description: |-
                ## Purpose
                Explaining pain in a second language is hard at any age, and harder when you are tired or unwell. Many health services can arrange an interpreter if they are asked in time. It also lets you be family in the room, not the translator.

                ## Milestones
                1. Your parent's language and dialect noted on their doctor's record.
                2. An interpreter asked for at the next appointment.
                3. The contact sheet and fridge list written in both languages.
                4. A local group or helper who speaks the language found.

                ## Notes
                Ask for a trained interpreter for anything important. Children should not have to translate health news.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The doctor's record shows your parent's language, and an interpreter has been asked for at the next appointment."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask the doctor's office to record the language your parent prefers"
                - "Ask how to book an interpreter for the next visit"
                - "Write the contact sheet in both languages"
                - "Look for a local group that speaks the language"
            - name: After one parent dies and the other is alone
              description: |-
                ## Purpose
                Grief and practical gaps arrive together: the one who cooked, paid the bills or drove is gone. In the first months your other parent often needs company more than advice, and a few quiet repairs to the week. Big decisions about the home can usually wait.

                ## Milestones
                1. A list of the jobs the parent who died used to do.
                2. The urgent ones covered by someone.
                3. A visit or call every day for the first weeks, shared out.
                4. Big decisions put off to a date later in the year.

                ## Notes
                You are grieving too. A doctor, a faith leader or a bereavement charity can help either of you. If your parent stops eating, cannot cope or talks of not wanting to live, get medical help straight away.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: event-completion
                success_criteria: "The jobs your late parent did are covered, and someone was in touch with the other every day of the first month."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "List the everyday jobs that have lost their owner"
                - "Share out calls and visits for the next four weeks"
                - "Learn one of the jobs together, such as a bill or a recipe"
                - "Write down the big decisions that can wait"
            - name: Helping when your own health is limited
              description: |-
                ## Purpose
                You can be ill, disabled or short of energy and still be the person who holds this together. Phone calls, lists, bookings and reminders can all be done from a chair or a bed. Keep those, and pass on the lifting and the stairs.

                ## Milestones
                1. A list of the jobs you can do even on a bad day.
                2. Every job that risks your own health passed on.
                3. A plan for the days you can do nothing at all.
                4. Your own doctor told that you care for someone.

                ## Notes
                You may be able to get support in your own right. Ask a carers' charity or the local authority what exists where you live.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Your jobs are ones you can do on a bad day, and someone else is named for all the rest."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Sort the jobs into fine on a bad day and not"
                - "Ask one person to take the heaviest job"
                - "Write a short plan for days you cannot help"
                - "Tell your own doctor that you are a carer"
            - name: Several helpers working from one plan
              description: |-
                ## Purpose
                Once a cleaner, a nurse, two relatives and a neighbour are all involved, things fall into the gaps between them. A short meeting and one page of who does what on which day lets each person do their part without ringing you. Your parent sits at the head of the table.

                ## Milestones
                1. Everyone who helps on one list with their days and jobs.
                2. A first meeting held, in person or by phone, with your parent there.
                3. One page that says who does what and who to ring first.
                4. A monthly check that the page is still true.

                ## Notes
                Share only what each helper needs to know. A gardener does not need the medicine list.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every regular helper has the same one-page plan, and it has been checked three months in a row."
                cadence: rolling
              tasks:
                - "List every regular helper with their days and jobs"
                - "Invite them all to a thirty-minute meeting with your parent"
                - "Write one page of who does what and share it"
                - "Check that the plan still matches what really happens @recurring(monthly:15)"
            - name: Simple numbers that show how things are going
              description: |-
                ## Purpose
                Feelings swing from week to week, and numbers swing less. Three or four counts, such as missed meals, unplanned calls, appointments kept and good days, show whether the plan is working. They are also hard to wave away when you ask for more support.

                ## Milestones
                1. Three or four things to count chosen with your parent.
                2. One line a week recorded.
                3. Three months compared side by side.
                4. One change made, or one request to a professional backed by the figures.

                ## Notes
                Start from the **Metrics log** template. Count things that matter to your parent, not only things that worry you.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Three months of weekly counts are on one page and have been used to make one decision."
                cadence: rolling
              tasks:
                - "Choose three or four things to count, with your parent"
                - "Make a page with one row for each week"
                - "Fill in the week's numbers @recurring(weekly:sat)"
                - "Compare after three months and decide on one change"
            - name: Signs that this plan is no longer enough
              description: |-
                ## Purpose
                There comes a point when better organising will not fix it. Falls, weight loss, unsafe cooking, getting lost, a carer who is not sleeping: decide now which of these mean it is time to ask for more. Drawing the line early, with your parent, is kinder than drawing it in a panic.

                ## Milestones
                1. Four or five clear signs written down and agreed with your parent.
                2. The office or person to contact for each.
                3. The options looked at calmly: more hours at home, sheltered housing, a care home.
                4. An official assessment asked for if any sign has already appeared.

                ## Notes
                The doctor or the local social services can tell you how to ask for an assessment. If your parent is in danger now, do not wait for a list. Call the emergency number.
              priority: high
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Four or five agreed signs are written down, each with who to contact, and your parent has had their say."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write down what would worry you enough to act"
                - "Ask your parent what they would want to happen then"
                - "Find out how to ask for an official care assessment"
                - "Share the list with one other person"
            - name: Passing on what you know to another family
              description: |-
                ## Purpose
                Somebody at work, on your street or in your faith group is at the start of this and has no idea where to begin. Half an hour of what you wish you had known can be worth more than any leaflet. It is also a good way to see how much you have learned.

                ## Milestones
                1. Your ten best tips on one page, with local phone numbers.
                2. One person offered it.
                3. One hour spent listening more than talking.
                4. The page left with a library, clinic or support group, if they want it.

                ## Notes
                Leave out your parent's private details. Share what you did, and send people to a professional for medical, money or legal questions.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "A one-page list of tips has been given to at least one other family."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write the ten things you wish you had known"
                - "Add the local phone numbers that really helped"
                - "Offer it to one person who is starting out"
                - "Ask a local group if they would like a copy"
---

# Ageing Parent Care Coordination

This area is for anyone who has noticed that a mother or father needs a bit more help, whether you live next door or three bus rides away. It begins with small, free steps (asking what matters, a one-page picture, regular calls, key numbers), then sets up the routines that keep food, post, appointments and family news running. After that come the skills of helping well, choices about paid help, meals and papers, dates worth preparing for, and plans for particular families: only children, two parents, a parent who says no. The last few are for when several people are involved.

What repeats is two calls a week, a Sunday look at the calendar, a weekly shop, a monthly sit-down with the post, a monthly family update and a fresh picture every three months. The Household chores, Meeting notes, Purchase decision, Weekly meal plan and Metrics log templates pair with the projects that name them. This plan helps you organise care. It does not replace a doctor, lawyer or social worker who knows your parent. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
