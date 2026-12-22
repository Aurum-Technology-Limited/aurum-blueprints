---
id: business-operations.standard-operating-procedures
name: Standard Operating Procedures
description: "Write down how your recurring jobs are done, test the steps on someone new, keep them in one place and keep them true, so work goes well whoever does it."
category: business
version: 1.0.0
tags: [business-operations, standard-operating-procedures, small-business, team, manager, checklists, how-to-guides, work-instructions, team-plan]
author: Aurum Technology
starter_structure:
  templates:
    - operational-checklist
    - compliance-control
    - purchase-decision
    - metrics-log
  pillars:
    - name: Business Operations
      emoji: "🏭"
      description: "Making the organisation run: processes and playbooks, tooling and systems, facilities and workplace, quality, planning cadences, cross-team coordination and continuous improvement."
      pillarFrontmatter:
        review_cadence: monthly
      areas:
        - name: Standard Operating Procedures
          description: "Writing, storing and maintaining step-by-step procedures for recurring work so tasks are done the same way regardless of who does them."
          projects:
            - name: Jobs only one person knows how to do
              description: |-
                ## Purpose
                Somewhere in your work there is a job that stops when one person is away. It might be running payroll, restarting the card machine or ordering the right paper. Listing those jobs takes half an hour and shows you where one sick day could hurt the most.

                ## Milestones
                1. Every recurring job in your area listed, including your own.
                2. The people who can do each one named.
                3. Jobs with only one name marked.
                4. The three most worrying ones chosen.

                ## Notes
                Ask people directly. The jobs nobody mentions are often the ones only one person knows.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A list of recurring jobs shows who can do each one, with the three riskiest single-person jobs marked."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List the jobs you do every week, month and year"
                - "Write who else could do each one today"
                - "Mark every job with only one name beside it"
                - "Choose the three that worry you most"
            - name: First procedure written in twenty minutes
              description: |-
                ## Purpose
                Perfect procedures rarely get finished, and small ones do. Pick a short job you know by heart, such as posting a parcel or sending an invoice. Set a timer for twenty minutes and write the steps as you would tell them to a friend.

                ## Milestones
                1. One job chosen that takes under ten minutes to do.
                2. Its steps written in order, ten or fewer.
                3. The things you need listed at the top.
                4. The job done once by following the page exactly.

                ## Notes
                Handwriting is fine. You can tidy it later.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One short job is written in ten steps or fewer and has been done once by following the page exactly."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Pick a short job you know by heart"
                - "Set a timer for twenty minutes and write the steps"
                - "List the tools and accounts needed at the top, but no passwords"
                - "Do the job once from the page and add what was missing"
            - name: Start and end of day checklist
              description: |-
                ## Purpose
                Lights, locks, tills, messages, tidy benches: the first and last ten minutes of a working day hold many small jobs that are easy to forget. Two short lists, one for starting and one for finishing, work for a cafe, a clinic, a workshop or a desk at home.

                ## Milestones
                1. Two lists of no more than ten lines each.
                2. Anything about safety or locking up at the top of its list.
                3. The lists used for two full weeks.
                4. Lines nobody needs removed.

                ## Notes
                Start from the **Operational checklist** template. Put the list where the job happens, such as by the door.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Start and end of day lists have been used for two weeks, and nothing on them was missed in the second week."
                cadence: rolling
              tasks:
                - "Write down what you do in the first ten minutes of the day"
                - "Do the same for the last ten minutes"
                - "Move safety and locking up to the top"
                - "Look over the ticked lists and fix what keeps being missed @recurring(weekly:fri)"
            - name: One question you answer every week, written down
              description: |-
                ## Purpose
                Where is the spare key? How do I refund someone? If you answer the same question every week, you have found your next procedure. Writing the answer once, and sending it instead of explaining, gives you that time back.

                ## Milestones
                1. The question you are asked most often chosen.
                2. The answer written in steps.
                3. The page sent the next time someone asks.
                4. The answer improved after their follow-up question.

                ## Notes
                Send it kindly. 'I wrote this down for both of us' sounds better than 'read the page'.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The answer to one repeated question is written as steps and has been used by someone without extra help."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Note every how-do-I question you are asked for three days"
                - "Choose the one that comes up most"
                - "Write the answer in steps a new person could follow"
                - "Send the page the next time you are asked"
            - name: Someone else follows your instructions
              description: |-
                ## Purpose
                You cannot test your own instructions, because your head fills in the gaps. Handing the page to someone who has never done the job, and staying silent while they try, shows you the missing steps in a few minutes.

                ## Milestones
                1. A person found who has not done the job before.
                2. The job tried from the page alone.
                3. Every pause and wrong turn noted.
                4. The page corrected and tried again.

                ## Notes
                Choose a safe job for this. Never test instructions for dangerous equipment, chemicals or electricity on an untrained person.
              priority: high
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A person new to the job completed it from the written steps alone, after at least one round of corrections."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask someone who has never done the job to try it"
                - "Give them the page and say nothing while they work"
                - "Write down each place they stop or guess"
                - "Fix the page and let them try once more"
            - name: One simple layout for every procedure
              description: |-
                ## Purpose
                When each page looks different, people waste time working out how to read it. Use the same six headings every time: what it is for, who does it, when, what you need, the steps, and what to do if it goes wrong. Every new page is then quicker to write and to use.

                ## Milestones
                1. Six headings agreed and written on a blank page.
                2. Two existing procedures moved into the layout.
                3. The layout kept to a single page where possible.
                4. A blank copy saved for everyone.

                ## Notes
                Add a line at the bottom for the owner, the date and the next review.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A blank layout with six headings is saved for everyone, and at least two procedures already use it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write the six headings on a blank page"
                - "Copy your first procedure into the layout"
                - "Remove any heading you could not fill in"
                - "Save a blank copy where others can find it"
            - name: One home for every procedure
              description: |-
                ## Purpose
                Instructions spread across emails, drawers and someone's phone may as well not exist. One folder, one binder or one shared page that everybody can open, with a simple list at the front, means people look there first and stop asking around.

                ## Milestones
                1. One place chosen that the whole team can reach.
                2. Existing instructions gathered from emails, walls and drawers.
                3. A contents list at the front.
                4. Old copies removed or marked as out of date.

                ## Notes
                Choose the simplest thing people already use. A ring binder by the till can beat a clever system nobody opens.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every existing procedure is in one place that each team member has opened, with a contents list at the front."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Choose one folder, binder or shared page as the home"
                - "Collect instructions from emails, walls, drawers and phones"
                - "Write a contents list at the front"
                - "Ask each person to open it once while you are there"
            - name: Names people would search for
              description: |-
                ## Purpose
                Nobody in a hurry looks for 'Process 14b'. They look for 'refund a customer' or 'unjam the printer'. Naming each page after the job, in the words people say out loud, means they can find it without training.

                ## Milestones
                1. Every title starts with the job, not a code.
                2. Everyday words used in place of official ones.
                3. Two people able to find three pages without help.
                4. A one-line naming rule written.

                ## Notes
                If your line of work needs codes, keep them at the end of the title.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every title names the job in everyday words, and two people each found three pages in under a minute."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your list of titles as if you were new"
                - "Rename any page whose title does not say what the job is"
                - "Ask two people to find three pages while you time them"
                - "Write the naming rule in one line at the front"
            - name: Top ten procedures worth writing first
              description: |-
                ## Purpose
                Trying to write everything at once is a quick way to give up. Score your jobs by how often they happen, how bad a mistake would be and how few people know them. You get ten to start with, and permission to leave the rest for now.

                ## Milestones
                1. All recurring jobs scored from one to three on the same three questions.
                2. The ten highest scores listed in order.
                3. A name beside each for who will write it.
                4. The rest kept on a later list.

                ## Notes
                Do not skip a rare job if a mistake would be serious, such as what to do when the alarm goes off.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A ranked list of ten procedures to write first exists, each scored on the same three questions and given a writer."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Gather every job that happens more than twice a year"
                - "Score each one for how often, how risky and how few know it"
                - "Put the top ten in order"
                - "Choose a writer for each of the ten"
            - name: Private details kept out of procedures
              description: |-
                ## Purpose
                Step-by-step pages get printed, shared and forwarded, so a password or a customer's details in one of them is a leak waiting to happen. Replacing these with a pointer to where they are kept safely protects you and the people you serve.

                ## Milestones
                1. Every existing page searched for passwords, codes and personal details.
                2. Anything private moved to a safe place, such as a password manager.
                3. Exposed passwords and codes changed.
                4. A line added to the layout saying what never to include.

                ## Notes
                If customer or staff details may have been seen by the wrong person, ask your data protection lead or the official body on the same day what you must do, because some countries allow only a few days to report it.
              priority: high
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "No procedure contains a password, code or personal detail, and anything that was exposed has been changed."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Search your pages for passwords, door codes and personal names"
                - "Replace each one with a note on where it is kept safely"
                - "Change any password or code that was written down"
                - "Look through new pages for private details @recurring(quarterly)"
            - name: Phone recording turned into written steps
              description: |-
                ## Purpose
                Talking is easier than writing for many people. Recording yourself explaining a job while you do it, then turning the recording into numbered steps, gets the knowledge out of your head without facing a blank page.

                ## Milestones
                1. One job recorded from start to finish.
                2. The recording turned into no more than fifteen steps.
                3. Side comments such as 'watch out for this' kept as tips.
                4. The recording deleted or stored safely once the page is done.

                ## Notes
                Ask before recording anyone else, and avoid filming customers or screens with private details.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One job recorded on a phone now exists as a written page of fifteen steps or fewer, with tips included."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Record yourself doing a job and saying each step aloud"
                - "Play it back and write one line for each step"
                - "Keep any warning you gave as a tip beside the step"
                - "Read the page through and cut what repeats"
            - name: Safety and hygiene tasks checked by the right person
              description: |-
                ## Purpose
                Cleaning with chemicals, lifting, working at height, food temperatures and machines all carry real risk, and a confident wrong instruction is dangerous. Anything that could hurt someone should be written with, and signed off by, a person qualified to judge it.

                ## Milestones
                1. Every procedure with a safety or hygiene risk listed.
                2. The right person named to check each one.
                3. Maker's instructions and safety sheets linked.
                4. Each page signed off and dated.
                5. A yearly check planned.

                ## Notes
                Start from the **Compliance control** template. Your safety lead, the maker's instructions and the local regulator come first. Stop using any page that nobody qualified has checked.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every procedure that carries a safety or hygiene risk has been checked, signed and dated by a qualified person."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Find the procedures that could hurt someone if they were wrong"
                - "Ask your safety lead or adviser who should check each one"
                - "Add the maker's instructions to each page"
                - "Take unchecked pages out of use until they are signed"
                - "Have the safety pages checked and signed again @recurring(yearly)"
            - name: Money tasks with two pairs of eyes
              description: |-
                ## Purpose
                Paying bills, changing bank details, giving refunds and counting cash are jobs where a mistake or a fraud can cost a lot. Writing them so that one person prepares and another checks protects the business and the people doing the work.

                ## Milestones
                1. The jobs that move money listed.
                2. Two different people named for preparing and checking.
                3. A rule written that changed bank details are confirmed by calling a number you already know.
                4. Records kept in one place.

                ## Notes
                If you work alone, ask your accountant which checks would suit you, such as a monthly look at your statements.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Each job that moves money has a written procedure with a preparer and a checker, and a few payments were checked last month."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "List every job where money is paid, refunded or counted"
                - "Name one person to prepare and another to check"
                - "Write the rule for confirming changed bank details"
                - "Check a few recent payments against the steps @recurring(monthly:27)"
            - name: One new procedure a week
              description: |-
                ## Purpose
                Ten pages in ten weeks sounds slow, but it beats a grand plan that stalls after one. A fixed hour each week, with one job chosen the week before, builds the set without taking over anyone's work.

                ## Milestones
                1. A weekly hour in the diary.
                2. The next job always chosen in advance.
                3. Each page tested by another person.
                4. Ten pages finished.

                ## Notes
                If a week is too busy, write a shorter one. Keeping the habit matters more than the length of the page.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Ten procedures were written and tested over about ten weeks, taken from the ranked list."
                cadence: rolling
              tasks:
                - "Block one hour a week for writing"
                - "Choose next week's job before you finish this one"
                - "Write and test one procedure from the list @recurring(weekly:tue)"
                - "Cross it off where the team can see"
            - name: Review date on every procedure
              description: |-
                ## Purpose
                An out-of-date page can be worse than none, because people trust it. Giving each one a review date, sooner for risky jobs and later for steady ones, turns keeping them true into a few minutes a month.

                ## Milestones
                1. A review date written on every page.
                2. Risky or fast-changing jobs given the shortest gap.
                3. A single list showing which are due.
                4. Three months with nothing overdue.

                ## Notes
                When you change a page, add one line saying what changed and when, so people who know the old way notice.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every procedure shows a review date and a last change, and none has been overdue for three months."
                cadence: rolling
              tasks:
                - "Add a review date to the bottom of each page"
                - "Give the risky jobs the earliest dates"
                - "Keep one list of dates at the front of the folder"
                - "Review the pages that are due this month @recurring(monthly:8)"
            - name: Monthly walk-through with the person who does it
              description: |-
                ## Purpose
                The person who does the job every day knows which steps are skipped and why. Sitting or standing beside them once a month with one page, and asking what is different now, keeps the writing close to the truth.

                ## Milestones
                1. One page chosen each month.
                2. The job watched or talked through with the person who does it.
                3. Differences between the page and real life noted.
                4. A decision made: change the page or change the habit.

                ## Notes
                Make it clear that this is a test of the page and not of the person.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Six monthly walk-throughs were held, each ending in a corrected page or an agreed change in how the job is done."
                cadence: rolling
              tasks:
                - "Pick a page that has not been looked at for a while"
                - "Walk through one procedure with the person who does it @recurring(monthly:19)"
                - "Mark each step as right, wrong or skipped"
                - "Decide together whether the page or the habit should change"
            - name: Easy way to say this step is wrong
              description: |-
                ## Purpose
                People often notice mistakes in instructions and tell nobody, because there is no quick way to do it. A pencil tied to the binder, a comment box or a short message to one person, answered within a week, keeps the whole set honest.

                ## Milestones
                1. One simple way chosen to report a wrong step.
                2. Everyone told about it.
                3. Reports answered within a week.
                4. The person thanked by name, if they are happy with that.

                ## Notes
                If nobody reports anything for two months, ask. Silence can mean that nobody is looking.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Each reported mistake in the last two months was answered within a week, and at least three pages were corrected."
                cadence: rolling
              tasks:
                - "Choose one way to report a wrong step"
                - "Write how to do it at the bottom of every page"
                - "Answer every report from the past week @recurring(weekly:mon)"
                - "Thank the person and show them the change"
            - name: Named owner for each procedure
              description: |-
                ## Purpose
                Shared by all can mean looked after by none. Giving every page one owner, somebody who does or knows the job, makes it clear who answers questions, who approves changes and who needs telling when something moves.

                ## Milestones
                1. An owner's name on every page.
                2. What owning a page means written in three lines.
                3. A fair number of pages for each owner.
                4. New owners found when people move on.

                ## Notes
                An owner does not have to be a manager. Choose the person others already ask.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every procedure names one current owner, no owner has more than about ten, and each owner has agreed."
                cadence: cyclic
              tasks:
                - "Write three lines on what owning a page means"
                - "Ask the person who does the job to own its page"
                - "Add the owner's name to each page"
                - "Check that every owner still works in that role @recurring(quarterly)"
            - name: Quarterly clear-out of dead procedures
              description: |-
                ## Purpose
                Old pages for a machine you sold or a form that has gone make people doubt the good ones. A short clear-out every three months keeps the set small enough to trust.

                ## Milestones
                1. Pages nobody has used found.
                2. Each one kept, joined with another or retired.
                3. Retired pages moved to a folder marked old.
                4. The contents list updated.

                ## Notes
                Keep a retired copy if you may need to show how a job was done. Ask an adviser how long records must be kept in your line of work.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "In the last three months, every unused procedure was kept on purpose, joined with another or retired, and the list was updated."
                cadence: cyclic
              tasks:
                - "Note any page that nobody remembers using"
                - "Ask its owner whether the job still exists"
                - "Retire or join the dead pages @recurring(quarterly)"
                - "Update the contents list the same day"
            - name: Spot check on jobs that must not be missed
              description: |-
                ## Purpose
                Some jobs are boring right up to the day they are forgotten: backups, fridge checks, locking the side door. A quick look each week at one or two signed lists, and at the thing itself, shows whether the steps are being followed.

                ## Milestones
                1. Five jobs that must never be missed named.
                2. A simple tick or signature for each.
                3. One or two checked against real life each week.
                4. Gaps talked about without blame.

                ## Notes
                If a step is often skipped, ask why before you remind anyone. It may be in the wrong place or no longer needed.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For two months, one must-not-miss job was checked each week against real life, and every gap had a written reason."
                cadence: rolling
              tasks:
                - "Name the five jobs that must never be missed"
                - "Give each one a place to sign or tick"
                - "Check one signed job against what was done @recurring(weekly:thu)"
                - "Ask what got in the way when a step was missed"
            - name: Fresh eyes test with each new starter
              description: |-
                ## Purpose
                New people see what long-serving ones no longer notice. Asking each new colleague, volunteer or trainee to follow two pages in their first month, pencil in hand, improves the instructions and gives them something useful to do.

                ## Milestones
                1. Two low-risk pages chosen for testing.
                2. Notes written straight onto the pages by the new person.
                3. Corrections made within two weeks.
                4. The new person shown what changed because of them.

                ## Notes
                Nobody new this month? Ask a friend, a relative or a colleague from another team.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Each new person in the last quarter tested two pages, and their notes led to at least one correction each."
                cadence: rolling
              tasks:
                - "Choose two safe pages a new person could try"
                - "Give any new colleague a page to test @recurring(monthly:14)"
                - "Make the corrections within two weeks"
                - "Show them the new version and say thank you"
            - name: Offline copy for the day the internet is down
              description: |-
                ## Purpose
                The moment you most need instructions, such as a power cut, a flood or a locked account, may be when you cannot open them. Printed copies of the most urgent pages, kept somewhere dry and known to two people, cost almost nothing.

                ## Milestones
                1. The pages needed in an emergency chosen.
                2. Paper copies printed and dated.
                3. A second set kept away from the building, if the content allows.
                4. Two people able to find them without help.

                ## Notes
                Keep passwords and personal details out of printed copies. In an emergency where someone is in danger, call your local emergency number first.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Dated paper copies of the urgent procedures are in a known, dry place, and two people have found them without help."
                cadence: cyclic
              tasks:
                - "Choose the five pages you would need in a power cut"
                - "Print them and write the date on each"
                - "Show two people where they are kept"
                - "Replace printed copies that are out of date @recurring(quarterly)"
            - name: Steps that start with a verb
              description: |-
                ## Purpose
                Compare 'the form should then be completed' with 'fill in the form'. The second one tells you what to do. Practising short steps that each begin with an action, one action at a time, makes any page faster to follow.

                ## Milestones
                1. One old page rewritten with a verb at the start of each step.
                2. No step holding more than one action.
                3. Reasons moved to a note beside the step.
                4. The new version tried against the old one.

                ## Notes
                If a step contains 'and then', it is probably two steps.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Two pages have been rewritten so that every step begins with a verb and holds one action."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Underline the first word of each step on one page"
                - "Rewrite each step so it starts with an action"
                - "Split any step that contains two actions"
                - "Ask a reader which version is quicker to follow"
            - name: Right amount of detail for the reader
              description: |-
                ## Purpose
                Too little detail loses a beginner, and too much bores an expert into ignoring the page. Deciding who will use it, and what they already know, tells you what to spell out and what to leave out.

                ## Milestones
                1. The main reader of one page named.
                2. What they already know listed.
                3. The page changed to suit that reader.
                4. Extra detail moved to the end for those who need it.

                ## Notes
                Writing for a capable person in their second week suits most jobs.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One procedure has a named reader, and a person at that level followed it without asking for more or skipping parts."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Name the person most likely to use one page"
                - "Cross out anything they already know"
                - "Add a line wherever they would have to guess"
                - "Put extra background at the end of the page"
            - name: Photos and screenshots that help
              description: |-
                ## Purpose
                One clear photo of the right valve can replace a paragraph. A page full of near-identical screenshots is slow to read and out of date after the next update. Learning when a picture earns its place keeps pages short and useful.

                ## Milestones
                1. One procedure illustrated with no more than four pictures.
                2. An arrow or circle on each showing where to look.
                3. A short line of text under each picture.
                4. Private details hidden.

                ## Notes
                Say in words what the picture shows, for anyone who cannot see it or whose copy prints badly.
              priority: low
              frontmatter:
                mode: learning
                output_kind: artifact
                success_criteria: "One procedure has up to four marked pictures, each with a line of text, and none shows private details."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find the step where people most often go wrong"
                - "Take one clear picture of it and add an arrow"
                - "Write what the picture shows underneath"
                - "Hide names, codes and customer details"
            - name: Short videos for hands-on tasks
              description: |-
                ## Purpose
                Folding, fitting, kneading and cleaning are easier to show than to describe. A phone video of a minute or two, filmed from the worker's side and kept next to the written steps, helps people who prefer to watch first.

                ## Milestones
                1. One hands-on job chosen.
                2. A video of two minutes or less filmed in good light.
                3. Captions or written steps beside it.
                4. The video kept in the same place as the page.

                ## Notes
                Get agreement from anyone who appears. Show safe working only, with the right protective clothing.
              priority: low
              frontmatter:
                mode: learning
                output_kind: artifact
                success_criteria: "One hands-on job has a video of two minutes or less with captions, stored beside its written steps."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose a job that is hard to describe in words"
                - "Film it from the side of the person doing it"
                - "Add captions or match it to the written steps"
                - "Ask someone to do the job after watching it once"
            - name: Decision points written as if and then
              description: |-
                ## Purpose
                Mistakes gather where a job can go two ways. Writing those points as 'if the customer has no receipt, then do this' takes the guesswork out. It also shows which choices need a manager and which do not.

                ## Milestones
                1. The points in one job where people hesitate found.
                2. Each one written as if and then.
                3. Limits stated, such as what needs approval.
                4. A safe default written for anything not covered.

                ## Notes
                If a page has more than four or five choices, draw a small chart or split it into two pages.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One procedure with choices in it states each as if and then, with a limit for approval and a safe default."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask the team where they stop and wonder in one job"
                - "Turn each of those points into an if and a then"
                - "State what needs approval and from whom"
                - "Add one line on what to do when nothing fits"
            - name: Checklist or instructions, and when to use each
              description: |-
                ## Purpose
                A checklist reminds someone who knows the job. Instructions teach someone who does not. Mixing them up gives experts pages they ignore and beginners lists they cannot follow, so it is worth learning which one each job needs.

                ## Milestones
                1. Five jobs marked as needing a checklist, instructions or both.
                2. One long page turned into a short checklist for experts.
                3. One checklist given a how-to page behind it.
                4. Both tried by the right people.

                ## Notes
                For jobs with serious risk, consider both: train with the instructions, then work with the checklist.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Five jobs are marked as needing a checklist, instructions or both, and one of each has been made and tried."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Pick five jobs and ask whether the reader already knows how"
                - "Label each one as checklist, instructions or both"
                - "Cut one long page down to the points that get missed"
                - "Link the checklist to its full instructions"
            - name: Plain words for readers in a second language
              description: |-
                ## Purpose
                Many teams work in a language that is not everyone's first. Short sentences, everyday words and the same word for the same thing every time help those colleagues most. They also help anyone who is tired or in a hurry.

                ## Milestones
                1. One page rewritten in short sentences.
                2. The same name used for each tool and form throughout.
                3. Sayings and abbreviations removed.
                4. The page read by someone who uses the language as a second one.

                ## Notes
                Ask for their honest view in private. People may not want to say in front of others that something is hard to read.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One page has been rewritten in short, plain sentences, and a second-language reader could explain every step back."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Circle every word a newcomer to the language might not know"
                - "Replace each one with an everyday word"
                - "Use one name for each tool and form all the way through"
                - "Ask a second-language reader to explain the steps back"
            - name: Watching an expert do the job
              description: |-
                ## Purpose
                Experts leave out what they do without thinking. Watching quietly, asking 'how did you know to do that?' and noting what their hands and eyes do brings out the tricks that never reach the page.

                ## Milestones
                1. A time agreed with someone who does the job well.
                2. The whole job watched once without questions.
                3. A second round held with questions.
                4. Three hidden tricks written into the steps.

                ## Notes
                Give them the credit on the page. People share more when their name is on it.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One expert has been watched twice, and at least three things they did without thinking are now written in the steps."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask the best person at one job if you can watch"
                - "Watch it all once and save your questions"
                - "Ask how they knew what to do at each turn"
                - "Read your notes back to them and correct the page"
            - name: What finished work looks like
              description: |-
                ## Purpose
                Two people can follow the same steps and hand over very different work. Adding a short description or picture of a good result, and of a poor one, gives everyone the same target and makes feedback fairer.

                ## Milestones
                1. Three jobs chosen where quality varies.
                2. A good and a poor example collected for each.
                3. Three to five points to check written.
                4. The points added to the end of each page.

                ## Notes
                Use examples from your own work with names removed, or make them up.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Three procedures end with three to five quality points and an example of good work."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Choose a job where results differ from person to person"
                - "Collect one good example and one poor one"
                - "List the points that make the difference"
                - "Put those points at the end of the procedure"
            - name: Old manual cut to what people use
              description: |-
                ## Purpose
                Thick manuals often hold a few good pages inside a hundred that nobody reads. Marking what people use, and letting the rest go, can turn a dusty file into something worth opening again.

                ## Milestones
                1. The old manual read with a pencil in hand.
                2. Each page marked as use, fix or drop.
                3. Useful pages moved into the new layout.
                4. The old version stored and marked as replaced.

                ## Notes
                Before you drop a page on safety, tax or employment, check with the person responsible.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The old manual has been sorted page by page, the useful parts moved to the new layout, and the rest marked as replaced."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Ask three people which pages they have ever used"
                - "Sort every page into use, fix or drop"
                - "Move the useful pages into the new layout"
                - "Mark the old manual as replaced, with the date"
            - name: Document, wiki or app for storing procedures
              description: |-
                ## Purpose
                Shared documents are familiar, a wiki links pages together, and special apps can track who has read what. Comparing them against how your team works, including people without a computer at hand, saves you from paying for a tool that gathers dust.

                ## Milestones
                1. What your team needs written in five lines.
                2. Three options compared, including the one you have now.
                3. A two-week trial run with three real pages.
                4. A decision recorded with the yearly cost.

                ## Notes
                Start from the **Purchase decision** template. Check how you would get your pages out again if you changed your mind.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A written decision names where procedures will live, why, the yearly cost and how pages could be moved out."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Write what your team needs in five lines"
                - "Compare your present way with two others"
                - "Try the favourite for two weeks with three pages"
                - "Record the choice and the reasons"
            - name: Job fixed before it is written down
              description: |-
                ## Purpose
                Writing down a clumsy job makes the clumsiness permanent. Half an hour spent asking which steps could be dropped, joined or done in another order gives you a better job and a shorter page.

                ## Milestones
                1. One job written exactly as it is done today.
                2. Steps that add nothing marked.
                3. A simpler version tried for a week.
                4. The better version written up.

                ## Notes
                Keep any step that exists for safety, money checks or the law, even if it feels slow. Ask before you remove one.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One job was simplified before being written up, with at least one step removed and the new version tried for a week."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write down one job exactly as it happens now"
                - "Ask of each step what would go wrong without it"
                - "Try the shorter version for a week"
                - "Write up the version that worked"
            - name: Mistakes log that picks the next procedure
              description: |-
                ## Purpose
                Errors, complaints and 'we forgot' moments point straight to the page you should write next. A simple running list of what went wrong, without names, turns each one into a better instruction instead of a bad mood.

                ## Milestones
                1. A list with the date, what happened and which job.
                2. No names or blame in it.
                3. The job that appears most often found each month.
                4. A page written or fixed because of it.

                ## Notes
                If anything hurt someone, or nearly did, report it through your proper safety process as well.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Three months of small mistakes are listed without names, and at least two procedures were written or fixed because of them."
                cadence: rolling
              tasks:
                - "Start a list with date, job and what went wrong"
                - "Invite everyone to add to it, and add your own mistakes"
                - "Find the job that appears most often in the list @recurring(monthly:4)"
                - "Write or fix the page for that job"
            - name: AI first draft from rough notes
              description: |-
                ## Purpose
                Turning messy notes into tidy steps is something an AI assistant does quickly. It can also invent a step that sounds right and is wrong. Treat the draft as a start only, and have the person who does the job check every line.

                ## Milestones
                1. Rough notes for one job gathered, with private details removed.
                2. A draft made in your layout.
                3. Every step checked by someone who does the job.
                4. The draft tested by a second person.

                ## Notes
                Check your organisation's rules on AI tools first, and never paste in passwords or customer details.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One procedure drafted with AI help was checked line by line by someone who does the job, then tested by another person."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Gather rough notes on one job and remove private details"
                - "Ask the agent to turn the notes into numbered steps"
                - "Check every line with the person who does the job"
                - "Test the finished page on someone else"
            - name: Quick cards where the work happens
              description: |-
                ## Purpose
                Instructions in a folder upstairs do not help at the sink, the till or the loading bay. A small card with the five key steps, fixed where the job is done, gets read when it matters.

                ## Milestones
                1. Three places chosen where people need reminding.
                2. One card for each, easy to read from arm's length.
                3. Cards protected for wet, hot or outdoor places.
                4. The full page named on each card.

                ## Notes
                Keep cards off fire notices, vents and moving machinery. Ask your safety lead if you are unsure where one can go.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Three quick cards are fixed where the work happens, each easy to read from arm's length and pointing to its full page."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Walk round and choose three places a reminder would help"
                - "Write the five key steps for each in large letters"
                - "Cover the cards so they can be wiped"
                - "Look after a month to see that they are still there and still right"
            - name: Knowledge rescue before a key person leaves
              description: |-
                ## Purpose
                When someone with years of know-how hands in their notice, time is short. A list of what only they know, worked through in order of risk during their last weeks, saves months of guessing after the goodbye.

                ## Milestones
                1. A list of what only they know, made with them.
                2. The five riskiest items dealt with first.
                3. Each one shown to the person taking over.
                4. Contacts, dates and odd exceptions written down.
                5. A friendly agreement on whether they can be asked a question later.

                ## Notes
                Be kind with their time. They may have mixed feelings, and the last week fills up fast.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: event
                output_kind: deliverable
                success_criteria: "The five riskiest jobs known only to the person leaving are written, tested by their replacement and stored before the last day."
                cadence: one-shot
                effort_hours_estimate: "10"
              tasks:
                - "Sit down with them and list what only they know"
                - "Rank the list by what would hurt most"
                - "Write the top five together, one at a time"
                - "Have the person taking over do each job once"
                - "Record key contacts and yearly dates"
            - name: Holiday cover test run
              description: |-
                ## Purpose
                A colleague's week off is one of the best tests your pages will get. Plan for it, with cover named and the pages handed over beforehand. You find out which ones work while the person who knows the answer is only a week away.

                ## Milestones
                1. A real week away chosen.
                2. Cover named for each of their jobs.
                3. The pages handed over and read beforehand.
                4. Questions that came up listed.
                5. The pages fixed within two weeks.

                ## Notes
                Do not contact the person who is away unless it is truly urgent. The gaps are what you are looking for.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One person took a week off, their jobs were done from the written pages, and every question that came up led to a correction."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Choose a week when someone is away"
                - "Name who will cover each job"
                - "Go through the pages together before they leave"
                - "List every question that comes up during the week"
                - "Correct the pages when they return"
            - name: Team writing afternoon
              description: |-
                ## Purpose
                Writing alone is dull, and writing together gets done. Gather the whole team for two or three hours, give each person one job they know, then swap pages to test them. One afternoon can finish what good intentions put off for months.

                ## Milestones
                1. A date and a list of jobs agreed.
                2. One job for each person, chosen by them.
                3. Pages swapped and tested the same day.
                4. Finished pages put in their home before people leave.

                ## Notes
                Pair people who dislike writing with someone who enjoys it. One talks, the other writes.
              priority: low
              deadlineOffsetDays: 45
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "In one session, each person wrote one procedure, tested another person's and saved both in the shared home."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Pick a quiet afternoon and tell people why it matters"
                - "Let each person choose a job they know well"
                - "Swap pages halfway and test them"
                - "Save the finished pages before everyone goes"
            - name: Launch of the procedures to the team
              description: |-
                ## Purpose
                A folder nobody knows about changes nothing. Showing people where it is, how to use it and how to correct it, in a short session with a real example, is what turns pages into the normal way of working.

                ## Milestones
                1. A twenty-minute session held with every team member or shift.
                2. Each person able to open the home and find one page.
                3. The way to report a wrong step shown.
                4. A check made after a month on who is using it.

                ## Notes
                Begin with a page that saves people effort, not one that adds a rule.
              priority: medium
              deadlineOffsetDays: 75
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Every team member has opened the procedures, found one page and knows how to report a mistake."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Choose one page that makes somebody's day easier"
                - "Hold a twenty-minute session for each shift or group"
                - "Get everyone to find a page for themselves"
                - "Ask after a month which pages have been used"
            - name: One-person business ready for a week off
              description: |-
                ## Purpose
                If you work alone, a few written steps can make rest possible. Write down how to answer customers, handle an urgent order and pause everything else. A friend, a relative or a paid helper can then hold things together for a week.

                ## Milestones
                1. The few jobs that cannot wait a week listed.
                2. A page written for each.
                3. Someone trusted asked and shown.
                4. Customers told in advance what to expect.
                5. A real week off taken.

                ## Notes
                Share access safely, through a password manager or a separate login, and end it when you are back.
              priority: medium
              deadlineOffsetDays: 90
              frontmatter:
                mode: building
                output_kind: event-completion
                success_criteria: "A week off was taken while someone else handled the few urgent jobs from written steps."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "List what cannot wait for a week"
                - "Write one page for each of those jobs"
                - "Ask a trusted person to cover and walk them through it"
                - "Write the message customers will see while you are away"
            - name: Club or volunteer group procedures
              description: |-
                ## Purpose
                Clubs, charities and community groups change helpers often, and each new one can start from nothing. Simple pages for opening the hall, running the stall or banking the takings let volunteers share the work and step back without guilt.

                ## Milestones
                1. The jobs that repeat every week or every event listed.
                2. Three pages written with the people who do them now.
                3. Official policies on children, vulnerable adults and money pointed to, not rewritten.
                4. A shared place all helpers can reach.

                ## Notes
                Your organisation's official policies on safeguarding, money and food safety come first. These pages should point to them.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "Three volunteer jobs are written up, used by someone new and kept where every helper can reach them."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Ask helpers which jobs they dread explaining"
                - "Write three pages with the people who do them now"
                - "Link to the official policies on safeguarding and money"
                - "Let a new volunteer try one at the next meeting"
            - name: Team working in different places and hours
              description: |-
                ## Purpose
                When colleagues are asleep while you work, you cannot lean over and ask. Pages for spread-out teams need more background, clear hand-off times and a note on where to ask, so work moves on without waiting for somebody to wake up.

                ## Milestones
                1. Jobs that pass between places or time zones listed.
                2. Who hands over, when and where stated on each page.
                3. Dates and times written with the time zone.
                4. One place for questions, answered within a day.

                ## Notes
                Record a short video for anything you would normally show in person.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Three jobs shared across places were done for a month without anyone waiting for a person in another time zone."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "List the jobs that stall when someone is offline"
                - "Add a hand-off time and place to each page"
                - "Write times with the time zone beside them"
                - "Agree where questions go and how fast they are answered"
            - name: Same job handed over between shifts
              description: |-
                ## Purpose
                Night staff, day staff and weekend staff can end up doing one job three different ways. Agreeing one method, with a short handover sheet for what is unfinished, stops the quiet blame that builds up between shifts.

                ## Milestones
                1. One shared job compared across shifts.
                2. One method agreed by people from each shift.
                3. A handover sheet of five lines or fewer.
                4. A month of sheets filled in at every change.

                ## Notes
                If the job involves patients, children, machinery or medicines, follow your organisation's official handover rules first.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "One job is done the same way on every shift, with a handover sheet filled in at each change for a month."
                cadence: rolling
              tasks:
                - "Ask one person from each shift to describe the same job"
                - "Agree one way of doing it together"
                - "Make a handover sheet of five lines"
                - "Read the week's handover sheets and fix what keeps slipping @recurring(weekly:wed)"
            - name: New manager of a team with nothing written
              description: |-
                ## Purpose
                Taking over a team where everything lives in people's heads is unsettling for you and for them. Listening first, writing a few pages together and leaving good habits alone builds trust and gives you a clear view in your first three months.

                ## Milestones
                1. A conversation held with each person about what they do.
                2. A list of jobs, owners and risks.
                3. Five pages written by or with the people who do the work.
                4. A shared view of what to improve next.

                ## Notes
                Say early that writing things down is for sharing the load, not for replacing anyone.
              priority: medium
              deadlineOffsetDays: 90
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Within about three months, every recurring job is listed with an owner and the five riskiest are written by the people who do them."
                cadence: phased
                effort_hours_estimate: "12"
              tasks:
                - "Ask each person to walk you through their week"
                - "List every job, who does it and what would happen without them"
                - "Write the five riskiest jobs with the team"
                - "Share the list and ask what you have missed"
            - name: Linked set for one whole service
              description: |-
                ## Purpose
                Customers feel the gaps between jobs more than the jobs themselves. Taking one service from first contact to final payment, and linking the five or six pages it needs, shows where things get dropped.

                ## Milestones
                1. One service drawn from start to finish.
                2. Each step matched to a page or marked as missing.
                3. What each page hands to the next written at its end.
                4. The whole set walked through with everyone involved.

                ## Notes
                Start with the service that brings in the most work or the most complaints.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One service is covered from first contact to payment by linked pages, with no step left without an owner."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Draw one service from first contact to final payment"
                - "Match each step to a page you have or need"
                - "Write what each page passes to the next"
                - "Try the whole set on one real customer order"
            - name: Proof that procedures are working
              description: |-
                ## Purpose
                Pages take effort, so it is fair to ask whether they help. Choose two or three signs, such as fewer repeat questions, fewer errors or a faster start for new people. Checking them each quarter shows which pages earn their keep.

                ## Milestones
                1. Two or three signs chosen and a starting figure written.
                2. Figures collected in the same way each time.
                3. One page with no effect improved or dropped.
                4. Results shared with the team.

                ## Notes
                Start from the **Metrics log** template. Count things you already have, such as returns or help requests.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Two or three measures have a starting figure and at least one later figure, and one page was changed because of them."
                cadence: cyclic
              tasks:
                - "Choose two signs that a procedure is helping"
                - "Write down where each one stands today"
                - "Record the figures again and compare them @recurring(quarterly)"
                - "Share one result with the team"
            - name: Procedure translated into a second language
              description: |-
                ## Purpose
                If part of your team reads another language more easily, a translated page can prevent real mistakes. Start with the one procedure where an error would matter most, and have a fluent colleague or a professional check it.

                ## Milestones
                1. The one page that matters most chosen.
                2. The original simplified before translating.
                3. The translation checked by a fluent person who knows the job.
                4. Both versions given the same review date.

                ## Notes
                Machine translation is only a draft. For safety or legal content, use a professional translator.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "One high-risk page exists in a second language, checked by a fluent person who knows the job, with a shared review date."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Ask colleagues which language they read most easily"
                - "Choose the page where a mistake would matter most"
                - "Simplify the original before it is translated"
                - "Have a fluent colleague check it against the real job"
            - name: Yearly look at the whole set
              description: |-
                ## Purpose
                Once a year, step back from single pages and look at the set. What is missing, what has doubled up, which jobs have changed and which still live in one head? A morning with the contents list and one honest colleague answers all four.

                ## Milestones
                1. The contents list compared with the jobs people do.
                2. Gaps and doubles marked.
                3. Owners and review dates all current.
                4. Three aims for the coming year written.

                ## Notes
                Do it before you plan the new year, so time for writing is in the plan.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "The full set was compared with the real work, gaps and doubles were marked, and three aims for the year are written."
                cadence: cyclic
              tasks:
                - "Print the contents list and a list of current jobs"
                - "Compare the whole set with the work as it is now @recurring(yearly)"
                - "Mark the gaps and the pages that overlap"
                - "Write three aims for next year"
---

# Standard Operating Procedures

A standard operating procedure is just a page that says how a job is done, so that anyone can do it well. This area starts with one page written in twenty minutes, then helps you choose what to write next, keep it safe and true, and write more clearly. Later projects cover people leaving, holiday cover, shifts, volunteer groups, one-person businesses and teams that share work across places.

What repeats is small: an hour of writing each week, a quick look at reported mistakes, one walk-through a month and a clear-out each quarter. The Operational checklist, Compliance control, Purchase decision and Metrics log templates each go with one project here. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
