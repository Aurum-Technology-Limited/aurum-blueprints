---
id: it-security.security-awareness-training
name: Security Awareness Training
description: "Teach a team to spot tricks and speak up early: five plain habits, one place to report, a call-back rule for payments, short monthly lessons and no blame for honest mistakes."
category: business
version: 1.0.0
tags: [it-security, security-awareness-training, enterprise, small-business, nonprofit, cyber-security, phishing, staff-training, fraud-prevention, team-plan]
author: Aurum Technology
starter_structure:
  templates:
    - purchase-decision
    - metrics-log
    - compliance-control
  pillars:
    - name: IT & Security
      emoji: "🔐"
      description: "Keeping an organisation's technology working and safe: devices and identity, access control, backups and recovery, security programmes and audits, vendors, incident response and user support."
      pillarFrontmatter:
        review_cadence: quarterly
      areas:
        - name: Security Awareness Training
          description: "Teaching staff to recognise phishing, social engineering and unsafe habits through short, regular and relevant training rather than annual slides."
          projects:
            - name: Five security habits worth teaching first
              description: |-
                ## Purpose
                Trying to teach everything at once teaches nothing. Five plain habits, such as report anything odd, confirm new payment details by phone, use a second step to sign in, keep sign-in codes to yourself and lock your screen, cover much of the everyday trouble and are few enough for everybody to remember.

                ## Milestones
                1. A list of risky moments in your workplace written in ten minutes.
                2. Five habits chosen, each something a person can see and do.
                3. Each habit written in under ten words.
                4. Agreement from the person in charge and from whoever looks after your IT.

                ## Notes
                Before you start: this plan is general information to help your team organise its work. It does not replace professional judgement, the rules of your regulator or professional body, your organisation's policies, or advice from a qualified lawyer, accountant or other adviser. Where a law, code or standard applies, use the current official version for your country, and get qualified sign-off on regulated or safety-critical work.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Five habits, each under ten words, have been agreed by the person in charge and whoever looks after IT."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List the moments in a normal week when something could go wrong"
                - "Pick the five habits that would prevent the most trouble"
                - "Write each one as an instruction a newcomer would understand"
                - "Show the five to two colleagues and ask what is unclear"
                - "Ask whether these are still the right five @recurring(yearly)"
            - name: Security near misses your team already remembers
              description: |-
                ## Purpose
                Stories from your own workplace teach better than most things you can buy. Asking five people about the strangest message, call or visitor they have had at work shows you what really reaches your team, and tells them that speaking up is welcome.

                ## Milestones
                1. Five short conversations held, with people in different roles.
                2. Each story written in two or three lines, with no names.
                3. The three situations that come up most marked.
                4. Anything that is still a risk passed to whoever looks after IT the same day.

                ## Notes
                If somebody tells you about a mistake they made, thank them first. How you react decides whether the next person speaks up.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Five anonymous stories from your own workplace are written down, with the three most common situations marked."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask a colleague over a drink about the oddest message they have had at work"
                - "Speak to four more people in different roles"
                - "Write each story down without names"
                - "Pass on anything that still looks like a danger"
            - name: One place to report anything odd
              description: |-
                ## Purpose
                People hesitate when they do not know who to tell, and hesitation is what attackers count on. One address, number or chat channel that takes every worry, big or small, with a promise of a quick and friendly answer, is the most useful thing your training can point to.

                ## Milestones
                1. One reporting route chosen that works on a phone and for people without a work email.
                2. A person and a stand-in who look at it every working day.
                3. A standard first reply that says thank you and what happens next.
                4. The route shown where people work, and tested by someone who did not set it up.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Everyone has been told one way to report, and a test report got a friendly human answer the same working day."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose the simplest route, such as one email address, number or chat channel"
                - "Agree who reads it and who covers for them"
                - "Write a three-line reply that starts with thank you"
                - "Send a test report and time the answer @recurring(quarterly)"
            - name: No-blame promise in the boss's own words
              description: |-
                ## Purpose
                Nobody reports a mistake they expect to be punished for. A few sentences from the person in charge, saying that honest mistakes reported quickly will be met with thanks, and meaning it, do more for safety than a thick policy.

                ## Milestones
                1. The promise agreed with the person in charge, including what it does not cover.
                2. Three or four sentences in their own words, not in legal language.
                3. The message given in person, by video or in writing to every member of the team.
                4. The first real report handled in line with it.

                ## Notes
                Check the wording with HR, or with whoever advises you on employment matters, so that it fits your policies and contracts.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Everyone has received the promise from the person in charge, and the first report made afterwards was met with thanks."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask the person in charge what they would want to hear if they had clicked"
                - "Draft three sentences with them in their own words"
                - "Check the wording with HR or your employment adviser"
                - "Choose the day and the way they will say it to everyone"
            - name: Call-back rule for changed bank details
              description: |-
                ## Purpose
                One of the costliest tricks needs no hacking at all: a message that looks like a supplier, a colleague or the boss asks for money to go to a new account. A rule that every new or changed payment detail is confirmed by calling a number you already had stops most of these, however real the message looks.

                ## Milestones
                1. The rule written in one sentence and agreed by everybody who can pay, approve or change details.
                2. Trusted phone numbers for regular suppliers and staff stored away from email.
                3. A second person needed for payments above a sum you choose.
                4. One practice call made, so that it feels normal.

                ## Notes
                Never use the number in the message itself. If money has already gone, call your bank straight away, then report it to the police or your national fraud service.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Everyone who handles payments has agreed to the call-back rule, and the trusted numbers for your ten most regular payees are stored outside email."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write the rule in one sentence and show it to whoever pays the bills"
                - "List the phone numbers you already trust for ten regular payees"
                - "Agree the sum above which two people must approve"
                - "Remind everyone who handles money about the call-back rule @recurring(quarterly)"
            - name: First ten-minute talk on suspicious messages
              description: |-
                ## Purpose
                You do not need to be an expert to give the first lesson. Three real messages, two questions (what does it want you to do, and how could you check another way?) and the address for reporting make a useful ten minutes at the start of a meeting people already attend.

                ## Milestones
                1. Three examples chosen, including one that looks very convincing.
                2. The two questions asked aloud for each, with the group answering first.
                3. Everyone shown how to report on the device they use.
                4. One question you could not answer written down and followed up.

                ## Notes
                Do not tell people that good spelling means safe. Many fake messages are now well written.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: event-completion
                success_criteria: "At least one team has had the ten-minute talk, and everybody in it has shown that they know where to report."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Pick three messages that someone at work really received"
                - "Practise the talk once on a friend and time it"
                - "Ask for ten minutes in the next team meeting"
                - "Follow up the question you could not answer"
            - name: Folder of real scam messages, made safe
              description: |-
                ## Purpose
                Fresh, local examples keep training believable. A folder of screenshots from your own inboxes, phones and post, with names and links hidden, grows into better teaching material than anything general, and it costs a minute each time.

                ## Milestones
                1. Ten screenshots collected from colleagues and official warnings.
                2. Personal details, links and codes hidden in every one.
                3. Each labelled with what it wanted and what gave it away.
                4. One folder that anybody who teaches can open.

                ## Notes
                Keep pictures, never the live message or attachment. Send originals to whoever looks after IT.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A folder holds at least ten safe screenshots, each labelled with what it wanted and what gave it away."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask colleagues for screenshots of odd messages, not forwarded emails"
                - "Cover names, account numbers, links and codes"
                - "Label each picture with the trick it uses"
                - "Add one new example and retire an old one @recurring(monthly:10)"
            - name: Free official security guidance for your country
              description: |-
                ## Purpose
                Before you write or buy anything, see what already exists. Many national cyber security agencies, police forces and banks publish short guides, videos and posters that are free to use at work, kept up to date and written in local languages.

                ## Milestones
                1. The national cyber security agency, fraud reporting service and police advice pages found.
                2. Five pieces chosen that match your five habits.
                3. The terms of use checked for sharing or printing.
                4. Reporting details for fraud and cyber crime written on one card.

                ## Notes
                If your country offers little, borrow from another one's agency and change the reporting details.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Five free official pieces are saved, each matched to one of your habits, with the national fraud and cyber crime reporting details on a card."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Search for your national cyber security agency and save its advice page"
                - "Find where fraud and cyber crime are reported in your country"
                - "Choose one guide, video or poster for each of your five habits"
                - "Read the terms before you print or share anything"
            - name: Five-question starting check on security habits
              description: |-
                ## Purpose
                You cannot tell whether teaching worked if you do not know where people began. Five everyday questions, answered without names, such as who would you tell and how would you check a message from the boss, show which habit to start with, and take three minutes.

                ## Milestones
                1. Five questions about what people would do, not about technical words.
                2. Answers collected without names, on paper or online.
                3. The two weakest areas marked for the first lessons.
                4. The results shared with everyone in a few friendly lines.

                ## Notes
                Call it a check, not a test, and never publish who got what.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Most of the team have answered five anonymous questions, and the two weakest areas are named."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write five questions that start with what would you do if"
                - "Try them on two people and fix any that confuse"
                - "Collect answers without names for a week"
                - "Tell everyone what you found and what comes next"
            - name: Who needs which security lesson
              description: |-
                ## Purpose
                The receptionist, the bookkeeper, the driver and the director do not face the same tricks. A simple table of roles, what each could be fooled into and which lesson helps most stops you from giving everybody everything, and from forgetting the people without a desk.

                ## Milestones
                1. Every kind of role listed, including volunteers, temporary staff and contractors.
                2. The most likely trick for each role written beside it.
                3. Two or three lessons matched to each, and no more.
                4. The table checked with one person from each role.
              priority: medium
              deadlineOffsetDays: 30
              frontmatter:
                mode: research
                output_kind: artifact
                success_criteria: "A one-page table matches every role to its most likely trick and no more than three lessons, and someone in each role has agreed with it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List every role, starting with people who handle money, keys, visitors or personal data"
                - "Ask one person in each role what someone could trick them into doing"
                - "Match two or three lessons to each role"
                - "Mark anybody who has never had any security training"
            - name: First ten minutes after a click or mistake
              description: |-
                ## Purpose
                Somebody will click, reply or send something to the wrong person, and the next ten minutes matter more than the click. A small card that says stop, tell this person, do not delete anything, and what to say when they answer turns panic into a phone call.

                ## Milestones
                1. Three to five steps agreed with whoever looks after your IT.
                2. Names and numbers that work in the evening and at weekends, or a clear note of what to do then.
                3. A step for money, with the bank's official number.
                4. The card close to hand wherever people work, on site or away.

                ## Notes
                The right technical steps depend on your systems, so have your IT person or provider approve the card. Telling someone always comes first.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Everyone can find a card with three to five approved steps, and a practice call to the number on it was answered."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask your IT person or provider what they want people to do first"
                - "Write the steps in the order a worried person would need them"
                - "Add the official number for your bank and your out-of-hours contact"
                - "Ring every number on the card to check that it still works @recurring(quarterly)"
            - name: Monthly five-minute security lesson
              description: |-
                ## Purpose
                Five minutes a month is easier to give, and easier to remember, than an hour every December. One story, one habit and one question, slipped into a meeting that already happens, keep the subject alive without taking anybody away from their work.

                ## Milestones
                1. A standing slot in a meeting or shift handover that people already attend.
                2. One habit covered each time, with a real example.
                3. A way for people who missed it to catch up in two minutes.
                4. Six months delivered, with no two months skipped in a row.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Six monthly lessons have been given, each on one habit, with a short catch-up for anyone who was away."
                cadence: rolling
              tasks:
                - "Ask for five minutes in a meeting that already happens"
                - "Choose one story and one habit for the first month"
                - "Give this month's five-minute lesson @recurring(monthly:8)"
                - "Send the two-line version to anyone who was away"
            - name: Year plan of short security topics
              description: |-
                ## Purpose
                Planning saves you from inventing something at midnight. Twelve months of short topics, matched to the seasons of your own work, such as invoice tricks at year end, parcel texts before the holidays and lost devices before the travel season, keep lessons timely and leave room for surprises.

                ## Milestones
                1. Ten topics on one page, each linked to a habit or a role.
                2. Busy and quiet times of your own year taken into account.
                3. Two months left empty for whatever comes up.
                4. Old lessons checked before they are used again.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "A one-page plan covers twelve months with ten topics and two free slots, and the next quarter's lessons are ready."
                cadence: cyclic
              tasks:
                - "Write your busiest and riskiest months on a blank year"
                - "Place your five habits first, then the topics for special roles"
                - "Prepare next quarter's topics and swap in anything new @recurring(quarterly)"
                - "Check every old lesson for advice that is out of date @recurring(yearly)"
            - name: Scam of the month note
              description: |-
                ## Purpose
                Tricks change faster than courses do. A note of under a hundred words, with one picture, what it wants and what to do, tells people that this month's parcel text or fake job offer is doing the rounds, and gives them something to pass on at home.

                ## Milestones
                1. One current scam chosen from your reports or an official warning.
                2. A note short enough to read on a phone in under a minute.
                3. The reporting route repeated in the last line every time.
                4. Three notes sent, with at least one reply or question.

                ## Notes
                Check every warning with an official source before you send it. Passing on a false alarm costs trust.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Three monthly notes of under a hundred words have gone out, each checked against an official source."
                cadence: rolling
              tasks:
                - "Sign up for alerts from your national agency or fraud service"
                - "Write a note with one picture and three short lines"
                - "Send this month's scam note @recurring(monthly:22)"
                - "Ask one person what they remember from the last one"
            - name: First-week security lesson for every new starter
              description: |-
                ## Purpose
                New people are eager to please, do not know what is normal yet and often announce the new job online, so they are an easy target. Fifteen minutes in the first week on how your organisation really asks for things, who to check with and how to report gives them permission to question a strange request.

                ## Milestones
                1. A fifteen-minute lesson covering the five habits and the reporting route.
                2. A list of things your organisation will never ask for, such as gift cards or sign-in codes by message.
                3. The same lesson given to temporary staff, contractors and volunteers.
                4. Everyone who joined in the past three months taught.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Everybody who joined in the past three months, paid or not, had the lesson in their first week."
                cadence: rolling
              tasks:
                - "Write five things your organisation will never ask for by message"
                - "Add fifteen minutes to the first-week plan for every new person"
                - "Check that everyone who joined last month has had the lesson @recurring(monthly:3)"
                - "Ask a recent starter what confused them in their first week"
            - name: Simple record of who has been taught what
              description: |-
                ## Purpose
                Sooner or later a customer, an insurer or a new manager asks whether your people are trained. A plain list of names, dates and topics answers them, shows who keeps missing out and needs no special system.

                ## Milestones
                1. One list with name, role, topic and date.
                2. The past six months filled in as far as you can.
                3. People who have missed two lessons found and offered another way.
                4. Access limited to those who need it, with a date for clearing old entries.

                ## Notes
                Record that someone took part, not how badly they did. Tell people what you keep and why, and follow the privacy rules where you work.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "One list shows who had which lesson and when, is open only to those who need it and is no more than a month old."
                cadence: rolling
              tasks:
                - "Make the list with name, role, topic and date"
                - "Fill in what you know from the past six months"
                - "Bring the record up to date and spot anyone who missed out @recurring(monthly:28)"
                - "Write one line telling staff what is recorded and why"
            - name: Quarterly look at what people reported
              description: |-
                ## Purpose
                Reports and questions show what to teach next. Reading a quarter's worth together shows which tricks are reaching you, which teams have gone quiet and whether reports are coming in faster, and that tells you more than a quiz score.

                ## Milestones
                1. Reports from the quarter grouped by type and by team, without names.
                2. Quiet teams noticed and visited, not blamed.
                3. One lesson chosen because of what people reported.
                4. One thing fixed so that people no longer have to be careful about it.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "Two quarterly summaries group the reports by type and team and name one lesson and one fix that came from each."
                cadence: rolling
              tasks:
                - "Gather the past three months of reports in one place"
                - "Read the quarter's reports and write down three patterns @recurring(quarterly)"
                - "Visit the team that reports least and ask what gets in the way"
                - "Pass one problem that training cannot solve to IT or management"
            - name: Thank-you for every security report
              description: |-
                ## Purpose
                Reports that vanish into silence are often the last ones a person makes. A quick thank-you, saying whether it was a scam, an odd but real message or still being looked at, teaches the sender something and tells everyone nearby that speaking up is normal.

                ## Milestones
                1. Every report answered within a working day.
                2. Replies that say what it was and what happened.
                3. Thanks given for false alarms as warmly as for real ones.
                4. Good catches shared with the whole team, with permission.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every report in the past month had a personal answer within one working day, including the false alarms."
                cadence: rolling
              tasks:
                - "Answer any report that is still waiting"
                - "Write three short replies for scam, safe and still checking"
                - "Thank this week's reporters and share one good catch @recurring(weekly:fri)"
                - "Ask people first before you use their name"
            - name: Reminders where the risk happens
              description: |-
                ## Purpose
                Posters about passwords in the corridor help nobody at the moment they need them. A small sign beside the post tray, the payment screen, the visitor book or the printer, changed before people stop seeing it, puts the right words in the right place.

                ## Milestones
                1. Five spots found where a mistake could really happen.
                2. A reminder of under twelve words for each.
                3. Signs readable by people with poor eyesight, in the languages your team uses.
                4. The set changed at least twice.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Five short reminders are in place where mistakes could happen, and the set has been changed at least twice."
                cadence: rolling
              tasks:
                - "Go through a normal day and note where people pay, post, print and let others in"
                - "Write one line for each spot"
                - "Print or draw the signs large and clear"
                - "Swap the reminders so people notice them again @recurring(monthly:16)"
            - name: Ten-minute lesson on passwords and sign-in codes
              description: |-
                ## Purpose
                Most people know that they should do better with passwords and feel a little ashamed, so start with help and not with rules. Ten minutes on a long, different password for each account, a password manager to remember them, a second step for signing in and never reading a code out to anyone covers what matters.

                ## Milestones
                1. A short lesson that shows the password tool or method your workplace approves.
                2. The second sign-in step checked on each person's main work account.
                3. A clear line on codes: nobody genuine will ring and ask for one.
                4. Help offered in private to anybody who is stuck.

                ## Notes
                If sign-in requests appear that you did not start, refuse them and report it. Have your IT person or provider confirm the local steps. Where a service offers a passkey, choose it before a password, because it cannot be given away on a fake page. Change a password when it may have leaked, not because a set date has come round.
              priority: high
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Everyone in the lesson has a second sign-in step on their main work account and can say what to do with an unexpected code."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Ask whoever runs your IT which password tool and second step they approve"
                - "Practise setting up both on a spare account"
                - "Give the lesson with time for people to do it on the spot"
                - "Offer a quiet half hour for anyone who needs help"
            - name: Practice calls for phone scams and copied voices
              description: |-
                ## Purpose
                Friendly callers from the bank, the IT desk or head office are harder to doubt than an email, and a voice can now be copied from a short recording. Teaching people to hang up, breathe and ring back on a number they already have works for all of these, whoever it sounds like.

                ## Milestones
                1. A role play of two minutes written, based on a real kind of call.
                2. A polite sentence for ending a call that everybody has practised aloud.
                3. A way agreed to confirm urgent requests that seem to come from the boss.
                4. The lesson given to everyone who answers a phone.

                ## Notes
                A genuine bank, supplier or colleague will not mind if you ring back.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Everyone who answers the phone has practised ending a call politely and ringing back on a known number."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write a short script for a pretend call from the bank or IT"
                - "Choose a polite sentence for hanging up"
                - "Practise the call in pairs, then swap"
                - "Ask the person in charge to tell everyone that they welcome being rung back"
            - name: Texts, QR codes and chat apps lesson
              description: |-
                ## Purpose
                Colleagues who are careful with email often trust a text, a parcel message or a square code on a parking machine. Ten minutes with real examples on a phone screen shows that the same two questions work everywhere: what does it want, and how can I check another way?

                ## Milestones
                1. Examples from at least three places, such as text, chat and a printed code.
                2. A demonstration of opening the official app or typing the address instead.
                3. A rule for work requests that arrive in private chat apps.
                4. The way to report from a phone shown and tried.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Everyone in the lesson has reported a practice text from their own or a shared phone."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Collect pictures of odd texts and chat messages from the team"
                - "Check how a suspicious text is reported where you live"
                - "Show how to look at a printed code's address before opening it"
                - "Agree what to do when a work request arrives in a private chat"
            - name: AI tools and work information lesson
              description: |-
                ## Purpose
                People paste things into AI tools because they want to do a good job, so a flat ban mostly hides it. A short lesson on which tools are approved, what must never be pasted in, such as customer details or passwords, and why every answer needs checking gives them a safe way to carry on.

                ## Milestones
                1. The approved tools and their limits confirmed with whoever runs IT or data protection.
                2. Three examples of what is fine to paste and three of what is not.
                3. A real example of a wrong AI answer shown.
                4. A way for people to ask for a tool they need.

                ## Notes
                Rules on personal data apply to AI tools too. Ask your data protection lead or adviser before you approve one.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Everyone in the lesson can name the approved tools and sort six examples into fine and never."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Ask people which AI tools they use already, with no blame attached"
                - "Write three fine and three never examples from your own work"
                - "Get them checked by whoever is responsible for data protection"
                - "Run the sorting game with the team and talk about the doubtful ones"
            - name: Safe sharing of files and links
              description: |-
                ## Purpose
                Many leaks are simply a link that anyone could open or an email sent to the wrong Sam. Showing people how to choose who can see a file, check the address line before sending and take access away again prevents a kind of mistake that needs no attacker at all.

                ## Milestones
                1. The sharing settings you want people to use shown on a real screen.
                2. A short pause before sending practised, with the address line read aloud.
                3. Old links with open access found and closed.
                4. A clear first step for something sent to the wrong person.

                ## Notes
                If somebody's personal details may have reached the wrong person, tell whoever is responsible for data protection the same day, because some countries allow only a few days to report it.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Everyone in the lesson has checked three files they shared and closed any link that was open too widely."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look up the safest sharing setting in the tools you use"
                - "Show how to see who can open a file"
                - "Ask each person to check three files they shared this year"
                - "Explain whom to tell if something goes to the wrong address"
            - name: Private work at home, on trains and in public
              description: |-
                ## Purpose
                Work now happens at kitchen tables, in waiting rooms and on the way home. A short lesson on screens that others can see, calls that others can hear, shared computers and public networks helps people protect customers without making them feel watched.

                ## Milestones
                1. Five real places where your people work listed.
                2. Simple advice for each, such as a screen turned away or a call moved.
                3. The approved way to connect away from the office explained by whoever runs IT.
                4. Shared homes and shared devices covered kindly.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "People who work away from the office can say how they keep screens, calls and devices private in two places they really use."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask the team where they worked outside the office last month"
                - "Write one piece of advice for each place"
                - "Ask IT which networks and connections are allowed"
                - "Share your own untidy example first, so others will share theirs"
            - name: Lost phone and laptop drill
              description: |-
                ## Purpose
                A lost phone reported in ten minutes is a nuisance, and one reported after three days can be a disaster. Teaching people to tell you first and search later, and checking that devices lock themselves and can be wiped from a distance, makes the difference before anything goes missing.

                ## Milestones
                1. One number to call that works outside office hours.
                2. Screen locks checked on every device used for work.
                3. Whoever runs IT able to lock or wipe a lost device, with proof from a test.
                4. Personal phones used for work covered by a clear, fair rule.

                ## Notes
                Tell people what a remote wipe would remove before you ever use it, above all on a personal phone.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Everyone knows the number to call, and a test shows that a lost device can be locked from a distance."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find out who can lock or wipe a device today and how long it takes"
                - "Ask everyone to check that their screen locks by itself"
                - "Put the lost device number where people can find it without their phone"
                - "Act out a pretend loss with one volunteer"
            - name: What strangers learn from your team's posts
              description: |-
                ## Purpose
                Names, job titles, holiday dates and a photo of a staff pass help a stranger sound like a colleague. Ten minutes looking at what a search shows about your own organisation, starting with yourself, lets people decide what to keep private without telling them not to enjoy being online.

                ## Milestones
                1. A ten-minute search done on your own name and your organisation.
                2. Three details found that would help someone pretend to be a colleague.
                3. Your website and social pages checked for passes, screens and travel dates.
                4. A simple guide on what to keep out of photos at work.

                ## Notes
                People's private accounts are their own. Offer advice, never inspections.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Risky details found on the organisation's own pages have been removed, and staff have a short guide to photos at work."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Search for your own name and job and note what a stranger would learn"
                - "Look through the organisation's photos for screens, passes and keys"
                - "Ask whoever runs your pages to take down anything risky"
                - "Write four lines on taking photos at work"
            - name: Visitors, desks and doors at work
              description: |-
                ## Purpose
                Holding the door is good manners, and it is also how strangers walk in. A friendly way to ask who somebody is visiting, a tidy desk at the end of the day and a place for keys and papers make a building safer without turning anybody into a guard.

                ## Milestones
                1. One friendly question agreed, such as "Can I help you find someone?"
                2. Visitors signed in, met and walked out again.
                3. Papers, keys and passes put away at the end of a normal day.
                4. Everyone told never to confront a person who makes them feel unsafe.

                ## Notes
                Personal safety comes first. Step back, call for help and use the emergency number if anybody seems threatening. Ask everybody the same friendly question, not only people who look out of place to you.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Everyone has practised one friendly question for strangers, and an end-of-day check found no loose keys, passes or private papers."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look round after closing and note what a visitor could pick up"
                - "Agree the friendly question and say it aloud together"
                - "Find a safe home for keys, passes and papers"
                - "Tell everyone whom to call if a visitor worries them"
            - name: How scammers use hurry, fear and kindness
              description: |-
                ## Purpose
                Scams come and go, but the feelings they press do not. Knowing how hurry, fear, authority, greed, curiosity and the wish to be helpful are used lets you explain in one minute why clever people are fooled, and takes the shame out of admitting it.

                ## Milestones
                1. Six feelings listed, each with a real example.
                2. Your own story of nearly being fooled ready to tell.
                3. Ten messages from your folder sorted by the feeling they use.
                4. A pause phrase chosen that the whole team can use.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Ten real messages are sorted by the feeling they use, and you have told one story of your own to a group."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Read an official guide to how fraudsters persuade people"
                - "Write down a time when you were nearly fooled"
                - "Sort ten saved messages by hurry, fear, authority, greed, curiosity or kindness"
                - "Choose a pause phrase, such as let me check and ring you back"
            - name: Teaching adults without slides
              description: |-
                ## Purpose
                Grown-ups remember what they did and said better than what was on slide fourteen. A question, a story, something to sort or practise and a clear next step fit into ten minutes, work in a kitchen as well as a meeting room, and need no screen at all.

                ## Milestones
                1. A ten-minute pattern written: question, story, practice, next step.
                2. Technical words swapped for everyday ones.
                3. One lesson given with no slides, and feedback asked for.
                4. A second version that improves on what people said.

                ## Notes
                Let people pass if they do not want to speak. It is hard to learn while you are embarrassed.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One lesson has been given without slides, and changed once because of feedback from at least three people."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Take one topic and write it as a question, a story and something to do"
                - "Give it to two colleagues and watch where they lose interest"
                - "Swap every technical word for one your neighbour would use"
                - "Ask three people what they will do differently tomorrow"
            - name: Asking what happened without blame
              description: |-
                ## Purpose
                The conversation after a mistake decides whether the next one is reported. Starting with thank you, asking what they saw and what made it convincing, and leaving out the word why helps you find the real cause, which is often a busy afternoon or a confusing system and not a careless person.

                ## Milestones
                1. Five open questions written that do not accuse.
                2. A practice conversation held with a friend playing the worried colleague.
                3. One real conversation held in private, with the cause written down.
                4. A change to the system or the lesson that came from it.

                ## Notes
                Somebody who has lost money or data may be badly shaken. Ask how they are first, and point them to support if they need it.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One conversation after a mistake or near miss has led to a written cause and one change that blames nobody."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write five questions that begin with what or how"
                - "Practise with a friend who pretends to have clicked a bad link"
                - "Hold the next real conversation in private, starting with thank you"
                - "Write down what made the trick believable that day"
            - name: Free security materials, your own lessons or a paid course
              description: |-
                ## Purpose
                Paid platforms can save time in a large organisation and feel like homework in a small one. Comparing free official material, lessons you make yourself and a paid course on time, cost, languages, accessibility and whether people would really use it stops you paying for a library nobody opens.

                ## Milestones
                1. Your must-haves listed, such as languages, phone access or proof of completion.
                2. Free material tried with one team first.
                3. Two paid options tested by people who would have to use them.
                4. A decision recorded, with the date to look again.

                ## Notes
                Start from the **Purchase decision** template. Ask what data the supplier keeps about your staff and where. Many paid courses can send fake scam emails to staff. Speak to HR before you use them, tell people that it happens, never name or punish anyone who clicks, and avoid cruel bait such as a bonus or a job loss.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A recorded decision compares free, home-made and paid lessons on the same points, and includes the views of at least three members of staff."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Write your must-have list, starting with who finds training hard to reach"
                - "Try one free official lesson with a small group"
                - "Ask two suppliers for a trial and let three colleagues judge it"
                - "Record the choice and what would make you change it"
            - name: Three measures of safer behaviour
              description: |-
                ## Purpose
                Completion rates tell you who pressed next. Counting things that people do, such as how many odd messages are reported, how quickly, and how many payment changes are checked by phone, tells you whether the teaching is changing anything, and three numbers are plenty.

                ## Milestones
                1. Three measures chosen that describe actions and not quiz scores.
                2. A starting figure for each.
                3. A plain way to collect them without naming individuals.
                4. Three months of figures recorded.

                ## Notes
                Start from the **Metrics log** template. More reports often mean that people trust you, not that things are getting worse.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "Three measures of what people do have a starting figure and three months of results, with nobody named."
                cadence: rolling
              tasks:
                - "Write down what you hope people will do differently"
                - "Choose three things you can count without extra software"
                - "Fill in this month's three numbers @recurring(monthly:5)"
                - "Stop collecting any number that nobody uses"
            - name: Security lessons that everyone can follow
              description: |-
                ## Purpose
                Training that needs a laptop, good eyesight, fluent reading and a quiet room leaves people out. Offering each lesson in at least two forms, such as spoken and written, with captions, large print, plain words and the languages your team speaks, is fair, and it makes the lesson better for everybody.

                ## Milestones
                1. Everyone asked, in private, what would make lessons easier to follow.
                2. Each lesson available in two forms or more.
                3. Captions, contrast and text size checked on anything shown on a screen.
                4. One lesson tried in a second language or with someone who uses assistive technology.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The next three lessons each exist in at least two forms, and people who asked for changes say that they can follow them."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Ask people privately what gets in the way of training for them"
                - "Turn one written lesson into a two-minute voice note or talk"
                - "Check captions, contrast and text size on one video"
                - "Have a native speaker read your translated lesson before you use it"
            - name: Replacing the dreaded yearly security course
              description: |-
                ## Purpose
                If everybody clicks through the yearly course with the sound off, it mostly produces certificates. Keeping what law, insurance or contracts really ask for, and swapping the rest for short lessons through the year, gives people their time back and gives you something they will remember.

                ## Milestones
                1. The true requirement found in writing, from the contract, insurer or regulator.
                2. The present course cut to what must be covered.
                3. Short lessons matched to each required topic.
                4. Approval from whoever answers for compliance before anything changes.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Whoever answers for compliance has approved a new plan in which every required topic is covered and the yearly course is shorter than before."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Ask what exactly must be taught, to whom, how often and who says so"
                - "Take the course yourself and time it"
                - "Match each required topic to a short lesson"
                - "Get written approval before you drop anything"
            - name: Security week that people enjoy
              description: |-
                ## Purpose
                One light-hearted week a year can reach people who skip every meeting. Many countries hold a cyber security month in October with free material to borrow, and a quiz with silly prizes, a lunch talk, a scam gallery and a drop-in desk for phone questions cost almost nothing.

                ## Milestones
                1. A week chosen that avoids your busiest time.
                2. One small thing planned for each day, with people from other teams helping.
                3. Something for people on shifts, off site or part time.
                4. A short look back at what people liked and what changed.
              priority: low
              deadlineOffsetDays: 90
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Five small activities took place in one week, reached people in every team and were followed by a written look back."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "Choose the week and ask two colleagues from other teams to help"
                - "Borrow free posters, quizzes or videos from your national agency"
                - "Plan something that night staff and part-timers can join"
                - "Write down the two ideas worth repeating next year"
            - name: Story session on what you would do
              description: |-
                ## Purpose
                Reading a short story aloud and stopping at the awkward moment gets people talking in a way that rules do not. The supplier rings in tears, the director texts from an airport, a stranger holds a box at the door: what would you do, and what would make it easier?

                ## Milestones
                1. Three short stories written from your own kind of work.
                2. A session of half an hour with six to twelve people.
                3. Different answers welcomed and compared with the rule.
                4. Two obstacles that people raised passed to someone who can remove them.
              priority: medium
              deadlineOffsetDays: 45
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "At least six people have talked through three stories, and two obstacles they raised have an owner."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write three stories of five lines, each stopping before the decision"
                - "Invite people from different teams for half an hour"
                - "Ask what would make the safe choice easier in each story"
                - "Send the obstacles to someone who can fix them"
            - name: Lesson built from a real near miss
              description: |-
                ## Purpose
                When something nearly goes wrong, everyone is listening for about a week. Telling the story quickly, with permission, without names and with credit to whoever spotted it, turns one person's scare into something the whole team will remember.

                ## Milestones
                1. The facts checked with whoever looks after IT.
                2. Permission from the people involved, and nothing that identifies them unless they wish it.
                3. The story told within two weeks, with one habit drawn from it.
                4. The cause fixed where it was a system and not a person.

                ## Notes
                If personal data, money or the law is involved, check with management or an adviser what may be shared, and when.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "One real near miss was shared with the whole team within two weeks, with permission, one habit and one fix."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose a recent near miss and check the facts"
                - "Ask the person who spotted it whether and how you may tell the story"
                - "Write it in ten lines with one habit at the end"
                - "Tell the team what has been changed because of it"
            - name: Home and family online safety session
              description: |-
                ## Purpose
                Care at home and care at work go together. An optional session on family accounts, children's games, fake parcel texts, romance scams and helping older relatives is often well attended, because it gives people something they want for themselves.

                ## Milestones
                1. Topics chosen by asking what people worry about at home.
                2. A session that is optional, friendly and open to questions.
                3. Free official guides for families and older people to take away.
                4. A list of where to get help with fraud, harassment or abuse online.

                ## Notes
                Do not look into anyone's private accounts or devices. If someone speaks of threats, blackmail or danger, point them to the police or a support service at once.
              priority: low
              frontmatter:
                mode: service
                output_kind: event-completion
                success_criteria: "One optional session has been held on topics staff chose, and everyone left with official guides and a list of where to get help."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Ask staff which online worry at home they would like help with"
                - "Choose three topics and one free guide for each"
                - "Write the list of local and national places that help"
                - "Hold the session at a time that parents and shift workers can manage"
            - name: Security basics for an owner with no IT person
              description: |-
                ## Purpose
                In a firm of three, the owner is the security team, usually late in the evening. A few hours to set the payment rule, the second sign-in step and a tested backup, then fifteen minutes a month with everyone round the table, is a realistic plan that does not need a department.

                ## Milestones
                1. The call-back rule, a second sign-in step and a tested backup in place, with help where needed.
                2. One outside person or company to call when something goes wrong, agreed in advance.
                3. Fifteen minutes a month spent on one habit with the whole team.
                4. The same rules followed by the owner, in plain sight.

                ## Notes
                Ask your accountant, trade body or small business support service whom they trust for IT help. Switch on automatic updates for every phone and computer as well.
              priority: medium
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "The payment rule, second sign-in step and tested backup are in place, an outside helper is named and two monthly sessions have been held."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Write down who you would call if every computer stopped working tomorrow"
                - "Turn on the second sign-in step for email and banking first"
                - "Restore one file from your backup to see that it works"
                - "Spend fifteen minutes on one habit with the whole team @recurring(monthly:13)"
            - name: Volunteers and trustees taught to spot scams
              description: |-
                ## Purpose
                Charities run on trust, shared laptops and people who give an evening a month. Short lessons that fit a committee meeting, rules that suit personal devices and a clear way to handle donor and client details protect the people you serve without frightening off the volunteers.

                ## Milestones
                1. The ways volunteers reach your email, files and donor lists written down.
                2. A ten-minute lesson held at a committee or volunteer evening.
                3. Access taken away when someone steps down.
                4. A trustee named who keeps the subject on the agenda.

                ## Notes
                Look for free help from your charity regulator, national cyber security agency or umbrella body.
              priority: medium
              frontmatter:
                mode: service
                output_kind: habit
                success_criteria: "Trustees and regular volunteers have had one short lesson, access for leavers has been removed and the subject is on the agenda each quarter."
                cadence: rolling
              tasks:
                - "List everyone who can open your shared email, files and donor records"
                - "Take away access from anyone who has stepped down"
                - "Give a short lesson at the next volunteer evening"
                - "Put one security question on the trustees' agenda @recurring(quarterly)"
            - name: Two-minute talks for staff without a desk
              description: |-
                ## Purpose
                Staff who spend the day on their feet in shops, kitchens, homes and on sites are often left out of training, and still answer phones, take cards, open doors and share a login. A short talk at the start of a shift, a picture by the till and a way to report from any phone reach them where an online course does not.

                ## Milestones
                1. The three likeliest tricks for each kind of work listed with the people who do it.
                2. A two-minute talk given at three shift starts, including a late one.
                3. A reporting route that works without a work email.
                4. Shared logins replaced or made safer with whoever runs IT.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every shift has had at least two short talks, and someone without a work email has made a report."
                cadence: rolling
              tasks:
                - "Ask people on each shift what strangers try on them"
                - "Write a talk of two minutes with one picture"
                - "Give the talk at the start of a shift @recurring(monthly:19)"
                - "Put the reporting number where staff take their breaks"
            - name: Payment scam practice for people who handle money
              description: |-
                ## Purpose
                Whoever can pay an invoice or change a salary account is a favourite target. A closer lesson for them on fake suppliers, changed bank details, urgent requests from the top and odd payroll emails, practised on paperwork like their own, is time better spent than a general course.

                ## Milestones
                1. Everybody who can pay, approve or change payment details listed.
                2. The call-back and two-person rules practised on a made-up example.
                3. A rule that nobody, including the boss, can skip a check because of hurry.
                4. The bank's official fraud number beside each screen.

                ## Notes
                Ask your bank and accountant what extra controls they offer and recommend.
              priority: high
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Everyone who can move money has practised a fake request, can show the call-back step and has the bank's official fraud number to hand."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "List everyone who can pay, approve or change bank details"
                - "Go through one fake supplier email together, step by step"
                - "Ask the boss to say in writing that checks may never be skipped for them"
                - "Talk through one new payment scam with the finance team @recurring(quarterly)"
            - name: Private session for directors and their assistants
              description: |-
                ## Purpose
                Senior people are busy, public and rarely told no, and their assistants are asked for odd favours in a hurry. Twenty minutes with each director and assistant, on impersonation, travel, personal email and how urgent requests will be confirmed, protects both and shows everyone that the rules apply to all.

                ## Milestones
                1. Twenty minutes held with each director and each assistant.
                2. A private way agreed to confirm that an urgent request is genuine.
                3. Work kept out of personal email and personal storage.
                4. One director seen following the reporting rule themselves.
              priority: medium
              frontmatter:
                mode: service
                output_kind: habit
                success_criteria: "Every director and assistant has had a private session and uses an agreed way to confirm urgent requests."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Ask an assistant what strange requests arrive in the director's name"
                - "Book twenty minutes with the person at the top first"
                - "Agree how urgent money or data requests will be confirmed"
                - "Ask a director to tell the team about a trick that was tried on them"
            - name: Less confident users taught with respect
              description: |-
                ## Purpose
                Somebody who says "I am no good with computers" has usually been made to feel that way. Sitting beside them, going at their speed, using their own device and their own tasks, and leaving them with a page of steps in large print builds a colleague who will ask before clicking.

                ## Milestones
                1. Everyone offered one-to-one help in private, so that nobody is singled out.
                2. Each person choosing the two things they most want to feel sure about.
                3. Steps written in their own words, with pictures.
                4. A friendly check a month later.

                ## Notes
                Never take over the mouse. People remember what their own hands did.
              priority: medium
              frontmatter:
                mode: service
                output_kind: knowledge
                success_criteria: "Everyone who asked for help has practised their two chosen tasks on their own and has a written page of steps."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Offer private help to the whole team, so that no one has to admit needing it"
                - "Ask each person which two things worry them most"
                - "Sit beside them while they do it and keep your hands off the keyboard"
                - "Write the steps together in large print"
            - name: Awareness lessons for a remote team
              description: |-
                ## Purpose
                With nobody at the next desk, there is no one to ask whether a message is real. Short recorded lessons, one open channel for odd messages and a known way to confirm a colleague's identity give a scattered team the same safety net as people who share an office.

                ## Milestones
                1. Each lesson recorded in under five minutes, with captions.
                2. One open channel where odd messages are posted as pictures and answered.
                3. A way agreed to check that a colleague is really who they say they are.
                4. Somebody able to answer reports in each main time zone, or a clear waiting time given.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three recorded lessons have been watched or read in every time zone, and questions about odd messages are answered within one working day."
                cadence: rolling
              tasks:
                - "Open the channel and post the first odd message yourself"
                - "Record one lesson on your phone in under five minutes"
                - "Post the month's short lesson with captions @recurring(monthly:12)"
                - "Agree how colleagues will confirm unusual requests from each other"
            - name: One stubborn habit changed by design
              description: |-
                ## Purpose
                When a lesson has been given three times and nothing has changed, the problem is probably not knowledge. Watching how the work is really done, finding what makes the safe way slow and changing the tool, the timing or the default often does what a fourth lesson cannot.

                ## Milestones
                1. One habit chosen, with figures that show it has not moved.
                2. Three people watched doing the real task, with permission.
                3. The obstacle removed or made smaller.
                4. The figures checked again after two months.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "One habit has figures from before and after a change to the tool, timing or default, with a note on whether it worked."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Choose the habit that your own numbers say is stuck"
                - "Ask three people to show you how they really do it"
                - "Write down what makes the safe way slower"
                - "Change one thing and count again after two months"
            - name: Half-page security report for the owner or board
              description: |-
                ## Purpose
                Owners and boards need to know whether the risk is going down and what you want from them, not how many videos were watched. Half a page with three numbers, one story, one worry and one request keeps their support alive and gets decisions made.

                ## Milestones
                1. A half-page layout agreed: three numbers, one story, one worry, one request.
                2. Figures explained in words, with no jargon.
                3. Two reports sent, with a decision recorded after each.
                4. Names of individuals kept out.
              priority: low
              frontmatter:
                mode: operating
                output_kind: deliverable
                success_criteria: "Two half-page quarterly reports have each ended with a recorded decision from the owner or board."
                cadence: rolling
              tasks:
                - "Ask the owner or chair what they most want to know"
                - "Draft the half page from your latest figures"
                - "Ask the agent to shorten your draft to half a page, then check every figure"
                - "Write this quarter's report and send it @recurring(quarterly)"
            - name: Training evidence for customers, insurers and auditors
              description: |-
                ## Purpose
                Contracts, insurance forms and certifications often ask you to show that staff are trained. A tidy set with the plan, the lessons, the attendance record and the changes you made turns a week of searching into one email, and keeps you from claiming more than you really do.

                ## Milestones
                1. The exact wording of each requirement collected.
                2. Evidence matched to every line, with gaps marked honestly.
                3. Individual names hidden from anything sent outside.
                4. A yearly date to refresh the set.

                ## Notes
                Start from the **Compliance control** template. Answer insurers' and customers' questions exactly and truthfully, and ask a broker or adviser when a question is unclear.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One folder matches each outside requirement to dated evidence, marks the gaps and contains no personal results."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Collect every question you have been asked about staff training"
                - "Match the plan, lessons and attendance record to each one"
                - "Write down the gaps and when they will be closed"
                - "Refresh the evidence folder and remove old personal data @recurring(yearly)"
            - name: Asking whether people would own up
              description: |-
                ## Purpose
                A safe workplace is not one where nobody makes mistakes, but one where people say so within minutes. A few anonymous questions once a year, on whether they would report a mistake, what would stop them and whether they know how, tell you what no computer can.

                ## Milestones
                1. Three or four anonymous questions that can be answered in a minute.
                2. Results compared between teams only where groups are large enough to hide individuals.
                3. The most common reason for staying silent shared openly.
                4. One visible change made because of it.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "An anonymous yearly check has named the main reason people would stay silent, and one visible change has followed."
                cadence: cyclic
              tasks:
                - "Write three questions, starting with would you tell someone"
                - "Promise that answers are anonymous, and make sure that they are"
                - "Run the yearly check and share the results with everyone @recurring(yearly)"
                - "Make one change that people can see within a month"
---

# Security Awareness Training

Security awareness is a few plain habits, practised often, in a place where people feel safe saying that something looks wrong or that they have made a mistake. This area is for whoever has ended up teaching them: an owner, an office manager, a charity trustee, or someone in HR or IT. It starts with quick wins that cost nothing (five habits, one place to report, a call-back rule, a ten-minute talk), then the monthly routine, short lessons on single topics, the skills of teaching adults, the choices about materials and measures, events, the needs of different teams, and finally reports, evidence and habits that will not budge.

What repeats is a five-minute lesson and a short scam note each month, a weekly thank-you to people who report, a monthly check that new starters were taught and a quarterly look at what was reported. The Purchase decision, Metrics log and Compliance control templates pair with the projects that name them. Check anything that changes a system, a contract or a policy with your IT provider, HR or a qualified adviser first. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
