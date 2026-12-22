---
id: life-admin.emergency-document-binder
name: Emergency Document Binder
description: "One place that tells a helper what to do if you are suddenly ill: contacts, medicines, key papers, bills, keys and clear first steps, with a tested copy and a routine that keeps it current."
category: personal
version: 1.0.0
tags: [life-admin, emergency-document-binder, everyone, parent, retiree, emergency-planning, documents, contacts, living-alone, medicines]
author: Aurum Technology
starter_structure:
  templates:
    - monthly-budget-bills
    - operational-checklist
    - purchase-decision
    - trip
  pillars:
    - name: Life Admin & Paperwork
      emoji: "🗂️"
      description: "The paperwork that runs a life: identity documents, contracts and renewals, tax returns, wills and powers of attorney, records and filing, and the annual admin sweep nobody enjoys but everyone needs."
      pillarFrontmatter:
        review_cadence: monthly
      areas:
        - name: Emergency Document Binder
          description: "Assembling the key documents, contacts, account details and instructions someone would need if you were suddenly ill or in an emergency."
          projects:
            - name: One-page sheet for a sudden emergency
              description: |-
                ## Purpose
                Picture a neighbour in your kitchen while an ambulance waits outside. They need five things fast: your full name and date of birth, who to ring, what you take, what you are allergic to and who depends on you. One page on the fridge or by the door gives them all five.

                ## Milestones
                1. One page written in large, clear handwriting or type.
                2. Two people to ring, with their numbers and how they know you.
                3. Medicines, allergies and conditions in one short line each.
                4. Anyone who depends on you, including animals, named at the bottom.

                ## Notes
                This sheet is the heart of the whole binder. If you only ever do one project here, do this one, and ask a pharmacist or doctor to look over the health lines.

                Before you start: this plan is general information to help you organise your own affairs. It is not legal advice, and following it does not make anyone your lawyer. Rules differ between countries and change often, so check decisions that matter, and anything you sign, with a qualified lawyer or the official authority in the country concerned.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page emergency sheet is up where a visitor would see it, and one other person knows it is there."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write your full name, date of birth and two people to ring"
                - "Add your medicines, allergies and conditions in a line each"
                - "Write down who depends on you, including any animals"
                - "Put the page on the fridge or inside the front door"
            - name: Emergency details on a locked phone
              description: |-
                ## Purpose
                Strangers cannot open your phone, but most smartphones can show health details and emergency contacts without the passcode. It takes ten minutes to fill in and costs nothing. Ambulance crews and hospital staff may look there when you cannot speak.

                ## Milestones
                1. The emergency or medical section of your phone found.
                2. Conditions, allergies, medicines and two contacts filled in.
                3. The setting that shows it on the locked screen switched on.
                4. A friend shown how to reach it on your phone.

                ## Notes
                Anyone who picks up the phone can read this page, so share only what a helper needs. Search your phone maker's help pages for medical or emergency information.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A friend holding your locked phone can find your emergency contacts and health details in under a minute."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Search your phone's settings for emergency or medical information"
                - "Fill in contacts, allergies, medicines and conditions"
                - "Lock the phone and ask a friend to find the page"
                - "Read the page through and correct anything old @recurring(yearly)"
            - name: Wallet card for when your phone is dead
              description: |-
                ## Purpose
                Phones run flat, break or stay in the taxi. A small card behind your bank card still works, and so does a note in a school bag or a coat pocket. Cut one from a cereal box if you like, because what matters is that it is on you.

                ## Milestones
                1. A card with your name and two contacts written on it.
                2. One health line that a first responder must know.
                3. The card in the bag or wallet you carry most days.
                4. A second card made for anyone at home who has no phone.

                ## Notes
                Leave your home address off the card if you carry your keys in the same bag.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Everyone in your home carries a card with a name, two contacts and any urgent health line."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Cut a card to the size of a bank card"
                - "Write your name, two contacts and one urgent health line"
                - "Put it behind the card you use most"
                - "Make one for each child or older person at home"
            - name: Medicines, allergies and conditions list
              description: |-
                ## Purpose
                Under stress, even you may forget the name of a tablet you take every morning. A written list with names, strengths and times saves a doctor from guessing. Include what you buy without a prescription, such as painkillers, vitamins and herbal teas.

                ## Milestones
                1. Every medicine listed with its name, strength and time of day.
                2. Things bought without a prescription added.
                3. Allergies written with what happens when you react.
                4. The list looked over by a pharmacist, nurse or doctor.

                ## Notes
                Copy names from the box and not from memory. Never change what you take because of this list; ask your clinician first.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A dated list of medicines, allergies and conditions has been checked by a pharmacist or clinician and is in the binder."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Put every medicine box on the table and copy the names and strengths"
                - "Add anything you buy without a prescription"
                - "Write each allergy and what happened the last time"
                - "Ask a pharmacist to look over the list on your next visit"
            - name: Person who would open the binder
              description: |-
                ## Purpose
                A binder only works if someone knows it is theirs to open. Choose a person who is calm, near enough to help and happy to deal with forms. It can be a partner, a sister, a friend or a neighbour, and you need a second one in case the first is away.

                ## Milestones
                1. One main person and one backup chosen.
                2. Both asked, and both have said yes.
                3. What you are asking for, and what you are not, made clear.
                4. Each of them able to get into your home.

                ## Notes
                Being the binder person gives nobody the legal right to act for you. That needs separate papers, so ask a lawyer or advice service what applies where you live.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Two people have agreed to use your binder if needed, and both know how to get into your home."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down three people who stay calm when things go wrong"
                - "Ask your first choice, and tell them exactly what it involves"
                - "Ask a second person to be the backup"
                - "Agree how each of them would get in"
            - name: Instructions for the first two days
              description: |-
                ## Purpose
                The first two days are about small urgent things: a child at the school gate, a dog that has not been fed, a shift nobody has cancelled. Write them as short steps in the order they matter. Your helper can then act without ringing ten people to ask.

                ## Milestones
                1. People and animals who need care within hours listed first.
                2. Work, school and appointments to cancel listed next.
                3. Home jobs such as heating, windows and food in the fridge noted.
                4. Things that can wait written under their own heading.

                ## Notes
                Write for someone who has never been in your home. Say which cupboard and which key, not just 'the usual place'.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A helper could follow one page and cover people, animals, work and home for two days without asking you anything."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Think through an ordinary weekday and note who relies on you by the hour"
                - "Write the steps for the first evening"
                - "Add the calls to make the next morning"
                - "List what can safely wait a week"
                - "Ask the agent to turn your notes into short numbered steps, then correct them"
            - name: Where everything lives, on one sheet
              description: |-
                ## Purpose
                Most homes already hold the papers that matter, scattered between a drawer, a shoebox and an inbox. You do not need to move them yet. A sheet that says what exists and where it is gives you most of the benefit in one evening.

                ## Milestones
                1. Ten important papers listed.
                2. The place of each one written so that anyone could find it.
                3. Missing papers marked with a question mark.
                4. The sheet at the front of the binder.

                ## Notes
                Write 'I do not have this' where that is true. A clear no saves a helper hours of looking. This page would help a thief as much as a helper, so keep it inside the closed binder and not on the fridge.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One sheet names ten important papers and says exactly where each one is, with the missing ones marked."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List the ten papers you would panic about losing"
                - "Write the room, drawer or folder beside each one"
                - "Put a question mark beside anything you cannot find"
                - "Place the sheet at the front of the binder"
            - name: Any folder and one fixed place
              description: |-
                ## Purpose
                Buying the perfect binder is a good way to put this off. An old school folder, a big envelope or a shoebox will do for a year. What matters is that it has one place, that it goes back there, and that two people know where that is.

                ## Milestones
                1. A folder, envelope or box chosen from what you already have.
                2. One dry, easy place picked for it.
                3. Your name and the words emergency papers on the front.
                4. Two people told where it lives.

                ## Notes
                Avoid the loft, the cellar and the shelf above the cooker. Think about who visits your home, too, and keep it out of plain sight if you need to.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The binder has a labelled cover and a fixed place, and two people can say where that is."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find a folder, large envelope or box you already own"
                - "Choose a dry place that a helper could reach"
                - "Label it and put your one-page sheet inside"
                - "Tell two people where it is"
            - name: What stays out of the binder
              description: |-
                ## Purpose
                Everything in one place is useful to a helper and to a thief. Decide now what never goes in: card PINs, passwords, full card numbers and signed blank forms. For those, the binder says where to look or who to ask, and nothing more.

                ## Milestones
                1. A short list of things that never go in the binder.
                2. Each one replaced by a line saying who can help or where it is.
                3. Account numbers shortened to the last few digits.
                4. Anything risky already in the folder taken out.

                ## Notes
                Your bank can tell you what is safe to write down. Sharing a PIN can break its rules and leave you with the loss.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "The binder holds no PINs, passwords or full card numbers, and a written rule at the front says so."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write a short list of things that never go in the binder"
                - "Go through the folder and take out anything on that list"
                - "Shorten account numbers to the last few digits"
                - "Read your bank's advice on sharing PINs and passwords"
            - name: Paper, digital or both decision
              description: |-
                ## Purpose
                Paper works in a power cut and needs no password. Digital copies survive a fire and reach a sister in another city. Many people keep a thin paper folder and a digital copy of the pages that are hard to replace. The best choice is the one your helpers will really use.

                ## Milestones
                1. Your two helpers asked which one they would find easier.
                2. The risks at your home, such as flood, theft or shared rooms, listed.
                3. Paper, digital or both chosen, with one reason.
                4. The place for the main version fixed.

                ## Notes
                Whatever you choose, keep the one-page sheet on paper.
              priority: medium
              deadlineOffsetDays: 30
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "You have chosen paper, digital or both, and your helpers have said they could use it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask your helpers whether they would sooner open a folder or a file"
                - "List what could go wrong at home: fire, flood, theft, shared space"
                - "Choose one main version and note the reason"
                - "Decide which pages need a second form"
            - name: Contacts page in calling order
              description: |-
                ## Purpose
                Who should hear first, and who would be hurt to hear last? A long address book does not answer that. Ten names in calling order, with a few words on each, spare your helper from guessing and let them share the calls out.

                ## Milestones
                1. Ten people or fewer listed in the order to ring them.
                2. How each one is linked to you written beside the name.
                3. One person marked who can tell everyone else.
                4. Numbers checked against your phone, not remembered.

                ## Notes
                Note anyone who should not be told, or not yet. That can matter as much as the list itself.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page list gives up to ten contacts in calling order, with a checked number and a link to you for each."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write the first three people you would want told"
                - "Add doctor, work, school, landlord or carers as they apply"
                - "Copy each number from your phone"
                - "Mark the one person who could pass the news on"
            - name: Copies of your identity papers
              description: |-
                ## Purpose
                Copies of a passport, an identity card or a birth certificate do not replace the originals. They do hold the numbers and dates that make replacing them much quicker. One evening with a phone camera or a library copier covers the lot.

                ## Milestones
                1. A copy of each identity paper you hold.
                2. Papers for children and anyone you care for included.
                3. The word copy and the date written across each page.
                4. The place of each original noted on the back.

                ## Notes
                Ask the issuing office before you laminate an original, because that can spoil some documents. A few papers, such as military cards in some countries, may not be copied, so read what is printed on them. If you use a phone, move the photos to locked storage and delete them from your gallery.
              priority: medium
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The binder holds a dated copy of every identity paper in the household, with the place of each original noted."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Gather passports, identity cards, birth certificates and residence papers"
                - "Copy or photograph both sides of each one"
                - "Write copy and the date across each page"
                - "Note where the original is kept"
            - name: Bills page someone else could follow
              description: |-
                ## Purpose
                Rent, heating, phone and insurance stay due while you are in a hospital bed. Someone who wants to help needs to know what must be paid, when, and which payments leave by themselves. They do not need your bank card for that, only a clear page.

                ## Milestones
                1. Every regular payment listed with its rough date.
                2. Payments that leave by themselves marked apart from ones you make.
                3. The three that would hurt most if missed put at the top.
                4. The company to ring for each one, with your customer number.

                ## Notes
                Start from the **Monthly budget and bills** template. If money is short, a free debt advice service can tell you which bills come first where you live.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One page shows every regular bill, how it is paid, who to ring and which three matter most."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look through last month's bank statement for regular payments"
                - "Mark the ones that leave your account by themselves"
                - "Put rent or mortgage, heating and insurance at the top"
                - "Add the phone number and your customer number for each company"
            - name: Income that must keep coming in
              description: |-
                ## Purpose
                Wages, pensions and benefits can stop if a form is not sent or a visit is missed. A page that says who pays you, on which date and what they must be told lets a helper make the right call in the first week. That call can protect the rent.

                ## Milestones
                1. Every source of income listed with its usual date.
                2. What each one needs to hear if you fall ill noted.
                3. Your staff, pension or claim number written beside it.
                4. The forms that only you can sign marked.

                ## Notes
                Rules on sick pay and benefits differ and can have short time limits. Ask your employer, the benefits office or an advice service what applies to you.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One page lists each source of income, its payment date, who to tell if you are ill and the number to quote."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List every payment that comes in and its usual date"
                - "Ask your employer or pension provider what they need if you are ill"
                - "Write your staff, pension or claim number beside each one"
                - "Mark anything that only you can sign for"
            - name: Insurance policies on one page
              description: |-
                ## Purpose
                Insurance only helps if someone knows that it exists. Health, home, travel, life and work cover are often sold separately, and a policy can go unclaimed because nobody knew to ask. One page with the insurer, the policy number and the claims line fixes that.

                ## Milestones
                1. Each policy listed with the insurer and policy number.
                2. The claims phone number beside each one.
                3. What it covers written in one plain sentence.
                4. Cover that comes with a job, a union or a bank account added.

                ## Notes
                If you cannot tell what a policy covers, ask the insurer now and write the answer down. It is a hard question to ask from a hospital bed.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One page lists every policy you have, what it covers in one sentence and which number to ring to claim."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Search your email for the words policy and renewal"
                - "Write the insurer, policy number and claims line for each one"
                - "Ask your employer, union or bank what cover you have through them"
                - "Write one plain sentence on what each policy covers"
            - name: Home page with keys, alarm and landlord
              description: |-
                ## Purpose
                Somebody may need to get in, feed a cat, turn off the water or let an engineer through the door. A page about the home answers the dull questions that cost hours. Think of it as notes for a house-sitter who has never met you.

                ## Milestones
                1. Who holds spare keys written down.
                2. Landlord, building manager or housing office contact noted.
                3. Where to turn off water, power and gas described or photographed.
                4. Alarm, bin days and odd habits of the home explained.

                ## Notes
                Keep alarm codes in your sealed envelope or with your key holder, not on this page. Leave gas and electrical faults to the supplier's emergency line or a qualified person. Write at the top of the page: if you smell gas, touch no switches, get out and ring the emergency line from outside.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A helper with this page could get in, turn off the water and reach your landlord or building manager."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down who has a spare key today"
                - "Photograph the water, power and gas shut-off points"
                - "Add the landlord, building manager or trusted repair contact"
                - "List the odd things about your home that a visitor would not guess"
            - name: Pointer page for legal papers
              description: |-
                ## Purpose
                Wills, powers of attorney and advance care papers are no use if nobody knows where they are. This page does not copy them. It says whether each one exists, who holds the original and who is named in it, so the right person can be called at once.

                ## Milestones
                1. Each legal paper marked as done, not done or not needed.
                2. The holder of each original named with a phone number.
                3. The people named to act for you listed.
                4. One missing paper chosen to sort out next.

                ## Notes
                A lawyer or a free advice service can tell you which papers are used where you live. Names and rules differ between countries.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page guide says which legal papers exist, who holds each original and who is named to act."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List your will, any power of attorney and any advance care paper"
                - "Mark each one as done, not done or not needed"
                - "Write down who holds the original and their number"
                - "Choose the most useful missing paper and note your first step"
            - name: Way in to accounts without sharing passwords
              description: |-
                ## Purpose
                Handing over your passwords is risky and often against the rules of the account. Safer routes exist. Some password managers let a chosen person ask for access after a waiting time, some banks let you add an approved helper, and a sealed envelope can hold a phone passcode, though never a bank PIN or bank password.

                ## Milestones
                1. The five accounts a helper might really need named.
                2. One approved route chosen for each of them.
                3. Your main email and phone passcode covered, because other accounts depend on them.
                4. The route tested, or explained face to face.

                ## Notes
                Ask your bank what it offers for helpers. Never put passwords in an email or a text message.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Each of your five key accounts has a safe, approved way for a named person to get help or access."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List the five accounts a helper would need most"
                - "Look for an emergency access feature in your password manager"
                - "Ask your bank how a trusted person can be added"
                - "Write each route down without writing any password"
            - name: Work page for a sudden absence
              description: |-
                ## Purpose
                Your manager needs one call, and someone needs to know which number to ring. Add the shifts, deadlines or lessons that cannot wait and who could cover them. It protects your job, your sick pay and the people who were counting on you that day.

                ## Milestones
                1. The number to call for sickness written down.
                2. What your workplace needs to hear, and by when, noted.
                3. One colleague named who knows your work.
                4. Work equipment or keys at home listed.

                ## Notes
                Keep client names and private work details off the page. Ask your manager if you are not sure what you may write down.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A helper could report your absence correctly and pass on the urgent work with one phone call."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find the sickness reporting number for your workplace"
                - "Write what they need to know and how soon"
                - "Name a colleague who could cover the urgent things"
                - "List any keys, laptop or uniform that belongs to work"
            - name: Second copy in another place
              description: |-
                ## Purpose
                One fire, flood or burglary can take the binder and everything it describes. A second copy with a trusted person, or in locked digital storage, means a bad day does not become a lost year. Choose somewhere that would not be hit by the same event.

                ## Milestones
                1. The pages worth a second copy chosen.
                2. A place outside your home agreed.
                3. The copy sealed, or locked with a password.
                4. The date of the copy written in the main binder.

                ## Notes
                Send digital copies only through storage that needs a password, never as open email attachments.
              priority: high
              deadlineOffsetDays: 75
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A dated second copy of the key pages is kept outside your home and can be opened by one named person."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose the pages that would be hardest to replace"
                - "Ask a trusted person, or pick locked digital storage"
                - "Seal or lock the copy and hand it over"
                - "Write where it is and the date in the main binder"
            - name: Front pocket and a monthly ten minutes
              description: |-
                ## Purpose
                Binders go out of date one page at a time. A pocket at the front catches every new letter, card or number that belongs inside, and ten minutes a month puts them where they go. Little and often beats a grand tidy that never comes.

                ## Milestones
                1. A pocket or envelope fixed inside the front cover.
                2. New papers dropped in during the week.
                3. One page corrected or added each month.
                4. The date of the last change written on the cover.

                ## Notes
                If a month goes by untouched, do the next one and move on. Nobody is marking it.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The front pocket has been emptied and one page updated in each of the last six months."
                cadence: rolling
              tasks:
                - "Fix an envelope inside the front cover"
                - "Drop in any new letter, card or number that belongs there @recurring(weekly:fri)"
                - "Empty the pocket and update one page @recurring(monthly:8)"
                - "Write the date of the last change on the cover"
            - name: Contacts and medicines check each quarter
              description: |-
                ## Purpose
                Phone numbers and doses change more often than anything else in the binder, and they are what a helper needs first. Five minutes every three months on just these two pages keeps the most urgent part right. Leave the rest for the yearly refresh.

                ## Milestones
                1. A quarterly reminder in place.
                2. Each number on the contacts page still correct.
                3. The medicines list matched to the boxes in your home.
                4. The same changes made on the fridge sheet, the phone and the card.

                ## Notes
                Ask your pharmacist if a name or strength on the box has changed and you do not know why.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The contacts and medicines pages have been checked in four quarters running, with the date noted each time."
                cadence: rolling
              tasks:
                - "Put the contacts and medicines pages at the front"
                - "Compare both pages with your phone and your medicine boxes @recurring(quarterly)"
                - "Copy any change to the fridge sheet, phone and wallet card"
                - "Write the date at the top of each page"
            - name: Yearly binder refresh and shred
              description: |-
                ## Purpose
                Once a year, sit down with the whole binder and a pot of something warm. Read each page as if you were the helper, replace what is stale and destroy what is old. An hour a year is a fair price for a folder that people can trust.

                ## Milestones
                1. Every page read and dated.
                2. Old pages replaced, and the old versions shredded or cut up.
                3. Missing pages listed for the months ahead.
                4. The second copy updated on the same day.

                ## Notes
                Start from the **Operational checklist** template. No shredder? Tear papers small and split them between two bins, or ask whether your bank or library offers shredding.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The whole binder and its second copy have been read and refreshed within the past twelve months."
                cadence: cyclic
              tasks:
                - "Choose the month when you have most time at home"
                - "Read every page as if you were the helper @recurring(yearly)"
                - "Replace stale pages and destroy the old ones"
                - "Update the second copy on the same day"
            - name: Expiry dates page with a monthly glance
              description: |-
                ## Purpose
                An expired passport or a lapsed policy always turns up at the worst moment. One page with every end date, in order, lets you see the next one coming. Look at it once a month and nothing important runs out behind your back.

                ## Milestones
                1. Every document and policy with an end date listed in date order.
                2. How long each renewal usually takes noted from official pages.
                3. A start-by date worked out for each one.
                4. A monthly glance kept for six months.

                ## Notes
                Include medicines you keep for emergencies, such as an allergy pen. Your pharmacist can tell you how to replace and return old ones.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "A dated list shows every expiry in order, and nothing on it has lapsed in the past six months."
                cadence: rolling
              tasks:
                - "Write down the end date of each card, permit, policy and licence"
                - "Sort the list so that the next one is at the top"
                - "Look at the next three dates and start any renewal due @recurring(monthly:19)"
                - "Add new documents the day they arrive"
            - name: Digital copy that really opens
              description: |-
                ## Purpose
                Files on an old drive or a forgotten account are only copies until you try to open them. Four times a year, open three files at random on a different device that you trust. If they open and you can read them, the backup is real.

                ## Milestones
                1. One clear folder with sensible file names.
                2. A password that a named helper can reach when needed.
                3. Three files opened on another device each quarter.
                4. A second storage place for the most important files.

                ## Notes
                Never open identity papers on a shared or public computer, and delete any download after the test. If a file needs an app that you no longer have, save it again in a common format such as PDF.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three random files from the digital copy have opened on another device in each of the last four quarters."
                cadence: rolling
              tasks:
                - "Name the files so that a stranger would understand them"
                - "Open one file on another device you trust, then delete the download and sign out"
                - "Open three random files from the backup @recurring(quarterly)"
                - "Replace any scan that is blurred, cut off or out of date"
            - name: Binder handover evening
              description: |-
                ## Purpose
                Explaining the binder in person takes an hour and saves days of confusion. Invite your helper, make some food and turn the pages together. They will ask things you never thought to write down, and those questions are the best part.

                ## Milestones
                1. A date agreed with your main helper.
                2. Each page read together.
                3. Their questions written down and answered on the page.
                4. Keys and entry to the home tried out for real.

                ## Notes
                Let them say what worries them, too. Some people are happy to make calls but not to deal with money, and it is good to know that now.
              priority: high
              deadlineOffsetDays: 75
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Your main helper has read the binder with you, tried the key and told you what they would do first."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Invite your helper and tell them it will take about an hour"
                - "Turn the pages together and write down every question"
                - "Ask them to try the spare key and the alarm"
                - "Ring them for a short refresher and tell them what changed @recurring(yearly)"
            - name: What a hospital will ask your family
              description: |-
                ## Purpose
                Hospitals tend to ask the same things: name, date of birth, medicines, allergies, past operations, who to call and what the person would want. Your family may be asked in a corridor at midnight. Learning the usual questions helps you put the answers on one page.

                ## Milestones
                1. The usual questions gathered from a nurse, a doctor or a hospital website.
                2. Your own answers written beside them.
                3. Gaps, such as dates of operations, filled where you can.
                4. One relative or friend shown the page.

                ## Notes
                Rules on what staff may tell relatives differ. Ask your clinic how to record who they may speak to about you.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A one-page question and answer sheet covers what a hospital usually asks, and one person close to you has read it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look at your local hospital's website for what to bring and what they ask"
                - "Ask a nurse or doctor you know what families struggle to answer"
                - "Write your own answers on one page"
                - "Ask your clinic how to record who they may speak to"
            - name: What banks allow when a customer is ill
              description: |-
                ## Purpose
                Banks normally will not talk to your sister, however kind she is, unless you have set something up first. Some let you name a helper with limited powers, and they can tell you which legal papers they accept. One call while you are well can save a locked account later.

                ## Milestones
                1. Your bank's page on helping someone with their money read.
                2. The options for adding a trusted person listed.
                3. The limits of each option understood.
                4. One option chosen, or a clear decision to wait.

                ## Notes
                Give access only to someone you trust with every coin, and ask how to take it away again.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can explain how a named person could help with your account, what they could do and what they could not."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Search your bank's website for help with managing someone's money"
                - "Ask what a helper could do and what they could not"
                - "Ask which legal papers the bank accepts, and how long it takes"
                - "Add what you learned to your bills page"
            - name: Who can decide for you by law
              description: |-
                ## Purpose
                People often assume that a husband, a wife or a grown-up child can decide everything. In many places being next of kin gives them less say than they think, above all with money. Find out how it works where you live, so your binder names the right person.

                ## Milestones
                1. The official page on who can decide for an adult found.
                2. The difference between health and money decisions noted.
                3. The papers that give someone the right to act listed.
                4. A decision made on whether you need those papers.

                ## Notes
                This is a starting point, not legal advice. The paper may be called a lasting, enduring, continuing or durable power of attorney. You can only sign it while you still understand it, so do not leave it until you are ill. A lawyer, a notary or a free advice service can explain the rules where you live.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A short note says who could make health and money decisions for you today, and what paper would change that."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look up who may decide for an adult who cannot, where you live"
                - "Write one line on health decisions and one on money"
                - "Name the person you would want for each"
                - "Ask an advice service what paper would make that official"
            - name: Fire and water protection for the papers
              description: |-
                ## Purpose
                Water from a burst pipe can ruin a drawer of papers in minutes, and smoke gets everywhere. A zipped plastic bag and a high shelf cost almost nothing. A fire-rated box or pouch is worth thinking about if you hold originals that would be hard to replace.

                ## Milestones
                1. The originals that would be hardest to replace named.
                2. The most likely risk in your home chosen: water, fire or theft.
                3. Free fixes done first.
                4. A choice made on whether to buy anything.

                ## Notes
                Start from the **Purchase decision** template. Read the rating on the label: paper and memory sticks are damaged at different temperatures, and a small box can simply be carried away.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Your hardest papers to replace are in a sealed bag, off the floor, and you have decided whether to buy a rated box."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Name the five originals that would be hardest to replace"
                - "Put them in a zipped bag on a shelf above floor level"
                - "Compare two boxes or pouches on fire rating, water rating and size"
                - "Write down your decision and the reason"
            - name: Who sees which pages
              description: |-
                ## Purpose
                Not everyone needs to see everything. A neighbour needs the key and the cat, not your debts. Sort the pages into open, helper only and sealed, and you can be generous with the first group while keeping the rest private.

                ## Milestones
                1. Each page marked as open, helper only or sealed.
                2. Private pages in an envelope, signed across the seal.
                3. Your helpers told when they may open it.
                4. A date chosen to look at the envelope again.

                ## Notes
                Health and money pages about other people belong to them as well. Ask before you add their details.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Every page is marked open, helper only or sealed, and your helpers know when the envelope may be opened."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Lay the pages out and sort them into three piles"
                - "Put the private pile in an envelope and sign across the seal"
                - "Write on the front who may open it and when"
                - "Tell your helpers which pages are open to them"
            - name: Grab-and-go copy for leaving home fast
              description: |-
                ## Purpose
                Leaving home in ten minutes is no time to look for papers. A thin waterproof pouch with copies, contacts, a little cash and a list of medicines can sit in the bag you would pick up anyway. Floods, storms and wildfires that give you a little warning are where it earns its place.

                ## Milestones
                1. A pouch or zipped bag with copies of the key pages.
                2. Contacts on paper, including one person who lives far away.
                3. A little cash and a spare charging cable, if you can manage it.
                4. Everyone at home able to say where it is.

                ## Notes
                Follow your local emergency service's advice on what to take and when to go. If your home is on fire or you smell gas, get out at once and leave the pouch. No paper is worth stopping or going back for.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A light, waterproof pouch with key copies and contacts is near the door, out of sight, and everyone at home knows where."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose a zipped bag or pouch you already have"
                - "Add copies of identity papers, contacts and the medicines list"
                - "Keep it near the way out, where visitors cannot see it"
                - "Replace old copies and check the cash and cable @recurring(yearly)"
            - name: Ten-minute test with a friend
              description: |-
                ## Purpose
                Instructions that seem clear to you can be a riddle to someone else. Give a friend the binder, a timer and five questions, then sit on your hands. Where they get stuck is exactly where a real helper would.

                ## Milestones
                1. Five questions written that a helper would face.
                2. A ten-minute test run without any hints from you.
                3. Every place they got stuck written down.
                4. Those pages rewritten in the same week.

                ## Notes
                Good questions include: who do I ring first, are there any allergies, who feeds the dog, which bill is next and where is the key?
              priority: medium
              deadlineOffsetDays: 90
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "A friend answered at least four of your five questions from the binder alone within ten minutes."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write five questions a helper would face on the first day"
                - "Ask a friend for ten minutes and start the timer"
                - "Note where they hesitate, and do not help"
                - "Rewrite the pages that slowed them down"
            - name: Planned hospital stay pack
              description: |-
                ## Purpose
                A planned stay is the one hospital visit you can get ready for, because you have the date. Copy the pages the ward will want, tell your helper the plan and sort the home for the days you are away. Most of it is done if the binder exists.

                ## Milestones
                1. The hospital's own list of what to bring followed first.
                2. Copies of the medicines, contacts and health pages packed.
                3. Someone named to speak to the ward and pass on news.
                4. Bills, post, plants, children and animals covered for the stay.

                ## Notes
                Ask the ward about your usual medicines before the day. They will tell you what to bring and what to stop or keep taking.
              priority: medium
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "On the day you go in, the ward has your pages, one person has the plan and everything at home is covered."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Read the hospital's letter and list what they ask for"
                - "Copy your medicines, contacts and health pages"
                - "Ask one person to be the link between the ward and everyone else"
                - "Write a short plan for the home while you are away"
            - name: Travel copy before a trip away
              description: |-
                ## Purpose
                Away from home, your binder is on the wrong shelf. A slim travel version covers the days you are gone: where you are staying, your insurance, the people to call and copies of your papers. Leave the same page with someone at home.

                ## Milestones
                1. One page with dates, addresses and transport details.
                2. Travel insurance and its emergency number included.
                3. Copies of papers kept apart from the originals.
                4. The same page left with a person at home.

                ## Notes
                Start from the **Trip** template. Ask a pharmacist or the embassy whether your medicines need a letter for the country you are visiting.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "You travel with a one-page plan and copies of your papers, and someone at home has the same page."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write one page with your dates, addresses and contacts"
                - "Add your insurer's emergency number and your policy number"
                - "Copy your identity papers and pack them apart from the originals"
                - "Send the page to one person at home"
            - name: Lessons from a real emergency
              description: |-
                ## Purpose
                After a real scare, everyone knows exactly what was missing. Within a week or two, while it is fresh, ask the people who helped what they could not find. Ten honest minutes will improve the binder more than ten hours of guessing.

                ## Milestones
                1. Everyone who helped asked what was hard to find.
                2. Three fixes chosen from their answers.
                3. Those pages rewritten within a month.
                4. The people who helped thanked.

                ## Notes
                Go gently. If talking about it brings back fear, wait, or ask a doctor or counsellor for support first.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Three problems found in a real emergency have been fixed in the binder, and the people who helped have been thanked."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask each person who helped what they could not find"
                - "Write their answers down without defending the binder"
                - "Choose the three fixes that matter most"
                - "Rewrite those pages and tell people what changed"
            - name: Binder for someone living alone
              description: |-
                ## Purpose
                Living alone, the first problem is that nobody may notice. Add two things to the binder: a simple daily sign that you are well, and someone nearby who will act if it does not come. A message, a raised blind or a word game score all count.

                ## Milestones
                1. One person agreed who expects a daily sign.
                2. What they should do if it does not come written down.
                3. A key holder within easy reach.
                4. The one-page sheet placed where a visitor would see it.

                ## Notes
                Ask your council, health service or a local charity about alarm pendants and phone check-in services if a daily message is hard.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "A trusted person gets a daily sign from you and knows exactly what to do if it does not arrive."
                cadence: rolling
              tasks:
                - "Ask one person to look out for a daily message from you"
                - "Agree how long they should wait before they act"
                - "Give a key to someone who lives near"
                - "Send your daily sign that all is well @recurring(daily)"
            - name: Children's pages for a stand-in carer
              description: |-
                ## Purpose
                If you could not collect your children today, who could, and would the school let them? These pages tell a grandparent or a friend how the day runs: names, pick-up rules, allergies, bedtime, the favourite toy. They calm the adult as much as the child.

                ## Milestones
                1. One page for each child with health, food and comfort notes.
                2. School or nursery told in writing who may collect.
                3. The week's routine written out by day.
                4. What a stand-in may and may not agree to found out.

                ## Notes
                Ask the doctor about any allergy or treatment plan, and ask an advice service who can consent to treatment if you cannot be reached.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A stand-in carer could run a normal school day from the pages, and the school has them on its collection list."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write one page per child on health, food, sleep and comfort"
                - "Ask the school or nursery how to add someone to the collection list"
                - "Give the stand-in a copy and talk it through"
                - "Put the coming week's clubs and appointments on one sheet @recurring(weekly:sun)"
            - name: First night plan for an only parent
              description: |-
                ## Purpose
                When you are the only adult at home, the first night is the hard one. Who comes, how do they get in, and what does a child do if they cannot wake you? A short plan, practised once like a game, gives children something to do and not just something to fear.

                ## Milestones
                1. Two adults named who could be there within an hour or two.
                2. A way in that works at night.
                3. Each child able to call for help and say their address.
                4. A note for the adult on what the children need that night.

                ## Notes
                Teach children the emergency number for where you live. Ask a family lawyer or advice service who would care for them if you were away for longer.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Two adults have agreed to come at night, and each child who is old enough can call for help and give the address."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask two nearby adults whether they could come at night"
                - "Show each child how to call for help from a locked phone"
                - "Practise saying your address together"
                - "Write the night routine for whoever comes"
            - name: Retirement pages for pensions, clinics and helpers
              description: |-
                ## Purpose
                Retirement moves the paperwork around: several small pensions, more appointments, perhaps a travel pass or a cleaner. Family often knows none of it. Two extra pages, one for money and one for care, let a daughter or a neighbour step in without a treasure hunt.

                ## Milestones
                1. Each pension listed with its provider and reference number.
                2. Every clinic and regular appointment on one page.
                3. Helpers, from the cleaner to the hairdresser, listed with numbers.
                4. Aids such as glasses, hearing aids and walking frames noted.

                ## Notes
                Your pension provider can tell you what happens to the pension if you are ill for a long time. Ask them, not a forum.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Two pages cover every pension, clinic, helper and aid, and one family member or friend has read them."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "List each pension with its provider and reference number"
                - "Write your clinics and regular appointments on one page"
                - "Add the people who help you each week and their numbers"
                - "Update the clinic page with new appointments @recurring(quarterly)"
            - name: Helping a parent build their own binder
              description: |-
                ## Purpose
                Parents may hear 'let us sort your papers' as 'you are getting old'. Show them your own one-page sheet first and ask them to help you test it. Then build theirs a page at a time, in their words, with the final say left to them.

                ## Milestones
                1. Your own sheet shared first.
                2. One page finished together on each visit.
                3. Private pages sealed by them, not by you.
                4. A place agreed, and a second person told.

                ## Notes
                Take nothing away without asking. If you see signs of confusion or of someone misusing their money, speak to their doctor, their bank or an older people's charity.
              priority: medium
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "Your parent has a binder in their own words, knows what is in it and has chosen who may open it."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Show your parent your own one-page sheet"
                - "Ask which page they would like to start with"
                - "Finish one page together over tea @recurring(monthly:23)"
                - "Let them seal the private pages and choose who may open them"
            - name: Swapping jobs with your partner
              description: |-
                ## Purpose
                In many couples one person knows the heating and the other knows the insurance. If either is ill, half the home stops working. Write down what only you know, then swap for a week and find out what is missing from the page.

                ## Milestones
                1. Each person's list of jobs that only they do.
                2. A short how-to written for the five most important ones.
                3. One week in which you swap those jobs.
                4. The how-to pages corrected after the swap.

                ## Notes
                Ask questions and try not to correct each other. The aim is a page that works, not a better partner.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Each of you has done the other's five key jobs once, using only the written page."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List the jobs that only you know how to do"
                - "Write five short how-to notes and swap them"
                - "Do each other's jobs for one week"
                - "Correct the notes where you got stuck"
            - name: Shared house emergency sheet
              description: |-
                ## Purpose
                Housemates often know each other's music but not each other's surname. One sheet on the inside of a cupboard door, filled in by choice, tells the house who to ring for whom. It also covers the landlord, the water tap and the fuse box.

                ## Milestones
                1. One line per person: full name and one contact.
                2. Allergies or conditions added by anyone who wants to.
                3. Landlord, building and repair numbers at the bottom.
                4. The sheet changed whenever someone moves in or out.

                ## Notes
                Nobody has to share health details. Offer a sealed envelope with their name on it for anyone who wants more privacy.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every housemate has a name and an emergency contact on the sheet, or has chosen not to be on it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask your housemates whether they would like a shared sheet"
                - "Draw a table with name, contact and anything to know"
                - "Add the landlord, the water tap and the fuse box"
                - "Update the sheet each time someone moves in or out"
            - name: Pet page for a neighbour or sitter
              description: |-
                ## Purpose
                Animals cannot say what they eat or that they bite the vet. One page with food, amounts, medicine, habits and the vet's number lets a neighbour manage until someone longer-term arrives. Add who that longer-term person would be.

                ## Milestones
                1. Food, amounts, times and treats written down.
                2. The vet's number and any medicine noted.
                3. Habits, fears and hiding places described.
                4. One person named who could take the animal for weeks.

                ## Notes
                Copy medicine instructions from the vet's label. Ask your vet how someone else could approve treatment if you cannot be reached.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A neighbour could feed, settle and get help for your animal from one page, and a longer-term home is named."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write what your animal eats, how much and when"
                - "Add the vet's number and copy any medicine label"
                - "Describe habits, fears and hiding places"
                - "Ask someone if they could take the animal for a few weeks"
            - name: Plan page for a long-term condition
              description: |-
                ## Purpose
                Some conditions have quiet months and sudden bad days. A page written with your clinic says what a flare-up looks like, what usually helps and when to get urgent care. Your helper then follows your plan and not an internet search.

                ## Milestones
                1. The signs of a bad day described in your own words.
                2. What helps, as agreed with your clinic, listed.
                3. The point at which to call for urgent help made clear.
                4. Copies with your helper, your work or your school if you wish.

                ## Notes
                The plan must come from your clinician. Many clinics have a ready-made form, so ask for it first.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page condition plan, agreed with your clinician and dated, is in the binder and one helper has read it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask your clinic whether they have a care plan form"
                - "Describe an ordinary day and a bad day in your own words"
                - "Ask your clinician to confirm when to call for urgent help"
                - "Give a copy to the person most likely to be with you"
            - name: Binder pages in two languages
              description: |-
                ## Purpose
                Helpers may not read the language you keep your papers in. If you live abroad, or your family speaks another language from your doctors, the first three pages are worth writing twice. Keep the two versions side by side so that anyone can match the lines.

                ## Milestones
                1. The one-page sheet, medicines and contacts written in both languages.
                2. Medicine names given as printed on the box.
                3. A fluent person asked to check the health words.
                4. Your embassy or consulate contact added, if you live abroad.

                ## Notes
                A translation app is fine for a first try. Ask a pharmacist, a nurse or a trained interpreter to check anything medical.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The first three pages exist in both languages, and a fluent person has checked the health words."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Decide which language your helpers and local doctors each need"
                - "Translate the one-page sheet line by line"
                - "Ask someone fluent to check the health words"
                - "Put both versions side by side in one sleeve"
            - name: Handover page for a one-person business
              description: |-
                ## Purpose
                Clients of a one-person business hear nothing at all if you fall ill, and silence costs you more than a delay. One page with live jobs, deadlines, contacts and a ready message lets a friend tell everyone that you will be back in touch.

                ## Milestones
                1. Live jobs listed with client, stage and next date.
                2. A short message ready for a friend to send.
                3. Unpaid invoices and bills noted.
                4. One person in your trade named who could cover.

                ## Notes
                Your clients' details are private. Share only what your helper needs, and check any contract or data protection duty first.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "A friend could tell every live client about your absence within a day, using one page and a ready message."
                cadence: rolling
              tasks:
                - "List your live jobs with the client and the next date"
                - "Write a three-line message a friend could send for you"
                - "Ask someone in your trade whether you could cover for each other"
                - "Update the list of live jobs and unpaid invoices @recurring(monthly:26)"
            - name: Communication and access needs page
              description: |-
                ## Purpose
                Speaking, hearing, seeing, moving or coping with noise may work differently for you, and an emergency makes that harder for others to guess. One page in the first person tells crews and staff how to talk to you, what to bring and what never to do.

                ## Milestones
                1. How you communicate written in the first person.
                2. Equipment, chargers and spare parts listed with where they are.
                3. What helps when you are overwhelmed or in pain described.
                4. The page easy to grab, and a photo of it on your phone.

                ## Notes
                Ask your energy supplier and local emergency service whether they keep a register for people who rely on powered equipment. Some do.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A stranger could read one page and know how to communicate with you, move you safely and bring your equipment."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write how you communicate best in three short lines"
                - "List equipment, chargers and spares with where they are kept"
                - "Say what helps and what makes things worse"
                - "Ask someone who supports you what they would add"
                - "Read the page again and change what is no longer true @recurring(yearly)"
            - name: Three months without you at the desk
              description: |-
                ## Purpose
                Three months is long enough for a lease, a tax form or a renewal to go wrong. Walk through a quarter of your life on paper and ask, for each job, who could do it and what permission they would need. The gaps show you which legal papers to sort out first.

                ## Milestones
                1. Every job you do in three months listed.
                2. A name beside each one, or a gap marked.
                3. The permission each helper would need found out.
                4. The two biggest gaps closed or booked with an adviser.

                ## Notes
                Bank, tax and housing offices usually want formal authority before they talk to anyone else. A lawyer or advice service can say which paper covers which job.
              priority: medium
              frontmatter:
                mode: research
                output_kind: deliverable
                success_criteria: "Every job in a normal three months has a named person and the permission they need, or an appointment to arrange it."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Look back at three months of your calendar, bank statement and post"
                - "List each job and who could do it"
                - "Ask two offices what permission they would need from a helper"
                - "Book an adviser for the biggest gap"
                - "Walk through the list again and fix what has changed @recurring(yearly)"
            - name: Papers kept safe when home is not safe
              description: |-
                ## Purpose
                For some people the danger is at home. If someone controls your money, reads your post or takes your documents, keep copies with a person or a service they do not know about. A support organisation can help you plan this quietly and at your own pace.

                ## Milestones
                1. A specialist support service contacted from a safe phone or computer.
                2. The papers you would need most agreed with them.
                3. Copies held outside the home by someone you trust.
                4. A safe way for them to contact you agreed.

                ## Notes
                If you are in danger now, call your local emergency number. Think about who can see this app, your phone and your email before you write anything here.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Copies of your key papers are held safely outside the home, and a support service has helped you plan the next step."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Find a domestic abuse support service from a phone nobody else can see"
                - "Ask them which papers matter most and how to copy them safely"
                - "Leave copies with someone the person at home does not contact"
                - "Agree a safe time and way for the service to reach you"
---

# Emergency Document Binder

This area is for anyone who has wondered how a friend or relative would cope if they were taken ill tomorrow. It starts with eight free steps, from a one-page sheet to a fixed place for the folder, then builds the binder page by page: contacts, papers, bills, insurance, keys and account access. After that come the routines that keep it current, a little useful knowledge, test runs and trips away, and pages for different lives, from parents and pet owners to people living alone.

What repeats is light: a front pocket emptied each Friday, one page a month, a quarterly look at contacts and medicines, and a yearly refresh. The Monthly budget and bills, Operational checklist, Purchase decision and Trip templates pair with the projects that name them. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
