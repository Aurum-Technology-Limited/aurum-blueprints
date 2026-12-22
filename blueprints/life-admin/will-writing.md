---
id: life-admin.will-writing
name: Will Writing
description: "A will that works, from first list to signed original: who gets what, executors and guardians, clear gifts, correct signing and witnesses, safe storage and a short yearly check."
category: personal
version: 1.0.0
tags: [life-admin, will-writing, everyone, parent, homeowner, wills, executors, guardians, inheritance, estate]
author: Aurum Technology
starter_structure:
  templates:
    - purchase-decision
    - meeting-notes
    - operational-checklist
  pillars:
    - name: Life Admin & Paperwork
      emoji: "🗂️"
      description: "The paperwork that runs a life: identity documents, contracts and renewals, tax returns, wills and powers of attorney, records and filing, and the annual admin sweep nobody enjoys but everyone needs."
      pillarFrontmatter:
        review_cadence: monthly
      areas:
        - name: Will Writing
          description: "Writing or updating a will, choosing executors and guardians, listing assets and wishes, and getting it signed and witnessed correctly."
          projects:
            - name: What the law does if you have no will
              description: |-
                ## Purpose
                Without a will, the law where you live decides who gets what, and the result can surprise people. In many places a partner you are not married to does not inherit automatically, and friends and charities get nothing. Reading the rule once, with your own family in mind, shows you exactly what a will would change.

                ## Milestones
                1. The official page on dying without a will found for where you live.
                2. The rule read with your own family in mind.
                3. A short note of who would inherit from you today.
                4. One result written down that you would want to be different.

                ## Notes
                This plan helps you prepare. The rules that count are the ones where you live, so use the government or court website, or ask a lawyer or a free legal advice service.

                Before you start: this plan is general information to help you organise your own affairs. It is not legal advice, and following it does not make anyone your lawyer. Rules differ between countries and change often, so check decisions that matter, and anything you sign, with a qualified lawyer or the official authority in the country concerned.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A short note says who would inherit from you today under the law where you live, with a link to the official page it came from."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Search your government or court website for what happens when someone dies without a will"
                - "Write down who would get what in your own family today"
                - "Circle the one result you would most want to change"
                - "Save the link and the date you read it"
            - name: People who matter to your will, on one page
              description: |-
                ## Purpose
                Start with people, not money. A will is mostly about who needs you: a child, a partner, a parent you help, a friend who would take the cat. One page with every name, and what each would need if you were gone, makes every later choice easier.

                ## Milestones
                1. Everyone who relies on you for money, care or a home listed.
                2. Friends, relatives and causes you want to remember added below.
                3. Full names and how you know each person written beside them.
                4. The names you would never want left out marked.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One page lists everyone who depends on you or whom you want to remember, with full names and what each would need."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write the names of everyone who relies on you for money, care or a home"
                - "Add the friends, relatives and causes you would like to remember"
                - "Note what each person would need in the first year without you"
                - "Mark the names you would never want left out"
            - name: Rough list of what you own and owe
              description: |-
                ## Purpose
                Nobody needs exact figures to start a will. Twenty minutes with a pen gives you a list of accounts, savings, pensions, belongings and debts that is good enough to plan with. It also shows whether your affairs are simple or whether you need advice.

                ## Milestones
                1. Accounts, savings, pensions and insurance listed by name.
                2. A home, a vehicle and valued belongings listed if you have them.
                3. Loans, cards and money you owe to people listed in a second column.
                4. A rough size written beside each line: small, medium or large.

                ## Notes
                Leave out account numbers and passwords for now. In many places debts are paid before anyone inherits. In others, heirs can end up owing them unless they refuse or limit the inheritance in time. Either way, the second column matters as much as the first.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page list shows what you own and what you owe, with a rough size beside every line."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down every account, pension, policy and valued belonging you can think of"
                - "Add what you owe in a second column"
                - "Mark each line small, medium or large"
                - "Look round each room and add anything you missed"
            - name: Earlier wills and promises tracked down
              description: |-
                ## Purpose
                Plenty of people signed a will years ago and cannot say what is in it. Find it, or find out that there is none, before you write anything new. An old will usually still counts until it is properly replaced, even if half the people in it have moved on.

                ## Milestones
                1. Home papers, old emails and any past lawyer checked for an earlier will.
                2. Any will you find read from start to finish.
                3. The out-of-date parts marked on a photocopy.
                4. Promises you have made out loud about your belongings written down.

                ## Notes
                Never write on, unstaple or tear up a signed original. Marks can make people doubt it later.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "You know whether an earlier will exists, where the original is and which parts no longer fit your life."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look through your papers and old emails for any earlier will"
                - "Ring any lawyer or bank that may be holding one for you"
                - "Read it and mark the out-of-date parts on a photocopy"
                - "Write down promises you have made about who gets what"
            - name: What your will cannot give away
              description: |-
                ## Purpose
                Some things pass to people outside a will, whatever the will says. A home or account held jointly, a pension, or a life policy with a named person often works this way. Sorting your list into inside and outside stops you promising the same thing to two people.

                ## Milestones
                1. Every line on your list marked as yours alone, shared or with a named person.
                2. The title or mortgage papers checked for how any home is held.
                3. A separate list of what your will really controls.
                4. Doubtful items turned into questions for an adviser.

                ## Notes
                The rules differ from place to place. Ask the bank, the provider or a lawyer about any line you are not sure of.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Every item on your list is marked as inside or outside your will, and the doubtful ones are written as questions."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Mark each item on your list as yours alone, shared or with a named person"
                - "Look at the title or mortgage papers if you own a home"
                - "Copy out the items that your will really controls"
                - "Turn each doubtful item into a question for a lawyer or advice service"
            - name: Two executors and a reserve chosen
              description: |-
                ## Purpose
                An executor carries out your will: finding papers, paying debts and sharing out what is left. Being honest, organised and calm matters more than being clever or rich. Two people and a reserve mean that one illness or one falling-out does not leave the job empty.

                ## Milestones
                1. A list of four or five people you trust with money and paperwork.
                2. Each one judged on honesty, calm, free time and distance.
                3. Two first choices and one reserve written down.
                4. The cost of a professional executor known, in case nobody suits.

                ## Notes
                In many places an executor may also be someone who inherits. Check the local rules on age and residence before you settle. In some countries the heirs or a notary usually do this work and an executor is optional, so find out first whether you need one.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Two executors and one reserve are named on paper, with a one-line reason for each."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List four or five people you would trust with money and paperwork"
                - "Score each one for honesty, calm, free time and how near they live"
                - "Choose two and a reserve, and write one reason for each"
                - "Look up who is allowed to be an executor where you live"
            - name: Who gets what, in plain words
              description: |-
                ## Purpose
                Before any form or lawyer, write what you want as if you were telling a friend. Say who gets special things, who shares the rest and who steps in if someone dies before you. Legal wording comes later, and it goes faster when the meaning is already clear.

                ## Milestones
                1. Special gifts listed, each with one named person.
                2. The rest shared out in parts that add up to the whole.
                3. A second choice named for each main share.
                4. The page read aloud to check that it says what you mean.

                ## Notes
                Head the page 'notes for my will' and leave it unsigned. In some places a signed handwritten page can count as a will.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One page in your own words says who gets special gifts, who shares the rest and who is next in line."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Start a page headed notes for my will"
                - "List special gifts with one full name beside each"
                - "Share out the rest in halves, thirds or other parts that add up"
                - "Name a second choice for each main share"
            - name: Signing and witness rules on one page
              description: |-
                ## Purpose
                A clear will can still fail if it is signed the wrong way. Some places want two adult witnesses in the room together, some accept a will written fully by hand, and some use a notary. One page of your local rules, copied from an official source, is what you will follow on signing day.

                ## Milestones
                1. The official signing rules found for your country, state or province.
                2. The number of witnesses, and who cannot be one, written down.
                3. A note on whether typed, handwritten or notary wills are accepted.
                4. Unclear points listed as questions for a lawyer or notary.

                ## Notes
                In many places someone who inherits, or is married to someone who inherits, should not be a witness. Check before you ask anyone.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A one-page sheet states how a will must be signed and witnessed where you live, with the official source beside it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find the official guidance on signing a will where you live"
                - "Write down how many witnesses you need and who is not allowed"
                - "Note whether everyone must be in the room at the same time"
                - "List anything unclear as a question for a lawyer or notary"
            - name: Free and low-cost will help compared
              description: |-
                ## Purpose
                Making a will does not have to cost a lot. Some charities, unions, employers and banks run free or cheap will schemes, and legal aid offices may help people on small incomes. An hour of calls can turn a job you have put off for years into a booked appointment.

                ## Milestones
                1. Five possible sources of free or cheap help checked.
                2. What each one includes and leaves out written down.
                3. Any string attached, such as a hoped-for gift, understood.
                4. The two best options kept with their contact details.

                ## Notes
                A charity that offers a free will may hope for a gift, but that stays your free choice. Be wary of anyone who rushes you.
              priority: medium
              deadlineOffsetDays: 30
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Two realistic free or low-cost options are written down, with what each covers and how to book."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask your employer, union or bank whether they offer a will service"
                - "Look up legal aid and free legal advice near you"
                - "Ask each one what is included and what costs extra"
                - "Keep the best two with their contact details"
            - name: Form, will service or lawyer decision
              description: |-
                ## Purpose
                Simple lives can often be covered by an official form or a will service. A home abroad, a business, a second family, a relative who may object or a person who needs lifelong care usually calls for a lawyer. Choosing by that test, not by nerves, saves both money and mistakes.

                ## Milestones
                1. Your situation checked against the list of warning signs.
                2. Three routes compared for cost, help and what happens if something is wrong.
                3. The adviser's training, insurance and complaints route checked.
                4. One route chosen, with the reason written down.

                ## Notes
                Start from the **Purchase decision** template. In some countries will writers need no licence, so always ask what training and insurance they have.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One way of making your will is chosen and recorded, with its cost, what it covers and your reason."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Tick the warning signs that apply to you: property abroad, business, second family, likely dispute"
                - "Compare a form, a will service and a lawyer on cost and help"
                - "Ask each adviser about training, insurance and how to complain"
                - "Record your choice and the reason for it"
            - name: Weekly half hour until the will is signed
              description: |-
                ## Purpose
                Wills stall because something else always looks more urgent. Half an hour at the same time each week, with one small job in it, keeps things moving without taking over your life. When the signed will is stored, the habit is finished and you can archive it.

                ## Milestones
                1. One weekly slot chosen and written in the calendar.
                2. The remaining jobs listed in order.
                3. One job finished in each slot.
                4. The slot closed on the day the signed will is stored.

                ## Notes
                If you miss a week, just carry on the next one. The aim is a signed will, not a perfect record.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "A weekly half hour was kept, with one will job finished each time, until the will was signed and stored."
                cadence: rolling
              tasks:
                - "Choose the half hour in your week that is least likely to be lost"
                - "List the jobs between now and a signed will"
                - "Do one will job in your half hour slot @recurring(weekly:sun)"
                - "Close the slot when the signed will is stored"
            - name: Asking someone to be your executor
              description: |-
                ## Purpose
                Naming an executor without asking leaves people shocked or stuck later. A short, honest talk covers what the job is, why you thought of them and where they can get help. They can say no now, when it costs nobody anything.

                ## Milestones
                1. Both executors and the reserve asked in person or by phone.
                2. The main duties explained in a few sentences.
                3. A clear yes or no from each of them.
                4. Full legal names and addresses confirmed for the will.

                ## Notes
                Executors can often pay a lawyer from the estate to help with the hard parts. Check whether that is so where you live, because it reassures people.
              priority: medium
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Both executors and the reserve have said yes, and their full names and addresses are written down."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write three sentences that explain what you are asking"
                - "Ask each person at a quiet moment and say that no is a fine answer"
                - "Write down their full legal name and address"
                - "Move to the next name on your list if someone declines"
            - name: Asset list your executor could follow
              description: |-
                ## Purpose
                Your executor will have to find everything you own from a cold start. A full list with the provider, the type of account and where the papers live turns weeks of guessing into an afternoon of phone calls. After that, fifteen minutes every three months keeps it right.

                ## Milestones
                1. Every account, policy, pension and debt listed with its provider.
                2. Property, vehicles and valuables listed with where the proof is kept.
                3. One recent statement or photo filed for each item.
                4. The list dated and stored apart from the will.

                ## Notes
                Do not attach the list to the will. In many places a will can be read by other people after a death.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "A dated list covers every account, policy, debt and property, and says where the proof of each is kept."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Take one recent statement for each account and policy"
                - "Write down the provider, the type and where the papers live"
                - "Photograph receipts or valuations for anything of real value"
                - "Add new items, cross out old ones and change the date @recurring(quarterly)"
            - name: Special gifts described clearly
              description: |-
                ## Purpose
                Leaving 'my ring to Ana' is not enough if you own three rings and know two Anas. Each special gift needs one thing, described so a stranger could pick it out, and one person, named in full. A photo and a sentence are usually all it takes.

                ## Milestones
                1. Each gift described so that a stranger could find it.
                2. Each receiver named in full, with how you know them.
                3. A photo taken of anything that could be mixed up.
                4. A line on what should happen if you no longer own the item.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every special gift has a clear description, one full name and a note of what happens if the item is gone."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose the belongings that matter enough to name"
                - "Describe each one so that a stranger could pick it out"
                - "Write the receiver's full name and how you know them"
                - "Decide what happens if you sell or lose the item"
            - name: Everything left over and who shares it
              description: |-
                ## Purpose
                After special gifts and debts, whatever remains still needs an owner, and it is often the largest part. It is also the part people forget to write. Deciding the shares, and who comes next if someone has died, closes the gap before the law has to fill it.

                ## Milestones
                1. One or more people or causes named for everything left over.
                2. Shares that add up to the whole.
                3. A second person or group named for each share.
                4. The wording checked by a lawyer or against official guidance.

                ## Notes
                Lawyers often call this part the residue. Shares work better than fixed sums, because the total will change over the years.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Your notes say who shares everything left over, in parts that add up to the whole, with a second choice for each."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Decide who should share whatever remains after the gifts"
                - "Write the shares as fractions that add up to one"
                - "Decide what happens to a share if that person dies before you"
                - "Ask a lawyer or advice service to look at the wording"
            - name: First meeting with a will adviser
              description: |-
                ## Purpose
                Advisers often charge for time, and it is easy to spend the first half of a meeting on facts you could have brought with you. One folder with your people page, lists and wishes lets them spend the hour on advice. You will also find out whether you trust this person.

                ## Milestones
                1. A folder ready with your names, lists and wishes.
                2. Five questions written in order of importance.
                3. Cost, timing and next steps agreed in writing.
                4. Notes of the advice written up the same day.

                ## Notes
                Start from the **Meeting notes** template. If someone comes with you, spend part of the meeting alone so that your wishes are clearly your own.
              priority: medium
              deadlineOffsetDays: 45
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The meeting is done, with written notes of the advice, the full cost and the date your draft will arrive."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Put your people page, lists and wishes in one folder"
                - "Write your five most important questions"
                - "Ask for the full cost in writing before you agree to anything"
                - "Write up what was said on the same day"
            - name: Full draft checked line by line
              description: |-
                ## Purpose
                Drafts can look finished while they say the wrong thing. Reading yours slowly, with your own notes beside it, catches misspelt names, missing people and shares that do not add up. It is far easier to fix now than after signing.

                ## Milestones
                1. A complete draft in your hands, from a form, a service or a lawyer.
                2. Every name, address and date matched to an official document.
                3. Each of your wishes found in the draft and ticked off.
                4. Every line you do not understand explained in plain words.

                ## Notes
                The agent can turn unclear lines into questions, but only someone qualified where you live can tell you whether a will is valid.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The draft matches your written wishes, all names are correct and there is no line left that you cannot explain."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Copy out your page of wishes so it can sit beside the draft"
                - "Read the draft once from start to finish without stopping"
                - "Match each name and address to an official document"
                - "Tick off each of your wishes where it appears"
                - "Ask for a plain explanation of any line you do not follow"
            - name: Signing day with the right witnesses
              description: |-
                ## Purpose
                Signing is the moment a draft becomes a will. It needs the right people in the right place, following your local rules step by step. Plan it like a small appointment: calm witnesses who gain nothing from the will, one table, one pen and no rush.

                ## Milestones
                1. Witnesses who are allowed under your local rules booked.
                2. The will signed and witnessed in the order the rules ask for.
                3. Every name, address and date filled in.
                4. The signed original looked over once more before anyone leaves.

                ## Notes
                Witnesses are usually there to watch you sign. They do not normally need to read the will, so you can keep the contents private. Some countries use a notary instead, and some need no witnesses if every word is in your own handwriting. Follow your rules sheet, not this page.
              priority: high
              deadlineOffsetDays: 75
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The will is signed, dated and witnessed exactly as your one-page rules sheet requires."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write down three adults who inherit nothing, nor do their partners, and could be witnesses"
                - "Ask the number your rules require and book a time and a room"
                - "Read your one-page rules sheet aloud before anyone signs"
                - "Look over every signature, name and date before people leave"
            - name: Safe home for the signed original
              description: |-
                ## Purpose
                Courts usually want the original will, not a photocopy, and a will that nobody can find helps nobody. Choose one safe, dry place: your lawyer, an official store if your country has one, or a sturdy box at home. Then make sure two people know where it is.

                ## Milestones
                1. The storage choices and any cost compared.
                2. The original placed somewhere dry, safe and reachable.
                3. Every photocopy marked as a copy, with the original's location on it.
                4. Both executors told in writing where it is.

                ## Notes
                In some places a bank box is hard to open after its owner dies. Ask the bank how it works before you use one. Law firms also merge and close, so check on the holder each year.
              priority: high
              deadlineOffsetDays: 75
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The original is in one safe place, and both executors can say where it is and how to reach it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Compare your lawyer, an official will store and a box at home"
                - "Put the original in the place you chose"
                - "Mark each photocopy as a copy and add where the original is"
                - "Tell both executors the location in writing"
                - "Confirm that whoever holds the original still has it @recurring(yearly)"
            - name: Yearly will check on a fixed date
              description: |-
                ## Purpose
                Pick a date you never forget, such as your birthday or the first week of the year. Once a year, read a copy of the will and ask three things: are the people right, are the gifts still mine, and has the law changed? Most years the answer takes ten minutes.

                ## Milestones
                1. One fixed date a year in the calendar.
                2. A copy of the will read from start to finish.
                3. People, gifts and executors each confirmed or marked for change.
                4. The result written as one dated line.

                ## Notes
                Start from the **Operational checklist** template. Your lawyer or a legal advice website can tell you about changes in the law.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Two yearly checks in a row are recorded, each with a date and either no change or the change that is needed."
                cadence: cyclic
              tasks:
                - "Choose a yearly date that is easy to remember"
                - "Write the three questions you will ask each time"
                - "Read a copy of your will and answer the three questions @recurring(yearly)"
                - "Write the date and the result on your checklist"
            - name: Life events that call for a will check
              description: |-
                ## Purpose
                Weddings, births, splits, deaths, a new home or a move abroad can all change what a will does. A short list of these events, checked once a month, means you react in weeks and not years. It also saves you from rereading the whole will for nothing.

                ## Milestones
                1. A list of eight life events that matter to your will.
                2. One line beside each on what it could change.
                3. A monthly glance written into the calendar.
                4. Any event followed by a proper check within a month.

                ## Notes
                What each event does to a will depends on where you live, and in some places a marriage can cancel one. Ask an adviser or look on the official page.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "A list of life events is in use, and any that happened in the past year was followed by a will check within a month."
                cadence: rolling
              tasks:
                - "Write the eight life events that would send you back to your will"
                - "Note beside each one what it could change"
                - "Ask yourself whether anything on the list has happened @recurring(monthly:9)"
                - "Book a will check within a month of any event"
            - name: Yearly call with your executors
              description: |-
                ## Purpose
                Executors move, fall ill, change their minds or lose touch. One friendly call a year confirms that they are still willing, still have your details and still know where the will is. It takes ten minutes, and most of it can be about ordinary life.

                ## Milestones
                1. One call a year in the calendar for each executor.
                2. Address, phone number and email confirmed.
                3. Their yes confirmed, or a replacement chosen.
                4. The location of the will repeated.

                ## Notes
                Put the call next to a birthday or another date you already remember. Ask about their life first and the will last.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Each executor has been called within the past year and has confirmed that they are willing and know where the will is."
                cadence: cyclic
              tasks:
                - "Add your executors' phone numbers to your will folder"
                - "Call each executor for a chat and ask if they are still willing @recurring(yearly)"
                - "Correct their address and number if they have moved"
                - "Ask your adviser how to change the will if one of them steps back"
            - name: Named people on pensions and insurance
              description: |-
                ## Purpose
                The form you filled in on your first day at a job may still name an ex, or nobody at all. Pensions and life policies often pay the person on the form, not the person in the will. One look a year at each provider keeps the two telling the same story.

                ## Milestones
                1. Every pension, work benefit and policy with a named person listed.
                2. The current name confirmed by each provider.
                3. Out-of-date forms replaced and copies kept.
                4. The names compared with the wishes in your will.

                ## Notes
                Ask the provider whether your choice is binding or only guides them. It varies.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every pension and policy shows the person you want, confirmed by the provider within the past year."
                cadence: cyclic
              tasks:
                - "List every pension, work benefit and policy that asks for a named person"
                - "Contact one provider today and ask who is on your form"
                - "Replace any form that names the wrong person"
                - "Go through the whole list of named people again @recurring(yearly)"
            - name: Online accounts list kept apart from the will
              description: |-
                ## Purpose
                Photos, email, online savings and a small shop can all be lost behind one locked phone. List the accounts that matter and what you want done with each: keep, close or pass on. Leave the list and any passwords out of the will itself, because other people may read it one day.

                ## Milestones
                1. Accounts that hold money, photos or memories listed.
                2. A wish beside each one: keep, close or pass on.
                3. Legacy settings switched on where a provider offers them.
                4. Access details kept in a password manager or a sealed envelope.

                ## Notes
                Some services do not let anyone else sign in, even after a death. Their help pages say what they allow. Leave out bank PINs and bank passwords, because banks deal with your executors or heirs directly.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "A dated list covers every online account that matters, with a wish for each and a safe way to reach it."
                cadence: rolling
              tasks:
                - "List the online accounts that hold money, photos or memories"
                - "Write keep, close or pass on beside each one"
                - "Look for a legacy contact setting on your main account"
                - "Add new online accounts and remove closed ones @recurring(quarterly)"
            - name: Letter of wishes in your own voice
              description: |-
                ## Purpose
                What a will cannot do is sound like you. A letter of wishes can: it explains your reasons and covers small things such as the recipe tin, the guitar and how to share the photos. It is not usually binding, so you can change it whenever you like.

                ## Milestones
                1. A plain letter addressed to your executors.
                2. Small belongings listed with who would enjoy them.
                3. Any choice that might surprise people explained kindly.
                4. The letter dated and kept with a copy of the will.

                ## Notes
                Say clearly that the letter is not part of the will. In some places a handwritten, signed letter can count as a will, so ask an adviser before you sign it. If something in it really must happen, ask a lawyer to put it in the will.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "A dated letter of wishes sits with a copy of your will and has been reread within the past year."
                cadence: rolling
              tasks:
                - "Write the opening lines to your executors in your own voice"
                - "List small belongings and who would enjoy them"
                - "Explain any choice that might hurt or surprise someone"
                - "Reread the letter and change what no longer fits @recurring(yearly)"
            - name: Record of gifts and loans in the family
              description: |-
                ## Purpose
                Money handed to one child for a deposit, or lent to a brother, is where later arguments start. A simple dated record says whether it was a gift, a loan or an early share. Your executors then have facts and not three different memories.

                ## Milestones
                1. Past gifts and loans that matter written down with dates.
                2. Each one marked as gift, loan or early share.
                3. What is still owed agreed with the person.
                4. Your wish about unpaid loans passed to whoever writes your will.

                ## Notes
                Large gifts can matter for tax or for state support in some countries. Ask the tax authority or an adviser before you give.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "A dated record lists every meaningful gift and loan in the family, each marked as a gift, a loan or an early share."
                cadence: rolling
              tasks:
                - "Write down the gifts and loans you remember from the past few years"
                - "Mark each one as a gift, a loan or an early share"
                - "Agree your version with the person involved"
                - "Add any new gift or loan to the record @recurring(monthly:17)"
            - name: Will words in plain language
              description: |-
                ## Purpose
                Testator, residue, probate, codicil, intestate: a few old words make a simple job sound hard. Learn what each one means in a line of your own and most wills become readable. You will also ask better questions and spot when someone is dodging an answer.

                ## Milestones
                1. Ten common will words listed.
                2. Each one explained in a line of your own.
                3. Your country's own terms looked up on an official page.
                4. One page of a sample will read with the list beside you.

                ## Notes
                Words differ between legal systems. Your country may have another name for the same person or paper.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A one-page list explains ten will terms in your own words, and you have used it to read a page of a sample will."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List the will words you have met and do not fully understand"
                - "Look each one up on an official or legal advice website"
                - "Write a one-line meaning in your own words"
                - "Read one page of a sample will with your list beside you"
            - name: Family members the law may protect
              description: |-
                ## Purpose
                In some countries children or a spouse must receive a set share, whatever the will says. In others, people who relied on you can ask a court for more than you left them. Knowing which kind of rule applies to you stops you writing a will that cannot be followed.

                ## Milestones
                1. The rule on protected shares or claims found for where you live.
                2. The people in your life it could cover named.
                3. Your planned shares compared with the rule.
                4. Any clash written down and taken to a lawyer.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can name who the law protects where you live and say whether your planned shares respect that rule."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look up whether children or a spouse have a set share where you live"
                - "Write down who in your life could be covered"
                - "Compare your planned shares with the rule"
                - "Take any clash to a lawyer before you sign"
            - name: How money can be held for a child
              description: |-
                ## Purpose
                Children usually cannot take charge of an inheritance until they are adults, so someone has to look after it for them. A will can name those people, say what the money may be spent on and set the age for handing it over. Knowing the basics helps you choose on purpose.

                ## Milestones
                1. The age at which a child can inherit directly noted for where you live.
                2. Two people suited to looking after money named.
                3. One sentence written on what the money may be spent on.
                4. A handover age chosen, with your reason.

                ## Notes
                In some countries this is done with a trust. Others have no trusts and use a different arrangement. Rules and tax differ widely, so ask a lawyer how it works where you live.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A short note names who would look after a child's money, what it may be spent on and the age for handing it over."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look up when a child can inherit directly where you live"
                - "Name two people who are careful with money"
                - "Write one sentence on what the money may be spent on"
                - "Ask a lawyer how this is done where you live and what it costs to run"
            - name: Equal or unequal shares decision
              description: |-
                ## Purpose
                Fair does not always mean equal. One child may have given up work to care for you, another may have had help with a home, and a third may need support for life. Deciding on purpose, and writing down why, is kinder than leaving people to guess.

                ## Milestones
                1. Reasons for and against equal shares written side by side.
                2. Each person's needs and past help noted without blame.
                3. A decision made after leaving it alone for a week.
                4. A short explanation added to your letter of wishes.

                ## Notes
                Some countries fix a share for each child, so check that rule before you decide. If the shares will be unequal, ask a lawyer whether the reason should be recorded in a formal way.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A decision on equal or unequal shares is written down with its reasons, and your letter of wishes explains it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write the case for equal shares and the case against"
                - "Note the help each person has already had and what they may need"
                - "Leave the page for a week, then decide"
                - "Write two kind sentences that explain your decision"
            - name: Small change or a whole new will
              description: |-
                ## Purpose
                You want to move one gift from one friend to another, so does that need a new will? A small formal change, often called a codicil, normally has to be signed and witnessed like a will. For anything bigger, a fresh will is usually clearer. Never just write on the signed one.

                ## Milestones
                1. The change you want written in one sentence.
                2. The local rule on small formal changes found.
                3. A choice made between a formal change and a new will.
                4. The old will dealt with in the way your adviser or the official guidance says.

                ## Notes
                Keep the old will until the new one is signed. Two signed wills in two drawers cause real trouble, so tell anyone who holds the old one.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "The change is signed under the proper rules, and it is clear to anyone which will is the current one."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write the change you want in one sentence"
                - "Ask an adviser whether it needs a formal change or a new will"
                - "Sign the new paper with witnesses, as your rules require"
                - "Ask what to do with the old original and follow that advice"
            - name: Gift to a cause in your will
              description: |-
                ## Purpose
                Causes you care about can have a line in your will, whether that is a hospice, a library, a place of worship or an animal shelter. It can be a small sum, an object or a share of what is left after family. The exact legal name matters, because many charities sound alike.

                ## Milestones
                1. One or two causes chosen.
                2. A type of gift chosen: a sum, an object or a share.
                3. The full legal name and any registration number copied from the official register.
                4. A wish noted for what happens if the charity has closed.

                ## Notes
                Many charities publish suggested wording. Ask your adviser to check it, and ask whether gifts to charity affect tax where you live.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Your will notes name the cause by its legal name and number, the type of gift and a second choice if it closes."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose one or two causes that have mattered in your life"
                - "Copy the full legal name and number from the official register"
                - "Decide between a sum, an object or a share"
                - "Look up that the charity still exists under that name @recurring(yearly)"
            - name: Telling the family what to expect
              description: |-
                ## Purpose
                Surprise often hurts more than the will itself. You do not have to share figures or read it aloud. One calm talk with the people closest to you can cover that a will exists, who the executors are and why you made any unusual choice.

                ## Milestones
                1. What you will share and what stays private decided.
                2. A calm time and place chosen, away from celebrations.
                3. The people closest to you told that the will exists.
                4. Questions answered or written down for later.

                ## Notes
                If you fear anger or pressure, talk to your lawyer first and tell people one at a time, or not at all.
              priority: medium
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The people closest to you know that a will exists, who the executors are and where to ask questions."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write down what you will share and what stays private"
                - "Choose a calm time, away from birthdays and holidays"
                - "Tell people that the will exists and who the executors are"
                - "Note any question you could not answer and follow it up"
            - name: Matching wills for two people
              description: |-
                ## Purpose
                Couples often make matching wills that leave everything to each other first, then to the same people. It is simple, but in many places the one who lives longer can change their will later, and in some a shared will can tie their hands. Talk about that openly now, above all if either of you has children from before.

                ## Milestones
                1. Each person's wishes written separately before you compare.
                2. A plan for what happens if you both die together.
                3. The question of later changes talked through.
                4. Two wills drafted, one for each of you, with matching parts checked.

                ## Notes
                Each of you should have time alone with the adviser. Ask what stops, or does not stop, the survivor changing their will.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Two signed wills exist, one for each of you, and you both know what happens if the survivor changes their mind."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write your own wishes before you look at each other's"
                - "Compare the two pages and mark where they differ"
                - "Ask an adviser what the survivor can change later"
                - "Read both wills together over a quiet meal @recurring(yearly)"
            - name: Executor guide tested in one hour
              description: |-
                ## Purpose
                Imagine your executor at your desk on the worst week of their year. A two-page guide tells them where the will is, who to ring first, who can help and what can wait. Then test it: give them an hour and see which papers they can find without you.

                ## Milestones
                1. A two-page guide written in short steps.
                2. The names of your lawyer, accountant and closest helpers included.
                3. A one-hour test run with an executor or a friend.
                4. Every gap found in the test filled.

                ## Notes
                Keep passwords out of the guide. Say where they are kept, not what they are.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A person who has never seen your files found the will details, the asset list and the key contacts within one hour."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write where the will is and who to ring first"
                - "Add the contact details of people who can help"
                - "Watch someone use the guide for an hour without helping them"
                - "Fill each gap they found"
                - "Reread the guide and replace old names and numbers @recurring(yearly)"
            - name: Will in order before surgery or a long trip
              description: |-
                ## Purpose
                An operation, a posting, a long trip or a risky job gives you a real date to work back from. Book the adviser this week, read the draft next week and sign with days to spare. You will go with one less thing on your mind.

                ## Milestones
                1. The date you leave written at the top of the plan.
                2. Adviser, draft and signing booked before it.
                3. The will signed at least a few days ahead.
                4. One trusted person told where everything is.

                ## Notes
                Tell the adviser about your date in the first call. If time is very short, ask them or a hospital social worker what can be done quickly and safely.
              priority: medium
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "A valid, up-to-date will is signed and stored before the date you leave, and one trusted person knows where it is."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write your date down and count the weeks you have"
                - "Ring an adviser and say when you need the will signed"
                - "Read any existing will to see whether it still holds"
                - "Tell one trusted person where the will is before you go"
            - name: Will check around a wedding
              description: |-
                ## Purpose
                Getting married can cancel an earlier will in some places, and it changes who inherits in many others. Few couples hear this among the flowers and the forms. Check the rule before the day, and you can sign something that still counts after it.

                ## Milestones
                1. The effect of marriage on an existing will found for where you live.
                2. A question put to an adviser about signing before the day.
                3. New or updated wills signed by each of you.
                4. Name changes carried through to the will papers.

                ## Notes
                Rules for civil partnerships can differ from those for marriage. Ask about the one you are having.
              priority: medium
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Each of you has a will that is valid after the wedding, or a signing date in the calendar within two months of it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look up what marriage does to an earlier will where you live"
                - "Ask an adviser whether you can sign before the day with the wedding in mind"
                - "Talk about children, parents and homes that came before the two of you"
                - "Put a signing date in the calendar for both wills"
            - name: Will check after a separation or divorce
              description: |-
                ## Purpose
                Separation does not always change a will. In many places a husband or wife can still inherit until the divorce is final, and an ex may still be the executor or the name on a pension. An hour now shows you what to change first and what has to wait.

                ## Milestones
                1. The effect of separation and of divorce found for where you live.
                2. Every place your ex is named listed: will, pension, insurance, joint accounts.
                3. New executors and new shares decided.
                4. A new will signed, or an appointment booked to do it.

                ## Notes
                Court orders and shared property can limit what you may change during a divorce. Ask your lawyer before you change anything.
              priority: medium
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Every place that names your ex has been checked with an adviser, and a new will is signed or booked."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List every paper that still names your ex"
                - "Look up what separation and divorce each do to a will"
                - "Ask your lawyer what you may change now and what must wait"
                - "Book an appointment to sign a new will"
            - name: First will for a new parent
              description: |-
                ## Purpose
                New parents have little sleep and one real reason to do this: a will is where many countries let you say who should raise your child. Choose a guardian and a reserve, ask them, and leave the money part simple. A plain signed will beats a perfect one you never finish.

                ## Milestones
                1. One guardian and one reserve chosen and asked.
                2. Any other parent's rights and wishes understood.
                3. People named to look after money for the child.
                4. A signed will that covers all three.

                ## Notes
                In many places a court still has the final say about a child's care. A family lawyer can tell you how much weight your choice carries.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A signed will names a guardian, a reserve and someone to look after money, and all of them have said yes."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write down two people who could raise your child with love"
                - "Ask each of them and give them time to think"
                - "Speak to the other parent, if there is one, about the same choice"
                - "Ask an adviser how to name guardians where you live"
                - "Ask yourself whether your guardians are still the right people @recurring(yearly)"
            - name: First will when you own very little
              description: |-
                ## Purpose
                Owning little is no reason to skip a will. A deposit, a phone full of photos, a bike, a pet and a workplace death benefit all need someone to sort them out. A short, simple will tells people who that is and saves them from guessing.

                ## Milestones
                1. A half-page list of what you have, including deposits and work benefits.
                2. One person chosen to sort things out.
                3. A plan for a pet or for anyone you help.
                4. A short will signed under your local rules.

                ## Notes
                Look for free will schemes and official forms first. If you are under the age for making a will where you live, write a letter of wishes and give it to someone you trust.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A short signed will, made at little or no cost, names who sorts out your things and who receives them."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List your deposit, savings, belongings and any work benefits"
                - "Choose one person to sort things out and ask them"
                - "Decide who would take your pet, if you have one"
                - "Fill in an official or free will form, then check the signing rules"
            - name: Wills for partners who are not married
              description: |-
                ## Purpose
                Living together for twenty years may give you no automatic right to inherit. In many places the home, the savings and even the furniture could go to relatives instead. Two wills, and a look at whose name is on what, protect the person you share your life with.

                ## Milestones
                1. The local rule for unmarried partners written down.
                2. The names on the home, the lease and the accounts listed.
                3. Two wills signed, one for each of you.
                4. Pension and insurance forms updated to match.

                ## Notes
                Tax can also treat unmarried partners differently. Ask an adviser where you live about both the will and the tax.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Each partner has a signed will, and the home, accounts and pension forms match what the wills say."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Look up what an unmarried partner inherits where you live"
                - "List whose name is on the home, the lease and each account"
                - "Talk through who should be able to stay in the home"
                - "Book one appointment for both wills"
            - name: Home ownership and your will
              description: |-
                ## Purpose
                How a home is owned can matter more than what the will says about it. If you own it with someone, your share may pass straight to them, or it may be yours to leave. Check the title, then write a will that fits it.

                ## Milestones
                1. The type of ownership found on the title or land record.
                2. The mortgage and any insurance that pays it off listed.
                3. A decision on who gets the home or your share of it.
                4. Anyone who should be allowed to stay on living there named.

                ## Notes
                Changing how a home is owned has legal and tax effects. Ask a property lawyer before you change anything.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "You know how your home is owned, and your will says clearly what happens to it or to your share of it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find the title or land record for your home"
                - "Ask a property lawyer what your type of ownership means"
                - "Decide who should get the home, and who may stay living there"
                - "Check the ownership papers again after any remortgage or move"
            - name: Blended family will that is fair to all
              description: |-
                ## Purpose
                Second families bring a hard question: how to look after a partner without leaving out children from before. Leaving everything to the partner and hoping for the best can go badly wrong. A lawyer can set out choices, such as a right to live in the home, that protect both.

                ## Milestones
                1. Everyone's needs written down, including stepchildren.
                2. The risk of leaving everything to one person understood.
                3. At least two arrangements explained by a lawyer.
                4. One arrangement signed and explained to the adults it affects.

                ## Notes
                Stepchildren often do not inherit unless they are named. If you want them included, use their full names.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A signed will provides for a partner and for children from before, and the adults concerned know the outline."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "List every child, stepchild and partner, and what each may need"
                - "Write the worst outcome you want to prevent"
                - "Ask a lawyer for two ways to protect a partner and children together"
                - "Explain the outline to the adults it affects"
            - name: Making a will in later life or illness
              description: |-
                ## Purpose
                Illness and age alone do not stop you making a will, but others may later ask whether you understood it. Going early in the illness, on a good day, with your own words and your own adviser, helps to answer that. A home or hospital visit can often be arranged.

                ## Milestones
                1. An adviser chosen by you, not by someone who will inherit.
                2. A meeting booked for the time of day you feel best.
                3. The question of a doctor's note raised with the adviser.
                4. Your reasons for each main choice written in your own words.

                ## Notes
                Tell the adviser about any condition or medicine that affects memory or concentration. They know what extra care to take.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A signed will exists, made with an adviser you chose, with a record that you understood it and decided freely."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Choose the time of day when you feel most clear"
                - "Ring an adviser yourself and ask about home or hospital visits"
                - "Ask whether a doctor's note would help"
                - "Write your main choices and reasons in your own words"
            - name: Helping a parent make their own will
              description: |-
                ## Purpose
                Talking to a parent about a will can feel like asking for something. Keep your part practical: find advisers, sort papers, offer a lift or a quiet room. Leave the choices, and the meeting itself, to them, so that nobody can say later that you steered it.

                ## Milestones
                1. An opening line chosen that is about them, not about money.
                2. Papers sorted together, with nothing taken away.
                3. An appointment made by them, or with their clear agreement.
                4. Time alone with the adviser protected.

                ## Notes
                If you worry that someone is pushing your parent, or that they no longer understand, speak to the adviser or an older people's charity first.
              priority: medium
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "Your parent has a will they chose freely, made in private with their own adviser, and you know where it is kept."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Tell your parent you are sorting your own will and ask how they did theirs"
                - "Offer to find two advisers and let them choose"
                - "Wait outside while they talk to the adviser alone"
                - "Ask whether anything has changed that they want help with @recurring(quarterly)"
            - name: Provision for someone who needs lifelong care
              description: |-
                ## Purpose
                If you support a disabled child, brother or friend, money left straight to them can sometimes reduce the state support they rely on. A lawyer who knows this field can explain safer ways to leave it. Your will, and a page about their daily life, then work together.

                ## Milestones
                1. A lawyer found who works with disabled people and their families.
                2. The effect of an inheritance on their support explained.
                3. People chosen to manage the money and to be there in person.
                4. A care page written on routines, likes, health and contacts.

                ## Notes
                Ask a national disability charity for a list of lawyers. Include the person in the choices as far as they can and wish to be.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A signed will provides for the person without harming their support, and a current care page sits beside it."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Ask a disability charity for lawyers who know this work"
                - "List the support and benefits the person receives now"
                - "Write one page on their routines, likes, health and key people"
                - "Ask the person who they trust and what matters to them"
                - "Bring the care page up to date @recurring(quarterly)"
            - name: Property or savings in another country
              description: |-
                ## Purpose
                Savings in the country you left, a flat you share with cousins or a pension from an old job may follow another country's rules. One will may cover everything, or you may need two that do not cancel each other. Only advisers in both places can tell you which.

                ## Milestones
                1. Everything you own abroad listed, with how it is held.
                2. The rule each country applies to it explained by an adviser.
                3. A decision made between one will and two.
                4. Each adviser told about the other will, in writing.

                ## Notes
                A new will often cancels all earlier ones, so a careless second will can wipe out the first. Say this to both advisers.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Everything you own abroad is covered by a will that works there, and no will cancels another by accident."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "List what you own in each country and whose name it is in"
                - "Find an adviser who works with both countries"
                - "Ask whether you need one will or two"
                - "Give each adviser a copy of what the other has written"
                - "Tell both advisers about anything you have bought or sold abroad @recurring(yearly)"
            - name: Share in a business and your will
              description: |-
                ## Purpose
                Partners, staff and customers all wait on one answer if a business owner dies: who is in charge now? A shareholder or partnership agreement may limit what your will can do. Lining up the two, and naming someone to keep the doors open, protects your family and your team.

                ## Milestones
                1. Any agreement about what happens on a death found and read.
                2. One person named who could run things for the first month.
                3. Your will and the agreement checked against each other by a lawyer.
                4. Business partners told the plan.

                ## Notes
                Ask an accountant about tax and value at the same time. For a one-person business, a simple handover page may be the most useful part.
              priority: low
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Your will and any business agreement say the same thing, and a named person could run the business for a month."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Find any partnership or shareholder agreement and read the part about death"
                - "Name one person who could keep the business running for a month"
                - "Ask a lawyer whether your will and the agreement fit together"
                - "Write a one-page handover with key clients, suppliers and dates"
                - "Update the handover page after your year-end @recurring(yearly)"
            - name: Leaving someone out, handled with care
              description: |-
                ## Purpose
                Leaving out a relative is sometimes the right choice, and it can also end in a dispute. People challenge wills when they think someone was confused, pressured or simply forgotten. A calm reason, independent advice and good records make your choice harder to undo.

                ## Milestones
                1. Your reason written in two factual sentences, without insults.
                2. The person's possible claim explained by a lawyer.
                3. A choice made between nothing, a small gift and an explanation.
                4. Notes of the advice kept with your papers.

                ## Notes
                In some countries a child or a spouse cannot be left out, or only for reasons set by law. Be careful what you write about people, because others may read it. Let the lawyer decide where the reason should be kept.
              priority: low
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A lawyer has explained the risk of a claim, and your choice and reason are recorded in the way they advised."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write your reason in two factual sentences"
                - "Ask a lawyer whether this person could make a claim"
                - "Compare leaving nothing with leaving a small gift"
                - "Keep the lawyer's notes with your will papers"
            - name: Will that respects your faith's inheritance rules
              description: |-
                ## Purpose
                Several faiths have teachings on how an estate should be shared, on debts or on giving to charity. You may want a will that honours those teachings and also stands up in the courts where you live. That takes two conversations: one with your teacher or scholar, and one with a lawyer.

                ## Milestones
                1. The teaching you follow explained by someone you trust in your faith.
                2. Any difference from local law listed.
                3. A lawyer found who has written wills like this before.
                4. A will signed that both of them have looked over.

                ## Notes
                Teachers and traditions differ, so follow the guidance of your own community. The will must still meet the signing rules where you live.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A signed will follows the teaching you hold and the law where you live, checked by your faith teacher and a lawyer."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Write down the questions you have about your faith's teaching"
                - "Ask a teacher or scholar you trust to explain it"
                - "Ask your community for a lawyer who has done this before"
                - "Have both people look over the draft before you sign"
---

# Will Writing

This area is for anyone who wants a will that works, whether you own a home or just a phone and a savings account. It starts with eight free steps you can do at the kitchen table, then the full draft, the signing day and safe storage. After that come the habits that keep a will true, the words and rules worth knowing, the harder choices, the life events that change a will, and the special cases that need a lawyer.

What repeats is small: a weekly half hour until the will is signed, a quarterly look at your asset list, and one yearly date for rereading the will and ringing your executors. The Purchase decision, Meeting notes and Operational checklist templates pair with the projects that name them. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
