---
id: design-ux.usability-testing
name: Usability Testing
description: "Watch real people try your website, app, form or leaflet, see where they get stuck, and turn it into fixes: quick first tests, a steady monthly habit, honest findings and retests."
category: business
version: 1.0.0
tags: [design-ux, usability-testing, creative, team, researcher, user-testing, ux-research, moderated-testing, remote-testing]
author: Aurum Technology
starter_structure:
  templates:
    - operational-checklist
    - purchase-decision
    - feedback-themes
  pillars:
    - name: Design & UX
      emoji: "🖌️"
      description: "Shaping how things look, feel and work: user experience and interface design, research and testing, design systems, accessibility, content design, prototyping and design operations."
      pillarFrontmatter:
        review_cadence: monthly
      areas:
        - name: Usability Testing
          description: "Watching real people try to complete tasks with a design or product, moderated or remote, and turning what goes wrong into prioritised fixes."
          projects:
            - name: Fifteen minutes watching one person use your design
              description: |-
                ## Purpose
                You will learn more from watching one person use your website, app or form than from a week of meetings about it. Pick one thing people come to do, hand it over, and say nothing while they try. It needs no budget, no lab and no experience.

                ## Milestones
                1. One everyday task chosen, such as finding your opening hours or booking a place.
                2. One person who has not used it before watched from start to finish.
                3. Every pause, wrong turn and question written down as it happened.
                4. One thing to change picked before the day ends.

                ## Notes
                Choose someone who does not work on it and will not mind being honest. Remind them that you are testing the design, not them.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "One newcomer has been watched doing one task from start to finish, with written notes and one change chosen."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose one thing people most often come to do"
                - "Ask a friend, neighbour or colleague for fifteen minutes"
                - "Watch them try it without helping and write down where they pause"
                - "Pick one thing to change today"
            - name: Three questions the usability test must answer
              description: |-
                ## Purpose
                Testing everything at once teaches you very little. Write down the two or three things you really need to know, such as why people give up at the payment step. Those questions decide who you test with, what you ask them to do and when you can stop.

                ## Milestones
                1. A list of everything you wonder about, written without editing.
                2. Three questions chosen because the answer would change what you do next.
                3. Each question worded so that watching someone could answer it.
                4. The three questions agreed with anyone who has to act on the results.

                ## Notes
                Questions about liking are better asked in an interview or a survey. A test shows what people can do and where they get stuck.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Three written questions can each be answered by watching someone use the design, and the answer to each would change a decision."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down everything you are unsure about in ten minutes"
                - "Cross out questions whose answer would not change your plans"
                - "Reword the last three so that watching someone could answer them"
                - "Show the list to whoever will have to act on the results"
            - name: Test tasks that do not give the answer away
              description: |-
                ## Purpose
                The wording of a task can quietly solve it. "Click Register to join the library" tests reading, while "You have just moved here and want to borrow a book" tests the design. Short, believable situations that avoid the words on the screen show you what people would really do.

                ## Milestones
                1. Four or five tasks drawn from things people really come to do.
                2. Each task written as a short situation with a reason behind it.
                3. No word in a task that also appears on the button or menu it leads to.
                4. A clear finish line for each, so you know whether someone got there.

                ## Notes
                Put an easy task first so people can settle in, and the most important one second, before they get tired.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Four or five written tasks describe real situations, use none of the words on the screen, and each has a clear finish line."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List the five most common reasons people use your product"
                - "Write each one as a two-sentence situation"
                - "Check every task against the screen and swap any matching words"
                - "Write what success looks like beside each task"
            - name: One-page usability test plan
              description: |-
                ## Purpose
                Half an hour of planning saves a wasted afternoon. One page is enough for most tests: the three questions, the people, the tasks, the device, the place and the date. It lets someone else spot a gap before you have used up your first tester.

                ## Milestones
                1. The questions, tasks, people, device, place and date on one page.
                2. The version being tested named, with a note not to change it halfway.
                3. A role for each person involved, including who takes notes.
                4. The plan read by one person who was not involved in writing it.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page plan names the questions, tasks, people, device, version, place and date, and someone else has read it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Copy your questions and tasks onto one page"
                - "Add who you will watch, where, when and on which device"
                - "Write down which version you are testing and freeze it for the day"
                - "Ask someone to read the plan and tell you what is missing"
            - name: Opening words that put testers at ease
              description: |-
                ## Purpose
                Nervous people try harder than they would at home and blame themselves when something fails. Say the same few friendly sentences at the start of every session. The most important one is that you are testing the design and not the person. It gets you honest behaviour from the first task.

                ## Milestones
                1. A half-page script covering who you are, what will happen and how long it takes.
                2. A clear line saying that there are no wrong answers and that they can stop at any time.
                3. A request to say what they are thinking, with a quick example.
                4. The script read aloud to a friend and shortened where it dragged.

                ## Notes
                If you made the design yourself, say early on that problems are exactly what you hope to hear about and that you will not be offended.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A half-page opening script has been read aloud to one person and takes under two minutes."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write who you are, what will happen and how long it will take"
                - "Add the line that you are testing the design and not them"
                - "Read it to a friend and cut anything that sounds stiff"
                - "Print it or keep it open on your phone for every session"
            - name: Recording permission in plain words
              description: |-
                ## Purpose
                A recording holds a person's face, voice and sometimes their account details. They should know what you will do with it before you press the button. Say in a few honest lines what is recorded, who will see it, how long you keep it and how to change their mind.

                ## Milestones
                1. A permission note of under a page, written in plain language.
                2. Separate yes or no choices for taking part, being recorded and sharing clips.
                3. A way to say no to recording and still take part.
                4. The signed or spoken yes stored apart from the recording itself.

                ## Notes
                Privacy rules differ between countries and organisations. Ask your data protection lead, university or adviser what your note must include.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A plain-language permission note with separate choices for taking part, recording and sharing is ready and has been checked against the privacy rules that apply to you."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write what you record, why, who sees it and when it is deleted"
                - "Add separate tick boxes for taking part, recording and sharing clips"
                - "Ask someone outside your team to read the note and explain it back"
                - "Check the note with whoever is responsible for privacy where you work or study"
                - "Compare the permission note with what you really do with recordings @recurring(yearly)"
            - name: Practice test session with a friend
              description: |-
                ## Purpose
                First sessions always test the test. A run-through with a friend shows which task is confusing, which link is broken and how long it really takes. The people you invite later then do not spend their time on your mistakes.

                ## Milestones
                1. One full run-through completed on the real device with the real script.
                2. The time for each task written down.
                3. Unclear tasks reworded and broken links or logins fixed.
                4. A decision on which task to drop if a session runs late.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "One full practice session has been run on the real device, and every unclear task and broken link it revealed has been fixed."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask a friend to be the practice tester for half an hour"
                - "Run the whole session exactly as planned, including the opening words"
                - "Write down the time each task took"
                - "Fix the wording and the links before the first real session"
            - name: Notes that separate seeing from guessing
              description: |-
                ## Purpose
                Memory rewrites a session within hours, usually to agree with what you already believed. Use a simple sheet with two kinds of note: what the person did or said, and what you think it means. It keeps the evidence clean, so other people can draw their own conclusions.

                ## Milestones
                1. A note sheet with columns for task, what happened, exact words and your guess.
                2. A simple mark for each task: finished, finished with trouble or gave up.
                3. Notes from one session tidied within an hour of it ending.
                4. A second person able to follow the notes without asking you.

                ## Notes
                Watch hands and faces as well as listening. Scrolling up and down, a long pause or a sigh often comes before the words do.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Notes from one session use separate columns for what happened and what you think, and a second person can follow them unaided."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Draw four columns for task, what happened, exact words and my guess"
                - "Fill the sheet in during your next session"
                - "Tidy the notes within an hour while you still remember"
                - "Ask a colleague to tell you what happened using only the sheet"
            - name: First test round with five people
              description: |-
                ## Purpose
                Five short sessions are a common and sensible place to start, because the same problems begin to repeat after a handful of people. Book them close together, with gaps to breathe and write. You get a first real picture of where your design lets people down.

                ## Milestones
                1. Five people booked who resemble the people you serve, with one spare.
                2. Each session run with the same tasks and the same opening words.
                3. Notes and a result for every task from all five people.
                4. A short list, written the same day, of the problems seen more than once.

                ## Notes
                Colleagues and relatives know too much. Friends of friends, customers, members or people from a local group are better, and a small thank-you is fair. Give it to everyone, even somebody who stops early.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Five people outside the project have each tried the same tasks, and the problems seen more than once are listed."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Write one sentence describing the people you need"
                - "Ask customers, members or friends of friends for five volunteers and a spare"
                - "Book sessions with a thirty-minute gap between them"
                - "List the repeated problems on the same day as the last session"
            - name: Usability problems sorted by how much they hurt
              description: |-
                ## Purpose
                First rounds can turn up thirty problems, and a list of thirty gets ignored. Judge each one by how badly it stopped people, how many it touched and how often they would meet it. That puts the three or four that matter at the top.

                ## Milestones
                1. Every problem written as one line with the task it happened in.
                2. A simple rating agreed, such as blocks people, slows people or annoys people.
                3. The number of people affected written beside each problem.
                4. The top of the list agreed with whoever will fix it.

                ## Notes
                Rate the problem before you discuss the cure. A hard fix does not make the problem smaller.
              priority: high
              deadlineOffsetDays: 35
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Every problem from the first round has a rating and a count of people affected, and the top four are agreed with whoever will fix them."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write each problem on its own line or sticky note"
                - "Mark each as blocks, slows or annoys"
                - "Add how many people ran into it"
                - "Agree the top four with the person who can change the design"
            - name: First three fixes, made and checked again
              description: |-
                ## Purpose
                Testing only pays when something changes. Choose three problems you can fix within a fortnight, and make the smallest change that could work. Then watch two or three new people try it. Everyone involved can see that the effort is worth repeating.

                ## Milestones
                1. Three fixes chosen that can be made within two weeks.
                2. The smallest sensible change made for each.
                3. Two or three new people watched doing the same tasks.
                4. A before and after note for each fix, including any that did not work.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Three problems have been changed and tried again by at least two new people, with the result written down for each."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Pick three problems from the top of the list that you can fix soon"
                - "Write the smallest change that might solve each one"
                - "Make the changes and note the date"
                - "Watch two new people try the same tasks"
            - name: Monthly usability testing morning
              description: |-
                ## Purpose
                Small and regular beats large and rare. Bring in three people on the same morning every month, and show them whatever is ready. You find problems while they are still cheap to fix, and nobody has to argue for a study each time.

                ## Milestones
                1. One fixed morning a month in the calendar of everyone who needs to be there.
                2. Three people booked for each one at least a week ahead.
                3. A running list of what to test next, so there is always something ready.
                4. Four mornings held, each ending with a short list of changes.

                ## Notes
                If a morning is too much, two people over lunch still counts. Skipping a month is what ends the habit.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Four monthly testing mornings have been held, each with at least two people and a written list of changes."
                cadence: rolling
              tasks:
                - "Choose a morning that suits the team and book it for the next four months"
                - "Start a list of pages, screens or ideas waiting to be tested"
                - "Book next month's three people and pick what they will try @recurring(monthly:8)"
                - "End each morning by agreeing what will change"
            - name: Fix list with a name beside every problem
              description: |-
                ## Purpose
                Reports get filed, while lists with names get done. Keep every open problem in one place with an owner, a date and the evidence behind it. The work that came out of testing is then still visible three weeks later, when the excitement has gone.

                ## Milestones
                1. One list holding every open problem from all rounds.
                2. An owner and a target date beside each of the serious ones.
                3. A link from each problem to the note or clip that shows it.
                4. Closed problems kept, with the date and what was changed.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every serious problem on the list has an owner and a date, and nothing serious has gone a month without an update."
                cadence: rolling
              tasks:
                - "Move the problems from your last round into one shared list"
                - "Ask the right person to own each serious one"
                - "Go through the open problems with their owners @recurring(weekly:tue)"
                - "Mark finished ones with the date and what changed"
            - name: Retest habit for serious fixes
              description: |-
                ## Purpose
                Fixes that look right to the person who made them can fail the next stranger who meets them. They can also move the trouble one step along. Try each serious fix on two or three people before you call it done. It is quick, and many teams skip it.

                ## Milestones
                1. A rule that a serious problem closes only after a retest.
                2. Retests added to the next testing morning as a five-minute task.
                3. The same task wording used before and after.
                4. A record of fixes that failed the first time and what was tried next.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every serious problem closed in the last three months has a dated retest with at least two people."
                cadence: rolling
              tasks:
                - "Write the retest rule at the top of your fix list"
                - "Find three fixes that were closed without a second look"
                - "Put waiting retests into the next round of sessions @recurring(monthly:5)"
                - "Note what you tried next when a fix did not work"
            - name: Watching sessions with colleagues
              description: |-
                ## Purpose
                One hour of watching a stranger struggle changes minds faster than any slide. Invite developers, writers, managers or volunteers to sit in silently, with a job to do while they watch. Testing stops being one person's opinion and becomes something the whole group has seen.

                ## Milestones
                1. Three simple rules for observers: stay silent, write down what you see, save ideas for the end.
                2. No more than two observers in the room, with others following by video if the tester agrees.
                3. Each observer naming the three biggest problems straight after the session.
                4. Every person who can change the design having watched at least one session this quarter.

                ## Notes
                Always tell the tester who is watching and why, and let them say no.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every person who can change the design has watched at least one session in the last three months and written down three problems."
                cadence: rolling
              tasks:
                - "List the people whose decisions affect the design"
                - "Write the three rules for observers on a card"
                - "Invite two people who have not watched before @recurring(monthly:12)"
                - "Compare everyone's top three problems straight after each session"
            - name: Checklist for every test session day
              description: |-
                ## Purpose
                Sessions fail for dull reasons: a flat battery, a password nobody has, a private message popping up halfway through. Run the same short list before each tester arrives. It keeps their time for the design, and lets someone else run the day when you are ill.

                ## Milestones
                1. A checklist covering the device, the version, the login, the script, the permission note and the recording.
                2. Test accounts and sample data ready, so nobody has to type real details.
                3. A step for clearing the last person's data before the next one starts.
                4. The checklist completed for every session in one round.

                ## Notes
                Start from the **Operational checklist** template.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "A checklist has been completed and dated for every session in the latest round, with no session lost to a set-up problem."
                cadence: rolling
              tasks:
                - "Write down everything that had to be ready for your last session"
                - "Create a test account so that nobody types real personal details"
                - "Turn off pop-up messages and clear the previous person's data before each session"
                - "Check logins, links and devices still work for the next round @recurring(monthly:2)"
            - name: Recording storage and deletion routine
              description: |-
                ## Purpose
                Old recordings of people's faces and voices are a risk that grows quietly in shared folders. Keep them in one safe place, with a short list of who can open it and a date for deleting each file. You made a promise when you asked for permission, and this is how you keep it.

                ## Milestones
                1. One protected folder for recordings, with a named owner and a short access list.
                2. Files named by a code and not by the person's name.
                3. A deletion date written beside every recording.
                4. The first round of deletions done and noted.

                ## Notes
                Match the time you keep files to what your permission note says. If someone changes their mind, find and delete their material promptly.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every recording sits in one protected folder with a deletion date, and none is past that date."
                cadence: rolling
              tasks:
                - "Find every recording on phones, laptops and shared drives"
                - "Move them to one protected folder and rename them by code"
                - "Write the deletion date beside each file"
                - "Delete recordings that have reached their date and log it @recurring(monthly:27)"
            - name: Short clips that make the point
              description: |-
                ## Purpose
                Few people read a ten-page report, but nearly everyone will watch forty seconds of a real person failing to find the button. Keep a small set of clips, each showing one problem. Used only with the person's permission, they keep the evidence alive when a decision comes round again.

                ## Milestones
                1. Only recordings with permission for sharing used.
                2. Three clips of under a minute, each showing one problem.
                3. A one-line caption for each, saying what the person was trying to do.
                4. Names, faces or private details hidden where they are not needed.

                ## Notes
                Choose clips that show the design failing, never ones that make a person look foolish.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "At least three captioned clips under a minute long are stored with proof of permission and have been shown in a decision meeting."
                cadence: rolling
              tasks:
                - "List the recordings where the person agreed to sharing"
                - "Cut one clip that shows your most serious problem"
                - "Write a caption with the task and what went wrong"
                - "Add one new clip and retire one that has been fixed @recurring(quarterly)"
            - name: Quarterly look at what testing changed
              description: |-
                ## Purpose
                Regular testing has to earn its place beside everything else you could be doing. Each quarter, count how many problems were found, fixed and proved fixed. Note what got better for the people you serve. It shows whether the habit is working or has become a ritual.

                ## Milestones
                1. Problems found, fixed and retested counted for the quarter.
                2. One result written down that matters outside the team, such as fewer calls or more finished bookings.
                3. One thing about the way you test chosen to change next quarter.
                4. A half-page summary shared with the people who give the time or money.
              priority: low
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "Two quarterly summaries show how many problems were found, fixed and retested, with one change made to the way you test."
                cadence: rolling
              tasks:
                - "Count the problems found and fixed since you started"
                - "Ask whoever answers customers what people complain about less"
                - "Write the half-page summary and share it @recurring(quarterly)"
                - "Choose one change to how you run sessions"
            - name: Staying quiet while someone struggles
              description: |-
                ## Purpose
                Silence is the hardest skill in testing. The urge to help arrives at exactly the moment the design is showing its weakest point. One small hint then wipes out what you came to learn. Practising on tasks that do not matter makes the pause feel normal.

                ## Milestones
                1. A count of how often you spoke during one session.
                2. A personal rule for how long to wait before saying anything.
                3. Three practice sessions with less talking each time.
                4. A clear point, agreed in advance, at which you do step in.

                ## Notes
                Stepping in is right when someone is upset, stuck for good or about to do something that cannot be undone.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: habit
                success_criteria: "In the third practice session you spoke less than in the first, and waited at least ten seconds before answering any question."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Watch a friend use something unfamiliar and count how often you want to help"
                - "Choose how many seconds you will wait before speaking"
                - "Ask an observer to tally your interruptions in the next session"
                - "Write down what you learned from one pause you managed to keep"
            - name: Neutral replies for a stuck tester
              description: |-
                ## Purpose
                People will ask you what to do next, and both yes and no give the game away. Have a handful of neutral replies ready, such as "What would you do if I were not here?" or "What are you looking for?" They keep the session honest without making you seem rude.

                ## Milestones
                1. Six neutral replies written on a card.
                2. Leading questions from an earlier session spotted and reworded.
                3. The card used in two real sessions.
                4. An observer's view on whether any question pushed the person one way.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Six neutral replies were used in two sessions, and an observer found no question that gave away the answer."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write down the questions testers asked you last time"
                - "Prepare a neutral reply for each one"
                - "Practise them aloud with a friend who keeps asking for help"
                - "Ask an observer to note any question that hinted at the answer"
            - name: Thinking aloud, shown and practised
              description: |-
                ## Purpose
                Asking people to say what they are thinking is simple to request and odd to do. Show them what you mean first, with something unrelated such as finding a setting on your own phone. A gentle prompt will keep it going when they fall silent.

                ## Milestones
                1. A one-minute demonstration ready, using something other than the design being tested.
                2. Two gentle prompts for when someone stops talking.
                3. A plan for people who cannot, or would rather not, talk while working.
                4. Notes from one session that include at least five of the person's own phrases.

                ## Notes
                Talking slows people down, so do not time tasks in the same session.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One session used a short demonstration and produced notes with at least five of the person's own phrases."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Practise talking aloud yourself while changing a phone setting"
                - "Show the demonstration to one person and ask whether it made sense"
                - "Write two prompts to use when someone goes quiet"
                - "Offer to look back over the recording with anyone who prefers to work in silence"
            - name: One-off or pattern in a small group
              description: |-
                ## Purpose
                With five people, one dramatic failure is easy to mistake for a trend, and three quiet hesitations are easy to miss. A small round can tell you what goes wrong and why. It cannot tell you how many people in a hundred will hit the same problem. Knowing the difference keeps your claims honest.

                ## Milestones
                1. A short note in your own words on what a small round can and cannot show.
                2. Every finding from one round marked as seen once, twice or by most people.
                3. Percentages removed from any small-round report.
                4. One serious single case followed up with a few more people.

                ## Notes
                A problem seen once can still matter. If it could cost someone money or safety, act on it.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Every finding in one round is labelled with the number of people who hit it, and no percentage appears in the report."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Read one introduction to testing with small groups"
                - "Count how many people hit each problem in your last round"
                - "Replace every percentage with a plain count such as three of five"
                - "Plan a follow-up for one serious problem that was seen only once"
            - name: Writing a finding people act on
              description: |-
                ## Purpose
                "The menu is confusing" gives nobody anything to do on Monday. A useful finding says what the person was trying to do, what happened and what it cost them. It points to the evidence, and it leaves room for the team to choose the cure.

                ## Milestones
                1. A four-line pattern agreed: the task, what happened, the effect and the evidence.
                2. Five findings rewritten to that pattern.
                3. Suggested fixes kept separate and marked as ideas.
                4. A person who builds or edits the design able to start work from the text alone.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: artifact
                success_criteria: "Five findings follow the same four-line pattern, and the person who makes the changes could start on each without asking a question."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Pick your vaguest finding and write what the person was trying to do"
                - "Add what happened, what it cost them and where the evidence is"
                - "Ask the agent to tidy five findings into the same pattern, then check each against your notes"
                - "Give the set to whoever makes the changes and ask what is still unclear"
            - name: Live conversation or unguided test
              description: |-
                ## Purpose
                Some tests need you there to ask why, and others work better when people do them alone, at home, when it suits them. Choose by what you need to learn, the risk of confusion and the time you have. Otherwise you may end up with a pile of silent recordings nobody can explain.

                ## Milestones
                1. The question to be answered matched to guided or unguided testing.
                2. The costs of each in your own time, tools and thank-yous compared.
                3. A trial of the chosen method with one person.
                4. The choice and the reason written in the test plan.

                ## Notes
                Guided sessions suit early ideas and complicated tasks. Unguided ones suit short, clear tasks where you want more people.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "The test plan names guided or unguided testing with the reason, and one person has tried the chosen method."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write down whether you need to know what happens or why it happens"
                - "List what could confuse someone working alone"
                - "Try the task unguided with one friend and see what you cannot explain"
                - "Record the choice in your test plan"
            - name: Testing tool, video call or pen and paper
              description: |-
                ## Purpose
                Paid testing platforms are useful when you run many studies and wasteful when you run two a year. A video call with screen sharing, a phone propped over a table or a notebook will carry most small teams a long way. Write down what you truly need before you compare subscriptions.

                ## Milestones
                1. A list of must-haves, such as recording, permission forms, phone screens or captions.
                2. The free option tried in one real session.
                3. Two paid tools compared on the same list, including where they store recordings.
                4. A decision recorded, with the date you will look at it again.

                ## Notes
                Start from the **Purchase decision** template. Check who owns the recordings and whether you can delete them.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A recorded decision compares the free option with two paid tools against one list of must-haves, after a real session on the free option."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write your must-have list from your last round of sessions"
                - "Run one session with a video call or a notebook and note what was missing"
                - "Try two paid tools on their free trial with the same task"
                - "Look at how often the tool was used before it renews @recurring(yearly)"
            - name: Sketch, clickable mock-up or finished product
              description: |-
                ## Purpose
                The rougher the design, the more freely people criticise it and the less it costs to change. Paper is enough to learn whether an idea makes sense. A clickable mock-up shows whether people can find their way through. Save the real thing for details, and you will throw less polished work away.

                ## Milestones
                1. The current question matched to the roughest version that could answer it.
                2. A version prepared with just the screens or pages the tasks need.
                3. A note of what will not work, so you can say so without embarrassment.
                4. Feedback gathered before anything is built in full.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A rough version built in less than a day was tried by at least three people before the full version was started."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write the question you want this round to answer"
                - "Draw the screens on paper and try them on one person"
                - "Prepare only the screens the tasks need"
                - "Tell testers which parts are not finished before they start"
            - name: How many testers is enough
              description: |-
                ## Purpose
                Somebody will ask why you only spoke to five people, and a calm answer helps. The right number depends on how different your users are and how serious a missed problem would be. It also depends on whether you plan to test again. Treat it as a decision to write down, not a magic figure.

                ## Milestones
                1. Your distinct groups of users listed, such as new and returning, or staff and public.
                2. A number chosen for each group, with the reason.
                3. A plan to repeat with new people after fixing, instead of one big round.
                4. A two-sentence answer ready for anyone who doubts the number.

                ## Notes
                Counting how often something happens across a whole population needs a different method and many more people. Ask a researcher or a statistician before you make that kind of claim.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "The test plan states how many people from each user group will be watched, why, and when the next round is."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List the groups of users who behave differently from each other"
                - "Choose how many people from each group you can watch this month"
                - "Decide whether two small rounds would teach you more than one large one"
                - "Write your two-sentence answer for doubters"
            - name: Fair comparison of two design versions
              description: |-
                ## Purpose
                When a team is split between two designs, the loudest voice usually wins. Show both to the same kind of people, with the same tasks. Let half of them see each version first. You then have behaviour to discuss instead of taste.

                ## Milestones
                1. Two versions with only the disputed difference between them.
                2. The order swapped, so that half the people see each version first.
                3. Notes on where people stumbled in each, not only on which they preferred.
                4. A decision recorded, even if it is that neither version worked.

                ## Notes
                A handful of people cannot prove that one version is better by a few per cent. Look for clear trouble in one of them.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "At least six people tried both versions in swapped order, and the decision refers to what they did and not only to what they liked."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Write down exactly what the two versions disagree about"
                - "Prepare both so that everything else is the same"
                - "Swap the order for every second person"
                - "Record the decision with the three strongest observations"
            - name: Remote sessions that survive a weak connection
              description: |-
                ## Purpose
                Not everyone has a fast line, a new laptop or a quiet room. The people who do not are often the ones a design fails. Plan for low data use, a phone option and a fallback by ordinary call, and they can take part too.

                ## Milestones
                1. Instructions for joining written in five short steps and tried by someone unused to video calls.
                2. A way to take part on a phone with the camera off.
                3. A fallback ready, such as an ordinary phone call with the pages sent in advance.
                4. A five-minute connection check offered before the day.

                ## Notes
                Ask people to close private messages and tabs before they share a screen, and stop the recording if something personal appears.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One remote session has been completed with a person on a phone or a weak connection, using the written joining steps."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write the joining steps in plain words with one picture"
                - "Try them on someone who rarely makes video calls"
                - "Prepare the fallback for when the picture freezes"
                - "Offer each person a five-minute check the day before"
            - name: Design problems you choose to live with
              description: |-
                ## Purpose
                You will never fix everything, and pretending otherwise makes the list meaningless. Decide openly which problems stay, for reasons such as cost, rarity or a rebuild already planned. It stops the same argument coming back every month, and shows that the rest are being taken seriously.

                ## Milestones
                1. Every open problem older than three months looked at again.
                2. A reason and a name beside each one that will not be fixed.
                3. A workaround or help text added where people will still meet the problem.
                4. A date for looking at the decision again.

                ## Notes
                Do not park anything that shuts people out, risks their money or puts them in danger.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Each open problem older than three months is either scheduled or marked as accepted, with a reason, a name and a review date."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Pull out every problem that has been open for more than three months"
                - "Write the honest reason each one has not been fixed"
                - "Agree with the owner which ones stay and what help to offer instead"
                - "Look again at the accepted problems @recurring(yearly)"
            - name: Notes sorted into themes as a group
              description: |-
                ## Purpose
                Thirty pages of notes hide their message until somebody spreads them out. Put each observation on its own card, then group the cards with two or three people who watched the sessions. You find patterns you would miss alone, and the group believes the result.

                ## Milestones
                1. Each observation on its own card, with a code for the person it came from.
                2. Cards grouped by what they have in common, and each group named afterwards.
                3. The number of people behind each group counted.
                4. Three or four themes written up in a sentence each.

                ## Notes
                Start from the **Feedback themes** template if you work on screen. Group first and name second, or you will only find what you expected.
              priority: medium
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "Observations from one round are grouped into named themes, each with the number of people behind it."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Copy each observation onto its own card or sticky note"
                - "Invite two people who watched the sessions to sort them with you"
                - "Group the cards in silence first, then name each group"
                - "Count how many different people stand behind each theme"
            - name: Testing before a launch while there is time
              description: |-
                ## Purpose
                Testing the week before a launch only tells you what you will be apologising for. Count back from the date and leave room for sessions, fixes and a second look. That is the difference between finding a problem and solving it.

                ## Milestones
                1. The launch date written down, with several weeks before it for testing and fixing.
                2. The three tasks that must work on day one agreed.
                3. A round held early enough to change the design, followed by a retest.
                4. A short list of known problems and help text ready for launch day.

                ## Notes
                If the date cannot move and something serious is found, offer the choice plainly: delay, remove the feature or launch with clear help.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The three tasks that must work on day one were tested and retested before launch, and any remaining problem has an owner and help text."
                cadence: phased
                effort_hours_estimate: "12"
              tasks:
                - "Write the launch date and count back to set the testing week"
                - "Agree the three tasks that must work on day one"
                - "Book testers before the design is finished"
                - "Hold the retest and list what is still open"
            - name: Coffee shop or library testing afternoon
              description: |-
                ## Purpose
                Short tests in a public place are quick, cheap and a good cure for talking only to people like yourself. You need permission from the venue, a friendly sign and a ten-minute limit. One afternoon can give you six or eight honest reactions to a simple task.

                ## Milestones
                1. Permission from the venue in writing, including whether you may record.
                2. One or two tasks short enough for ten minutes.
                3. A friendly opening line and a small thank-you ready.
                4. Six people watched and the notes written up the same evening.

                ## Notes
                Go in pairs, keep to busy and open spaces, and take no for an answer the first time. Leave children out unless a parent is there and agrees.
              priority: medium
              deadlineOffsetDays: 45
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Six people tried a ten-minute task in a public place with the venue's permission, and the notes were written up the same day."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Ask a coffee shop, library or community centre for permission and a quiet table"
                - "Cut your tasks down to ten minutes"
                - "Practise the opening line with the person who is going with you"
                - "Write up the notes before you go to bed"
            - name: Thirty-minute results session with the people who decide
              description: |-
                ## Purpose
                Findings die in long documents. Take half an hour with the few people who can say yes. Show two short clips and the four worst problems, and ask clearly for decisions. It gets more done than a report sent to forty inboxes.

                ## Milestones
                1. The four most serious problems chosen, with evidence for each.
                2. One thing that worked well shown first.
                3. A decision, an owner and a date agreed for every problem discussed.
                4. A one-page summary sent the same day.

                ## Notes
                Let people suggest their own fixes. They will defend a change they thought of.
              priority: medium
              deadlineOffsetDays: 45
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "A session of thirty minutes or less ended with an owner and a date for each of the four problems shown."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Choose the four problems and the two clips that show them best"
                - "Invite only the people who can approve or make the changes"
                - "Write the decision you need beside each problem before you walk in"
                - "Send the one-page summary with names and dates the same day"
            - name: Test, fix and test again in one week
              description: |-
                ## Purpose
                Sometimes the answer is needed by Friday. Watch two people in the morning, change the obvious problem in the afternoon and try the new version the next day. You can make several improvements in one week, as long as the person who can change things is in the room.

                ## Milestones
                1. A week blocked for one maker, one session leader and one decision maker.
                2. Two people booked on each of three days.
                3. A dated note of every change made between sessions.
                4. The final version tried by two people without a serious problem.

                ## Notes
                Change something after one failure only when the cause is obvious. If you are arguing about why, watch another person first.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Within one week, at least six people were watched, at least two versions were tried and each change between them is dated."
                cadence: one-shot
                effort_hours_estimate: "20"
              tasks:
                - "Choose one small part of the design that could improve in a week"
                - "Block the same week for everyone who must agree to changes"
                - "Book two people for each of three days"
                - "Keep a dated log of every change"
            - name: First-click test on one important page
              description: |-
                ## Purpose
                Where people click first says a lot about whether they will get there at all. Show one page, give one task and note the first place each person would press. It takes two minutes a head and works on paper, so you can test a homepage, a menu or a poster.

                ## Milestones
                1. One page and two tasks chosen.
                2. At least ten people asked where they would press first, on paper or on screen.
                3. The first choices marked on one copy of the page.
                4. Labels or layout changed where the marks are scattered.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "The first choices of at least ten people are marked on one copy of the page, and one label or position was changed because of them."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Print the page or open it as a picture"
                - "Ask people where they would press to do the task and mark the spot"
                - "Look for tasks where the marks are scattered"
                - "Change one label or position and ask five new people"
            - name: Small business website on a customer's phone
              description: |-
                ## Purpose
                Many visitors to a café, salon, workshop or clinic site want one of four things. They want to know when you are open, where you are, what it costs and how to book. Watch three customers look for them on their own phones, perhaps while they wait. It is an hour well spent.

                ## Milestones
                1. Three customers watched on their own phones, with their permission.
                2. Wrong turns noted while they looked for hours, address, price and booking.
                3. Old prices, dead links and wrong opening hours corrected the same week.
                4. Phone number, map and booking link that work with one tap.

                ## Notes
                Do not ask for their opinion of the colours. Ask them to find tomorrow's opening hours.
              priority: medium
              deadlineOffsetDays: 30
              frontmatter:
                mode: research
                output_kind: deliverable
                success_criteria: "Three customers found the hours, address, price and booking link on their own phones after your changes."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Look up your own site on someone else's phone, signed out"
                - "Ask three customers to find tomorrow's opening hours and how to book"
                - "Fix wrong hours, old prices and dead links first"
                - "Open the site on a phone and try the hours, prices and booking link @recurring(monthly:16)"
            - name: Student or portfolio study done honestly
              description: |-
                ## Purpose
                An honest small study impresses a tutor or an employer more than a grand one with invented numbers. Take one real problem and four or five real people. Explain clearly what you found, what you changed and what you would do differently. That is plenty for coursework or a portfolio.

                ## Milestones
                1. A real product or service chosen that you can change or suggest changes to.
                2. Your school or university's rules on research with people checked.
                3. Four or five sessions held, with permission notes signed.
                4. A two-page write-up with the problem, the evidence, the change and the limits.

                ## Notes
                Never invent testers or quotes. Say how many people you watched and what kind of users they were, without names.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A two-page write-up describes sessions with at least four real people, the change made and the limits of the study."
                cadence: phased
                effort_hours_estimate: "15"
              tasks:
                - "Ask your tutor whether you need ethical approval before you start"
                - "Choose a local club, shop or app with a problem you can see"
                - "Ask the owner whether you may test it and share the results"
                - "Write up what you would do differently next time"
            - name: Sessions that disabled people can take part in
              description: |-
                ## Purpose
                Rounds with no disabled people in them miss problems that matter to a good part of your audience. Ask everyone what they need, allow more time and offer remote or home sessions. Let people use their own set-up. It makes room in an ordinary round, not only in a special one.

                ## Milestones
                1. A question about access needs in every invitation.
                2. A venue or call set-up checked for step-free access, captions, breaks and quiet.
                3. At least one disabled person included in each of two rounds.
                4. Their problems rated with everyone else's and not put in a separate list.

                ## Notes
                People know their own needs best, so ask and do not guess. Detailed checks with screen readers and other assistive technology deserve their own project.
              priority: medium
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "Two rounds in a row included at least one disabled person, with the adjustments they asked for in place."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Add a line to your invitation asking what would help someone take part"
                - "Check the venue or video call for step-free access, captions and break times"
                - "Contact a local disability organisation and offer a fair thank-you for people's time"
                - "Ask recent disabled testers what would make the sessions easier @recurring(quarterly)"
            - name: Testing with children and a parent present
              description: |-
                ## Purpose
                Children are wonderfully direct, tire quickly and want to please adults. Sessions need to be short, playful and safe. Before any question about the design come a parent or guardian's written consent and the child's own yes. Another trusted adult stays in sight throughout.

                ## Milestones
                1. Written consent from a parent or guardian, and a simple yes from the child.
                2. A parent, guardian or teacher in the room for the whole session.
                3. Sessions kept short, with a break and permission to stop at any time.
                4. No full names, school names or faces kept unless there is a clear need and consent for it.

                ## Notes
                Follow the child protection rules where you live and those of any school or club involved. Never be alone with a child you are testing with, in person or online. If a child says something that worries you, tell the person responsible for child protection the same day.
              priority: high
              frontmatter:
                mode: service
                output_kind: event-completion
                success_criteria: "Every child's session had written consent from a parent or guardian, another trusted adult present throughout and a record of what data was kept and for how long."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Read the child protection policy of the school, club or organisation involved"
                - "Write a one-page note for parents and two sentences for the child"
                - "Turn each task into something that feels like play and takes five minutes"
                - "Ask the child at the start and halfway through whether they want to carry on"
            - name: Older testers and people new to screens
              description: |-
                ## Purpose
                Small text, hidden gestures and error messages full of jargon hit some people first, and they often blame themselves. Test with people who came to screens late, at their pace and on the device they own. The problems you find slow everybody down.

                ## Milestones
                1. Four people watched who describe themselves as not confident with technology.
                2. Sessions held somewhere familiar, with time for a chat and a drink.
                3. Words, gestures and text sizes that caused trouble listed.
                4. One change made that helped them and got in nobody's way.

                ## Notes
                Age is not the point, confidence is. Many older people are expert users, so ask about experience and never assume.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Four people who are not confident with technology were watched on their own devices, and one change they prompted has been made."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Ask a community centre, library class or relative to introduce you to people"
                - "Allow twice the time you normally plan"
                - "Write down every word on the screen that had to be explained"
                - "Lend a hand at a community or library computer session and listen @recurring(monthly:22)"
            - name: Leaflet, label or instruction sheet test
              description: |-
                ## Purpose
                Paper can be tested as easily as a screen. Hand someone the leaflet, the washing label, the recipe card or the assembly sheet and ask them to use it. Within minutes you will see which step is missing and which word means nothing to them.

                ## Milestones
                1. One printed item and two realistic tasks chosen.
                2. Three people watched using it, without explanations from you.
                3. Each place marked where they reread, skipped or guessed.
                4. A corrected version tried by two new people.

                ## Notes
                For medicines, food allergies, machinery or anything with a safety risk, have the wording checked by a qualified person as well. A test does not replace that.
              priority: medium
              frontmatter:
                mode: research
                output_kind: deliverable
                success_criteria: "Two new people used the corrected version without help after three earlier testers had shown where it failed."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Choose something you have printed that people have asked questions about"
                - "Ask three people to use it while you stay silent"
                - "Mark on a copy where each one stopped, reread or guessed"
                - "Correct it and try it on two new people"
            - name: Charity or public service form with real applicants
              description: |-
                ## Purpose
                Long forms for help, grants or housing are often filled in on a bad day, on a phone, by someone who is worried. Watch a few people who have been through it, using made-up details and plenty of care. You will learn which questions stop them and which you never needed to ask.

                ## Milestones
                1. A practice version of the form ready, so nobody enters real personal details.
                2. Three or four people with experience of applying watched from start to finish.
                3. Questions that caused confusion or distress listed.
                4. At least two questions removed, reworded or explained.

                ## Notes
                Make it clear that taking part has no effect on anyone's application. Have someone on hand who can point people to support if the topic is upsetting. Cash or vouchers can affect some people's benefits, so say what you are offering in advance and let them check first.
              priority: medium
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "At least two questions on the form were removed or reworded after people with experience of applying were watched using a practice version."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Make a practice copy of the form with made-up details"
                - "Invite three people who have applied before and offer a fair thank-you"
                - "Ask for each question who uses the answer, and cut those nobody uses"
                - "Ask front-line staff which questions people still ring up about @recurring(quarterly)"
            - name: Testing alone as moderator, note-taker and designer
              description: |-
                ## Purpose
                Freelancers and one-person teams have to greet, watch, write and stay neutral about their own work at the same time. Use a recording and a very short note sheet. Then ask a friend to challenge your conclusions, so that you do not fool yourself.

                ## Milestones
                1. A set-up that records, with permission, so you can watch and not write.
                2. A one-line tally for each task in place of full notes.
                3. A gap after every session for writing up.
                4. Your three main conclusions challenged by someone who did not make the design.

                ## Notes
                Write down what you expect to happen before the first session, then compare it with what did.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "One round was run alone with a recording and a tally for every task, and another person has challenged the conclusions."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write your predictions for each task and put them away"
                - "Set up recording and a one-line tally sheet"
                - "Leave thirty minutes after each session to write up"
                - "Swap one recording with a fellow freelancer, with permission, and compare notes @recurring(quarterly)"
            - name: Sessions through an interpreter or in another language
              description: |-
                ## Purpose
                Designs that work in one language can fail in the next. A longer word, a different reading direction or an example that means nothing there is enough. Hold sessions in the person's own language, with someone who speaks it or a briefed interpreter. They show problems that a translation check cannot.

                ## Milestones
                1. Tasks and permission notes translated and checked by a second speaker.
                2. The interpreter or session leader briefed not to help or soften answers.
                3. Sessions given extra time, with notes kept in both languages where it matters.
                4. Findings split into language problems and design problems.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "At least three sessions were held in another language with a briefed speaker, and the findings separate language problems from design problems."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "Find out which languages the people who struggle most speak at home"
                - "Ask a second speaker to check the translated tasks"
                - "Brief the interpreter to repeat exactly what was said, including the complaints"
                - "Go through the notes together on the same day"
            - name: Large unguided study with quality checks
              description: |-
                ## Purpose
                Tasks done alone by dozens of people can show how widespread a problem is. Some people will rush, misread or click through for the reward. Clear instructions, a check question and a rule set in advance for which responses to leave out keep the numbers worth having.

                ## Milestones
                1. Tasks tried first by three people on their own and reworded.
                2. A rule for leaving out responses written before the study opens.
                3. The number of people, who they were and how they were found recorded.
                4. Results reported with counts, limits and the answers that were left out.

                ## Notes
                If the numbers will support a big decision, ask a researcher or statistician to look at the plan before you start.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "The report states how many people took part, how many were left out under a rule written in advance, and what the study cannot show."
                cadence: phased
                effort_hours_estimate: "12"
              tasks:
                - "Try the instructions on three people who work through them alone"
                - "Write the rule for leaving out responses, with the date, before opening the study"
                - "Open it to five people first and look at what comes back"
                - "Report how many responses you left out and why"
            - name: AI feature that answers differently each time
              description: |-
                ## Purpose
                Chat assistants and AI suggestions rarely give the same reply twice, so one smooth session proves little. Prepare several examples of good and bad replies. Then watch whether people notice a wrong answer, correct it or give up on it. That tells you more than whether they liked the chat.

                ## Milestones
                1. Real tasks chosen where a wrong answer would matter.
                2. A set of prepared good, weak and wrong replies to show to everyone.
                3. Notes on whether people checked, trusted or questioned each reply.
                4. The way to undo, correct or reach a person tried by each tester.

                ## Notes
                Tell people they are using an AI system, and ask them not to type private information. For health, money, legal or safety topics, have a qualified person look at the replies first. Before each person leaves, tell them which replies were wrong, so nobody goes home believing one.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "At least five people were shown the same prepared good and wrong replies, and the notes say how many noticed each mistake."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "List three tasks where a wrong answer would cause real trouble"
                - "Save examples of good, weak and wrong replies to use with everyone"
                - "Watch whether people check the answer before they act on it"
                - "Test how easily someone can undo the result or reach a person"
            - name: Training colleagues to run sessions
              description: |-
                ## Purpose
                If only one person can run a test, testing stops when they go on holiday. Teach two or three colleagues by letting them watch, then share, then lead with you in the corner. The habit spreads, and you gain someone to check your own technique.

                ## Milestones
                1. Two colleagues who want to learn, with a little time protected for it.
                2. Each of them having watched one session, shared one and led one.
                3. Feedback given on staying quiet, neutral questions and note-taking.
                4. A starter folder with the plan, script, permission note and checklist.
              priority: low
              frontmatter:
                mode: service
                output_kind: knowledge
                success_criteria: "Two colleagues have each led a full session alone using the shared folder, and received written feedback."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "Ask who would like to learn and why"
                - "Put your plan, script, permission note and checklist in one folder"
                - "Let each person lead one task before they lead a whole session"
                - "Meet the people you trained to swap one tip and one recording you have permission to share @recurring(quarterly)"
            - name: Sensitive topics tested without causing harm
              description: |-
                ## Purpose
                Money trouble, illness, grief and abuse all have websites and forms, and careless testing can hurt the people they are for. Work with an organisation that supports them, use made-up scenarios and plan for distress. You can learn what you need without asking anyone to relive it.

                ## Milestones
                1. A support organisation or a qualified person involved in planning the sessions.
                2. Fictional scenarios used, so nobody has to tell their own story.
                3. A plan for what you will say and do if someone becomes upset.
                4. Time set aside afterwards to look after the tester and the person running the session.

                ## Notes
                If ethical approval applies where you work or study, get it first. Keep a crisis line and the local emergency number to hand, and use them at once if someone is in danger. When in doubt, test with trained staff before the people affected.
              priority: high
              frontmatter:
                mode: service
                output_kind: knowledge
                success_criteria: "A support organisation or qualified person approved the plan, and every session used a fictional scenario and ended with a check on how the person was."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "Ask a charity or specialist in the field whether testing is appropriate at all"
                - "Write a fictional person and situation for each task"
                - "Agree what you will do and who you will call if someone becomes distressed"
                - "Share the findings with the organisation that helped you"
---

# Usability Testing

Usability testing means watching real people try to do something with your design and learning from where they get stuck. It is for anyone who makes things other people use, from designers and researchers to shop owners with a website, charities with a form and students, and it starts with quick wins that cost nothing. Then come the routines that keep testing alive, the skills of a good session leader, choices about method and tools, dated events, different makers and testers, and specialist work such as other languages, AI features and sensitive topics.

What repeats is a monthly testing morning, a weekly pass over the fix list, a monthly clear-out of recordings and a quarterly look at what changed. The Operational checklist, Purchase decision and Feedback themes templates pair with the projects that name them. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
