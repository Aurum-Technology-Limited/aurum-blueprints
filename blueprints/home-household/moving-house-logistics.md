---
id: home-household.moving-house-logistics
name: Moving House Logistics
description: "A calm path through a house move, from the first list and free boxes to quotes, address changes, moving day, the first night and unpacking the last box."
category: personal
version: 1.0.0
tags: [home-household, moving-house-logistics, everyone, moving-day, packing, change-of-address, removals, new-home]
author: Aurum Technology
starter_structure:
  templates:
    - purchase-decision
    - operational-checklist
  pillars:
    - name: Home & Household
      emoji: "🏠"
      description: "The place you live and the machinery that keeps it running: cleaning and chores, maintenance and repairs, renovations, moving house, garden, storage, utilities and the household routines everyone shares."
      pillarFrontmatter:
        review_cadence: monthly
      areas:
        - name: Moving House Logistics
          description: "Moving home end to end, covering packing, removals, address changes, utility transfers, keys and settling into the new place."
          projects:
            - name: Countdown page for the whole move
              description: |-
                ## Purpose
                Moving is dozens of small jobs with one fixed date, and much of the stress comes from holding them all in your head. One page that counts back from moving day, week by week, shows what must happen now and what can wait. It takes half an hour and a sheet of paper.

                ## Milestones
                1. Moving day, or your best guess, written at the top of the page.
                2. The weeks before it listed, with two or three jobs in each.
                3. Anything with a waiting time, such as internet or a school place, put in the earliest week.
                4. The page put where everyone in the home can see it.

                ## Notes
                If you have no date yet, use a guess and shift the page when you know.

                Before you start: this plan is general information to help you organise your own affairs. It is not legal advice, and following it does not make anyone your lawyer. Rules differ between countries and change often, so check decisions that matter, and anything you sign, with a qualified lawyer or the official authority in the country concerned.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One page shows every week from today to moving day, with no more than three jobs in each."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write your moving date or best guess at the top of a page"
                - "List the weeks between now and then"
                - "Put two or three jobs in each week"
                - "Show the page to everyone who is moving with you"
            - name: Moving folder for every paper and message
              description: |-
                ## Purpose
                On moving day somebody will ask for a contract, a booking number or the agent's phone number, and it will be buried in an old email. One paper folder and one phone folder hold it all. Start now with whatever you already have.

                ## Milestones
                1. One paper envelope and one folder on your phone, both named for the move.
                2. Contracts, quotes, receipts and booking numbers saved in them.
                3. One contact list for agent, landlord, movers, helpers and suppliers.
                4. The paper folder kept out of the boxes and with you on the day.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Contracts, bookings and every phone number for the move can be found in under a minute in one folder."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Make one envelope and one phone folder for the move"
                - "Search your inbox for every message about the move and save it there"
                - "Write one list of the names and phone numbers you may need"
                - "Give a paper copy of the contact list to someone else"
            - name: Room list of what is coming with you
              description: |-
                ## Purpose
                Movers, van sizes and box counts all depend on one thing: how much you own. Walk through each room and list the large pieces, then guess the boxes. You will get truer quotes, and you will notice what is not worth moving at all.

                ## Milestones
                1. Every large piece of furniture listed by room.
                2. A rough number of boxes written for each room.
                3. Things that are not coming marked, with where they will go.
                4. Awkward items such as a piano, fish tank or large screen flagged.

                ## Notes
                Remember the loft, shed, cellar, bike store and anything you have lent to friends.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A list for every room shows the large items, a box estimate and what is not coming."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Walk through one room and list everything larger than a box"
                - "Guess the number of boxes for each room"
                - "Mark each thing that is not worth moving"
                - "Flag anything heavy, fragile or an odd shape"
            - name: Address change list started from your inbox
              description: |-
                ## Purpose
                Nobody remembers everyone who has their address. Your inbox, your bank statement and the post on the table already know. Building the list now, while nothing is urgent, means fewer lost parcels, missed bills and letters in the wrong hands later.

                ## Milestones
                1. Everyone who wrote to you in the last few months listed.
                2. Regular payments on your bank statement checked for more names.
                3. The list grouped into official, money, health, work or school, and personal.
                4. A column added for the date each one was told.

                ## Notes
                Letters sent to an old address can help a fraudster, so put banks and official bodies at the top.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A list of the people and organisations who hold your address is ready, with a column for the date each was told."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Search your inbox for the words account, delivery and statement"
                - "Go through one month of bank payments and add every name"
                - "Ask the AI agent to group the list with money and official bodies first"
                - "Add friends and family who send cards or parcels"
            - name: Free boxes and padding collected locally
              description: |-
                ## Purpose
                Boxes cost more than people expect, and many shops flatten good ones every day. Supermarkets, bookshops, offices and neighbours who have just moved are all worth asking. Towels, bedding and old newspaper can do the job of bubble wrap.

                ## Milestones
                1. Three places asked and a good day to collect agreed.
                2. Strong, clean, dry boxes in a few sizes flattened and stored.
                3. Small boxes kept for books and heavy things.
                4. Towels, sheets and newspaper set aside for padding.

                ## Notes
                Turn down boxes that are damp or smell of food, because they can attract pests or give way.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "At least ten strong, clean boxes and a pile of padding are ready without buying any."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask a nearby shop which day they put out strong boxes"
                - "Post in a local group asking for moving boxes"
                - "Flatten what you collect and store it somewhere dry"
                - "Set aside spare towels, bedding and newspaper for wrapping"
            - name: First three boxes packed
              description: |-
                ## Purpose
                The first box is the hardest to start, so begin with things you will not miss: out-of-season clothes, spare bedding, books already read. Three finished boxes take about an hour. They also show you how long packing really takes in your home.

                ## Milestones
                1. Three boxes packed with things you will not need before the move.
                2. Each box labelled with the room, the contents and a number.
                3. The time taken noted and used to plan the rest.
                4. The boxes stacked out of the way of doors and exits.

                ## Notes
                Write the label on the side as well as the top, so you can read it when boxes are stacked.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Three numbered and labelled boxes are packed, closed and stacked away from the exits."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose things you will not need until after the move"
                - "Fill one box and write the room and contents on its side"
                - "Note how long three boxes took you"
                - "Stack them somewhere that does not block a door"
            - name: Helpers asked early, with one job each
              description: |-
                ## Purpose
                Friends who offer to help mean it, but a vague request on the last evening rarely works. Asking early, with one clear job and a start and end time, makes it easy to say yes. Not every job needs muscle: someone can watch the children, bring food or wait in for the engineer.

                ## Milestones
                1. Three or four jobs written that a friend could do.
                2. One person asked for each, with a time and a place.
                3. A backup name noted for the most important job.
                4. Food, water and a thank you planned for everyone who comes.

                ## Notes
                If you have nobody nearby, ask at work or in a community or faith group, or price a few hours of paid help.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "At least two people, or one paid helper, have agreed to a named job at a set time."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List the jobs that do not need you in person"
                - "Message two people today and ask each for one specific job"
                - "Write down who is doing what and when"
                - "Choose someone to call if a helper drops out"
            - name: Questions to ask about both homes
              description: |-
                ## Purpose
                Small unknowns cause the worst moments on moving day: where the water shuts off, which bin goes out, who has the spare key. Ask whoever is leaving or letting your new home, and answer the same questions for the one you leave. It costs nothing and saves hours.

                ## Milestones
                1. One list of questions written, covering keys, meters, heating, bins, parking and post.
                2. The list sent to the landlord, agent, seller or housemates at the new place.
                3. The same list answered for the home you are leaving.
                4. The replies saved in your moving folder.
              priority: low
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "You have written answers on keys, meters, heating, bins and parking for the new home, and have left the same for the old one."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write ten things you would want to know on your first night"
                - "Send the questions to whoever is handing over the new home"
                - "Write your own answers for the person moving into yours"
                - "Save the replies where you can find them without internet"
            - name: Moving budget with a cushion
              description: |-
                ## Purpose
                Van hire is only part of the cost. Overlapping rent or loan payments, cleaning, takeaway food, new keys and a day off work can all land in the same month. A one-page budget with a cushion for surprises tells you early what you can afford and what to do yourself.

                ## Milestones
                1. Every likely cost listed, with real quotes where you have them.
                2. A cushion added for things you have not thought of.
                3. Costs that fall due before the move marked with dates.
                4. A running total compared with the plan each week.

                ## Notes
                Ask your employer, your landlord and local support services whether any help with moving costs is available to you.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "One page shows every expected cost, the cushion and what has been spent so far."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "List every cost you can think of, from van to takeaway"
                - "Mark which bills fall due before moving day"
                - "Add a cushion for surprises"
                - "Compare what you have spent with the moving budget @recurring(weekly:fri)"
            - name: Firm, van or friends decided
              description: |-
                ## Purpose
                How you move shapes everything else: the cost, the date and how tired you will be. A full removal firm, a person with a van, a van you drive yourself, or friends and a few trips can each be right. Decide from your own list, stairs, budget and back, not from habit.

                ## Milestones
                1. The box count and large items from your room list used as the starting point.
                2. Cost, effort and risk written beside each option.
                3. Anything friends could not safely lift ruled out for them.
                4. One option chosen, with a second choice noted.

                ## Notes
                If money is short but lifting is hard, price an hour or two of help for the heavy pieces only.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One way of moving is chosen, with its cost, the reason and a second choice written down."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write your box count and heaviest items at the top of a page"
                - "List three ways you could do the move and what each would cost"
                - "Cross out any option that needs lifting nobody should do"
                - "Choose one and tell the people involved"
            - name: Removal quotes compared like for like
              description: |-
                ## Purpose
                Two quotes for the same move can differ because one includes packing, stairs and waiting time and the other does not. Give three firms the same list and ask the same questions, and the prices become comparable. Firms that ask to see your things, in person or by video, can give a truer price.

                ## Milestones
                1. Three firms sent the same room list and dates.
                2. Each quote in writing, with what is and is not included.
                3. Insurance, waiting time, cancellation and payment terms compared.
                4. Reviews and any trade body membership checked at the source.

                ## Notes
                Start from the **Purchase decision** template. The cheapest quote is no bargain if it leaves out the stairs.
              priority: medium
              deadlineOffsetDays: 35
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Three written quotes sit side by side on the same terms, and one firm is booked in writing."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Send the same list and photos to three firms"
                - "Ask what happens if you need to change the date"
                - "Check each firm's address, reviews and membership claims"
                - "Book one in writing and save the confirmation"
            - name: Hired van booked and insured
              description: |-
                ## Purpose
                Driving a hired van yourself can save money if the size and the paperwork are right. Hire companies differ on age limits, licence type, deposit and what their cover includes. Sort this out weeks ahead and you will not be turned away at the counter.

                ## Milestones
                1. The van size matched to your room list.
                2. Your licence, age and documents checked against the hire company's rules.
                3. Insurance terms read, including the excess and who may drive.
                4. Straps, blankets and a trolley reserved.

                ## Notes
                Know the height of the van before you set off, and check it against bridges, car parks and archways on the route. Vans have weight limits too, so ask the company.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A van of the right size is booked in the name of someone allowed to drive it, and the cover has been read."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask the hire company which van suits your list"
                - "Check that your licence covers that size of vehicle"
                - "Read what the insurance leaves out"
                - "Reserve straps, blankets and a trolley with the van"
            - name: Cover for belongings during the move
              description: |-
                ## Purpose
                People often find out after something breaks that nobody's insurance covered it. Your home insurer, the removal firm and the van company may each cover some of the trip, or none of it. One call to each, before you pack, shows you any gap while there is time to close it.

                ## Milestones
                1. Your current contents policy checked for cover during a move.
                2. The removal firm's limits and exclusions in writing.
                3. Cover at the new address starting on the day you get the keys.
                4. Photos taken of valuable and fragile things before packing.

                ## Notes
                Boxes you pack yourself may be treated differently from boxes the firm packs, so ask. If an answer is unclear, get it in writing.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "You have written confirmation of what is covered on the day, by whom, and from what date the new home is covered."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Call your insurer and ask what is covered while you move"
                - "Ask the mover for their limits and exclusions in writing"
                - "Photograph anything valuable before it is wrapped"
                - "Check that your contents cover still matches what you own @recurring(yearly)"
            - name: Parking, lifts and stairs arranged at both ends
              description: |-
                ## Purpose
                A van parked two streets away can add hours to the day. Buildings may have rules about moving times or booking the lift, and some streets need a permit. This is dull work that pays off more than any packing trick.

                ## Milestones
                1. A legal place for the van found at both addresses.
                2. Any permit, notice or lift booking requested in time.
                3. Narrow stairs, low ceilings and tight corners pointed out to the movers.
                4. Neighbours at both ends told the date.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The van has a legal place to stop at both ends, and any permit or lift booking is confirmed in writing."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask the building manager or local authority about rules for moving vans"
                - "Look at both streets at the time of day you will move"
                - "Book the lift or reserve the parking space"
                - "Leave a friendly note for the neighbours with the date"
            - name: Furniture measured against doors and rooms
              description: |-
                ## Purpose
                The saddest sight of a move is a sofa stuck on the stairs. Measuring your largest pieces, and every door, corner and lift they must pass through, takes about an hour. It also lets you draw where things will go, so nobody carries the wardrobe twice.

                ## Milestones
                1. Height, width and depth of the largest pieces written down.
                2. Doors, stairs, lift and corners at the new place measured.
                3. Anything that will not fit sold, given away or taken apart.
                4. A simple room sketch showing where the big pieces go.

                ## Notes
                If you cannot visit, ask the agent, landlord or seller to measure the front door, stairs and main rooms for you.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every large piece is known to fit through the door and has a marked place on a room sketch."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Measure your five largest pieces of furniture"
                - "Get the sizes of the doors, stairs and lift at the new home"
                - "Draw each room and mark where the big pieces go"
                - "Decide what to do with anything that will not fit"
            - name: Moving date agreed with work and family
              description: |-
                ## Purpose
                Your moving date touches more people than it first seems: employer, school, landlord, helpers and anyone who depends on you for care. Choosing it with all of them in mind avoids a move in an exam week or on a deadline. Movers are often busiest at weekends and month ends, so a midweek date can be easier to book.

                ## Milestones
                1. Dates that are impossible for anyone crossed out.
                2. Time off requested for the day before, the day itself and the day after.
                3. Care for children, relatives or pets arranged for moving day.
                4. The date confirmed in writing by everyone who controls the keys.

                ## Notes
                If you are leaving a home where you are not safe, do not share this plan. Talk to a local domestic abuse service first, because they can help you plan in private. If you are in danger now, call your local emergency number.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "One date is confirmed in writing by both ends, and work and care are covered for the days around it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List everyone whose week the move will affect"
                - "Cross out the dates that cannot work"
                - "Request time off for the days around the move"
                - "Arrange care for anyone who should not be there on the day"
            - name: Storage between two homes
              description: |-
                ## Purpose
                Sometimes you must leave one home before the next is ready, or the new place is smaller than you hoped. Storage buys time, but the bills can carry on long after the need has passed. Choose it with an end date in mind.

                ## Milestones
                1. What needs storing listed, with a rough size.
                2. A friend's spare room or shed considered first.
                3. Two or three options compared on access, insurance and notice period.
                4. An end date set, with a plan for each thing.

                ## Notes
                Keep documents, medicine, valuables and anything you may need this month out of storage.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Everything in storage is on a list with photos, the cover is confirmed and there is a date to empty it."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "List what has to be stored and for how long"
                - "Compare two storage options on access, cover and notice"
                - "Photograph the load before the door is closed"
                - "Check the storage bill and decide what can come home @recurring(monthly:8)"
            - name: Post redirected and official addresses changed
              description: |-
                ## Purpose
                A letter that goes to your old door can mean a missed bill, a lost bank card or someone opening credit in your name. Mail redirection, where your postal service offers it, covers the gap. Then work through your address list in small batches, starting with money and official bodies.

                ## Milestones
                1. Mail redirection set up from the day you move, if it is available.
                2. Bank, tax, voting, licence and identity records updated.
                3. Insurers, employer, pension and any benefits office told.
                4. Every name on your address list ticked and dated.

                ## Notes
                Go to official websites by typing the address yourself. Some lookalike sites charge for changes that are free.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: operating
                output_kind: deliverable
                success_criteria: "Every name on the address list has a date beside it, and mail redirection, where offered, is active."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Look up mail redirection with your postal service"
                - "Update your bank and official identity records first"
                - "Change the next five addresses on the list @recurring(weekly:tue)"
                - "Save each confirmation in your moving folder"
            - name: Final meter readings and accounts on moving day
              description: |-
                ## Purpose
                Arguments over old bills are hard to win without proof. A dated photo of each meter at both homes, on the day the keys change hands, settles most of them quickly. Tell suppliers your dates ahead of time, so you are not billed for someone else's use or left without power.

                ## Milestones
                1. Suppliers at the old home told your leaving date.
                2. The supplier for each service at the new home found.
                3. Meters at both homes photographed on the day.
                4. Final bills checked against the photos and paid.

                ## Notes
                Ask the landlord, agent or seller which services come with the home and which you must set up yourself.
              priority: high
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Dated meter photos exist for both homes, and the final bills from the old one match them."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List the services at both homes: power, gas, water, internet and local taxes"
                - "Tell each supplier the date you leave"
                - "Photograph every meter on the day at both addresses"
                - "Compare the final bills with your photos before you pay"
            - name: Internet and phone ready for the first week
              description: |-
                ## Purpose
                Getting a connection moved or started can take weeks, and it is one of the first things people miss. Book it as soon as the date is firm, and plan how you will manage if it is late. This matters most if you work, study or talk to family online.

                ## Milestones
                1. Your current contract checked for moving and leaving terms.
                2. Options at the new address checked, both fixed line and mobile.
                3. An installation date booked, or mobile data ready to fill the gap.
                4. Old equipment returned and the receipt kept.
              priority: medium
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "An installation date or a working mobile backup is confirmed for the first week in the new home."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask your provider what happens when you move"
                - "Check mobile signal and internet options at the new address"
                - "Book the installation for the earliest date after you get the keys"
                - "Plan what you will use if the connection is late"
            - name: Doctor, school and local records moved
              description: |-
                ## Purpose
                Some places need weeks to pass on records or offer a place. If anyone in your home takes regular medicine, is in treatment, is pregnant or is at school, start this early. A gap in care is harder to fix than a missing box.

                ## Milestones
                1. Nearby doctors, dentists and schools that are taking new people found.
                2. Registration papers and proof of address gathered.
                3. Regular medicine arranged to cover the changeover.
                4. Records asked for, with a copy kept by you.

                ## Notes
                Speak to your doctor or pharmacist before the move, not after it, about keeping prescriptions going.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Everyone who needs a doctor, a school or a regular prescription has a confirmed start or supply at the new address."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Ask your doctor how to keep prescriptions going through the move"
                - "Find out which local doctors and schools are taking new people"
                - "Ask what papers you need to register"
                - "Request copies of medical, dental and school records"
            - name: Packing a box that survives the trip
              description: |-
                ## Purpose
                Boxes tend to fail for three reasons: too heavy, half empty or badly taped. Learning to pack one properly takes twenty minutes and protects everything after it. Practise on kitchen things, because plates and glasses teach you the most.

                ## Milestones
                1. The bottom seam taped twice and a soft layer put in first.
                2. Heavy things at the bottom, light on top, with gaps filled.
                3. Plates stood on edge and glasses wrapped one by one.
                4. A gentle shake test passed with nothing moving inside.

                ## Notes
                Keep each box light enough to carry comfortably. Books go in small boxes.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One box of plates and glasses has been packed, shaken and carried across the room with nothing moving."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Watch or read one short guide to packing kitchen things"
                - "Tape the base twice and add a layer of towels or paper"
                - "Pack one box of plates on edge and fill every gap"
                - "Shake it gently, listen, and repack if anything moves"
            - name: Lifting and loading without getting hurt
              description: |-
                ## Purpose
                Strained backs and falls on stairs spoil a move far more than a broken plate. A few habits learned in advance protect you and your helpers: test the weight, clear the path, share the load and rest. Loading the van well also stops things sliding.

                ## Milestones
                1. Safe lifting advice read from a health or workplace safety body.
                2. Paths, stairs and lights sorted before anything heavy moves.
                3. The heaviest pieces carried by two people or on a trolley.
                4. The van loaded with the heaviest pieces nearest the cab, and strapped.

                ## Notes
                If you are pregnant, have a heart, back or joint problem, or have had surgery, ask your doctor what you should not lift. Nobody has to prove anything on moving day. Keep gas bottles, petrol and other fuel out of the van, because they can catch fire, and ask the mover or your waste service what to do with them.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Everyone who is lifting has seen the same safe lifting advice and agreed which pieces need two people."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read one official guide to lifting safely"
                - "Practise the lift with a half-full box held close to your body"
                - "Mark the pieces that need two people or a trolley"
                - "Sketch how the van will be loaded, heaviest first"
            - name: Taking furniture apart and finding the screws again
              description: |-
                ## Purpose
                Beds, tables and wardrobes are easier to move in pieces, but only if they go back together. A photo at each stage and one labelled bag of fixings per item make the difference. Try it on something small first, so you know which tools you need.

                ## Milestones
                1. Photos taken before and during each take-down.
                2. Screws and bolts in a sealed, labelled bag kept with the piece.
                3. The right tools in one small kit that travels with you.
                4. One piece taken apart and rebuilt as a trial.

                ## Notes
                Some flat-pack furniture gets weaker each time it is rebuilt. Check the maker's instructions, and move sturdy pieces whole if they fit.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One piece has been taken apart and rebuilt from your own photos with no screws left over."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose one small table or shelf for a trial run"
                - "Photograph each joint before you undo it"
                - "Bag the screws and label the bag with the piece's name"
                - "Put the tools you used in a kit marked for moving day"
            - name: Spotting moving scams before you pay
              description: |-
                ## Purpose
                Fake movers and fake landlords look for people in a hurry. The warning signs repeat: a price far below the rest, a large payment up front, no real address, pressure to decide today. Ten minutes of checking protects your money and everything you own.

                ## Milestones
                1. The common warning signs written in your own words.
                2. The firm's address, phone number and reviews checked in two separate places.
                3. A way of paying chosen that gives you some protection.
                4. A written contract seen before any money is sent.

                ## Notes
                If you think you have been tricked, contact your bank straight away, then report it to the police or consumer body where you live.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "The firm or landlord you are paying has passed your written checks, and the payment method gives you some protection."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your consumer body's advice on moving and rental scams"
                - "Check the firm's address on a map and call its listed number"
                - "Ask your bank which ways of paying protect you"
                - "Say no to anyone who wants the full price before moving day"
            - name: Sunday moving check-in
              description: |-
                ## Purpose
                Between now and the day, something will change every week. Fifteen minutes each Sunday with everyone who is moving, or alone with a hot drink, keeps the plan honest. Look at what was done, what slipped and the next three jobs.

                ## Milestones
                1. A fixed time set for the check-in.
                2. Last week's jobs ticked, moved or dropped.
                3. Three jobs for the week ahead, each with a name beside it.
                4. The check-in held every week until the move is over.

                ## Notes
                Pick another day if Sunday is taken. The habit matters, not the day.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The check-in has happened every week since it started, and each job for the coming week has a name beside it."
                cadence: rolling
              tasks:
                - "Agree a fixed time for a weekly check-in"
                - "Review the countdown page and set three jobs for the week @recurring(weekly:sun)"
                - "Move anything that has slipped twice to a person who can do it"
            - name: Packing rhythm of a few boxes a week
              description: |-
                ## Purpose
                Packing everything in the last two days is how plates get broken and tempers lost. A few boxes a week, starting with what you use least, spreads the work. By the final week only daily things should be left.

                ## Milestones
                1. Rooms listed from least to most used.
                2. A weekly number of boxes set from the time you really have.
                3. Every box numbered, with its contents on one shared list.
                4. Only daily things left unpacked one week before the move.

                ## Notes
                If your time or energy is short, two boxes a week still counts. Start sooner instead of rushing.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The weekly number of boxes has been reached each week, and only daily things remain in the last week."
                cadence: rolling
              tasks:
                - "Put your rooms in order from least to most used"
                - "Divide the boxes you expect by the weeks you have left"
                - "Pack this week's boxes and add them to the list @recurring(weekly:wed)"
                - "Photograph the contents of any box you may need to find fast"
            - name: Unpacking one room at a time
              description: |-
                ## Purpose
                New homes stay in boxes when every room is half done. Finish one room completely, starting with the bedrooms and the kitchen, and you have somewhere to rest and eat while the others wait. Anything still sealed after a few months is telling you something.

                ## Milestones
                1. Beds made up on the first night.
                2. The kitchen working well enough to cook a simple meal.
                3. One room a week finished, with its boxes flattened and gone.
                4. Boxes still closed after three months opened and decided on.

                ## Notes
                Pass your boxes on. The group you got them from will be glad of them.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: deliverable
                success_criteria: "Every room is finished, all the boxes have left, and nothing is still sealed three months after the move."
                cadence: phased
                effort_hours_estimate: "12"
              tasks:
                - "Make up the beds before you unpack anything else"
                - "Set up the kitchen so you can cook one simple meal"
                - "Finish unpacking the next room and flatten its boxes @recurring(weekly:sat)"
                - "Offer your empty boxes to someone who is about to move"
            - name: Post and missed address watch
              description: |-
                ## Purpose
                However careful your list, a few senders will slip through. For the first year, treat every redirected letter as a message about something you forgot. Catching them while redirection still works keeps your money and identity safe.

                ## Milestones
                1. The end date of your mail redirection in the calendar.
                2. Each redirected letter used to update one more address.
                3. Someone at the old home willing to pass on anything that arrives.
                4. Three months in a row with nothing sent to the old address.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three months have passed with no post arriving at the old address, before redirection runs out."
                cadence: rolling
              tasks:
                - "Put the end date of your mail redirection in the calendar"
                - "Tell every sender who still used the old address about the new one @recurring(monthly:15)"
                - "Ask whoever lives at your old address if anything has arrived"
            - name: Fault list for the new home
              description: |-
                ## Purpose
                You notice the most about a home in the first weeks, before you get used to the dripping tap. Writing every fault down with a photo and a date gives you a clear case if you rent, have just bought or have a building warranty. It also stops old damage being blamed on you.

                ## Milestones
                1. Every room checked in daylight for marks, leaks, damp and things that do not work.
                2. Each fault photographed and dated.
                3. The list sent to the landlord, agent, builder or lawyer, whichever applies.
                4. Replies and repair dates tracked until each fault is closed.

                ## Notes
                If you rent, check your agreement for how soon you must report what you find.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Every fault found in the first month is on a dated list with photos, and has been sent to the right person."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Walk through each room in daylight and photograph what is already damaged"
                - "Send the dated list to whoever is responsible"
                - "Look for new faults and chase open repairs @recurring(monthly:5)"
                - "Keep a note of every reply and promised date"
            - name: New area learned on foot or by bus
              description: |-
                ## Purpose
                A new place feels like home once you know where to get bread, a prescription and a bit of green. One small outing a week teaches you more than a map. Go at different times of day, and by the transport you will really use.

                ## Milestones
                1. Nearest food shop, pharmacy, clinic, transport stop and cash machine found.
                2. One free place to sit found, such as a library, park or community centre.
                3. One neighbour's name learned.
                4. Eight small outings done in two months.

                ## Notes
                If getting out is hard, ask a neighbour or a local group online. People like to share the places they love.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Eight outings have been done in two months, and you can name the nearest shop, pharmacy, clinic and transport stop."
                cadence: rolling
              tasks:
                - "List the five places you will need in the first week"
                - "Introduce yourself to one neighbour"
                - "Explore one new street, shop or bus route @recurring(weekly:sun)"
                - "Find one free place you would happily go back to"
            - name: Moving week planned day by day
              description: |-
                ## Purpose
                Everything left over arrives at once in the last week. Giving each day its own job, from using up the freezer to the final wash, keeps the evening before calm. Write it down now, while you can still think.

                ## Milestones
                1. A page with each day of the last week and its one main job.
                2. Fridge and freezer emptied and defrosted in the time the manual says.
                3. Bookings confirmed with movers, helpers and key holders.
                4. The evening before kept free for rest and a last check.

                ## Notes
                Never disconnect or fit a gas cooker yourself. Book a qualified gas engineer for both homes as soon as you have a date.
              priority: medium
              deadlineOffsetDays: 50
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A written day-by-day plan covers the last week, and every booking has been confirmed again."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write one main job beside each day of the last week"
                - "Plan meals that use up the fridge and freezer"
                - "Check the manuals for how to move the fridge and washing machine"
                - "Call the movers, helpers and key holder to confirm times"
            - name: Moving day run sheet
              description: |-
                ## Purpose
                On the day itself you will be asked a hundred questions. A single sheet with times, names, addresses and phone numbers answers most of them without you. It lets other people get on with things, and lets you eat lunch.

                ## Milestones
                1. Times for keys, van, lift and helpers in order on one page.
                2. Both addresses, parking notes and phone numbers at the top.
                3. One person named to check each room before the door is locked.
                4. Copies given to the driver and every helper.

                ## Notes
                The date on this project is only a guess. Change it to your real moving day.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The move has happened with a run sheet that the driver and every helper had in advance."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Put the day's times in order, starting with the keys"
                - "Add both addresses, parking notes and phone numbers"
                - "Ask the AI agent to turn your notes into a one-page run sheet"
                - "Send the sheet to the driver and helpers the day before"
            - name: First night bag and essentials box
              description: |-
                ## Purpose
                At ten at night, surrounded by boxes, you will want a toothbrush, a charger, clean sheets and something hot. Pack these with care and load them last. The bags stay with you, not in the van.

                ## Milestones
                1. One bag for each person, packed as if for a night away.
                2. One box with a pan or kettle, cups, toilet paper, bin bags, a torch and basic tools.
                3. Medicine, documents, keys and valuables kept on you.
                4. The box marked clearly and loaded last, so it comes out first.

                ## Notes
                Add what a baby, an older person or a pet needs overnight, plus any care equipment.
              priority: high
              deadlineOffsetDays: 55
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Everyone can wash, eat, take their medicine and sleep on the first night without opening another box."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down everything you used between dinner and breakfast today"
                - "Pack a night bag for each person"
                - "Fill one marked box with things for the first evening and morning"
                - "Put medicine, documents and valuables in the bag you will carry"
            - name: Keys handed back and collected
              description: |-
                ## Purpose
                Missing keys can hold up a whole move, and old keys in the wrong hands are a risk. Count every key, fob and permit at the old home, and get a receipt when you hand them over. At the new place, ask who else might still have a copy.

                ## Milestones
                1. Every key, fob, gate card and parking permit gathered and counted.
                2. The handover time and place agreed in writing at both ends.
                3. A dated receipt or message for the keys you returned.
                4. A decision made about changing locks or codes at the new home.

                ## Notes
                If you rent, ask the landlord before you change any lock. Reset the codes on key safes, alarms and smart locks too.
              priority: medium
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "All the old keys are returned with a receipt, and you know who can open the new front door."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Gather every key, fob and permit you hold, including lent copies"
                - "Agree a time and place for both handovers"
                - "Ask for a dated receipt when you give the keys back"
                - "Find out who else may still have a key to the new place"
            - name: Last look round the old home
              description: |-
                ## Purpose
                Once the door closes it is hard to go back for the charger behind the bed. A slow final walk with a list and a phone camera catches forgotten things and records how you left the place. That record protects you if anyone questions it later.

                ## Milestones
                1. Every cupboard, drawer, shelf and outdoor space opened and checked.
                2. Photos or a video of each empty room taken on the day.
                3. Windows shut, lights off, and water and heating left as agreed.
                4. Anything left for the next person noted, such as manuals.

                ## Notes
                Look behind doors, on top of cupboards, and in the oven, the washing machine and the letterbox.
              priority: medium
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Every space has been opened, dated photos of each empty room are saved, and nothing of yours was left behind."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write a short list of hiding places in your home"
                - "Walk every room with the list once it is empty"
                - "Film each empty room slowly in good light"
                - "Take five quiet minutes to say goodbye to the place"
            - name: First-day safety check in the new home
              description: |-
                ## Purpose
                Before the boxes are open, spend twenty minutes learning how to keep everyone safe here. Find the water, gas and electricity shut-offs, test the alarms and check that every exit opens. Do it in daylight, because the night you need it will be dark.

                ## Milestones
                1. Water, gas and electricity shut-offs found and shown to everyone.
                2. Smoke alarms tested, and carbon monoxide alarms too where something burns fuel.
                3. Every door and window that is a way out opened once.
                4. The full address and the emergency number written by the door.

                ## Notes
                If you smell gas, do not touch any switches. Leave, and call the gas emergency line from outside. If an alarm is missing or a socket looks burnt, tell the landlord or a qualified electrician straight away. Ask your fire service how often to test alarms.
              priority: high
              deadlineOffsetDays: 62
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "Everyone in the home can point to the shut-offs and two ways out, and the alarms have been tested."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find the water, gas and electricity shut-offs and photograph them"
                - "Press the test button on every smoke and carbon monoxide alarm"
                - "Open every door and window you might need in a fire"
                - "Write the new address by the door for anyone calling for help"
            - name: Moving with children
              description: |-
                ## Purpose
                Children can hear about a move late and feel it only as a loss. Telling them early, giving them one real choice and keeping bedtime the same can help more than any treat. This is for parents and carers who want a child to arrive feeling it is their home too.

                ## Milestones
                1. The move explained in plain words, with time for questions.
                2. One real choice given to each child, such as where the bed goes.
                3. Goodbyes arranged with friends, teachers and favourite places.
                4. The child's room set up first, with familiar bedding and toys.

                ## Notes
                Some clinginess, broken sleep or anger is common for a while. If it goes on or worries you, talk to the school or your doctor. Fix tall furniture and televisions to the wall before small children play near them, because they can tip over.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: deliverable
                success_criteria: "Each child has made one choice about the new home, said their goodbyes and slept in a set-up room on the first night."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Tell the children about the move and ask what they want to know"
                - "Let each child pack and decorate one box of their own"
                - "Plan one goodbye with a friend or a favourite place"
                - "Ask each child how they feel about the move @recurring(weekly:thu)"
            - name: Moving with a pet
              description: |-
                ## Purpose
                Animals cannot be told what is happening, so they go by smell and routine. A quiet room, familiar bedding and the same feeding times help them through. The paperwork matters too, because a frightened pet in a new street can get lost.

                ## Milestones
                1. The vet asked about travel, settling in and passing on records.
                2. Microchip and tag details updated with the new address and phone number.
                3. A closed, quiet room planned at both homes on the day.
                4. The new home checked for gaps, poisonous plants and open windows.

                ## Notes
                Ask your vet how long to keep a cat indoors after the move, and how to move fish, birds or reptiles safely. If you rent, get permission for pets in writing.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Your pet's microchip and tag show the new details, and it spent moving day in a quiet, closed space."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Ask your vet for advice on moving your particular animal"
                - "Find out how to update the microchip record"
                - "Choose who looks after the pet on moving day"
                - "Pack a bag with food, bedding, medicine and papers for the animal"
            - name: First move into a place of your own
              description: |-
                ## Purpose
                Setting up on your own for the first time, after a family home, a hostel or care, comes with jobs nobody thinks to mention. You do not need everything on day one. Start with somewhere to sleep, something to cook in and a way to pay the bills.

                ## Milestones
                1. A short list of true first-week needs, with what you can borrow.
                2. Rent, bills and who pays what written down.
                3. Key papers gathered: identity, health, bank and tenancy.
                4. One person named to call when something goes wrong.

                ## Notes
                Cook three simple meals and wash one load of clothes before you go. Both are easier to learn with someone nearby.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "You have slept a week in the new place with what you need, and you know what is due, when and to whom."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "List what you really need for the first seven days"
                - "Ask the people around you what they could lend or give"
                - "Write down the rent date, the bills and who pays them"
                - "Practise three cheap meals before you leave"
            - name: Moving an older or ill relative
              description: |-
                ## Purpose
                Moves are harder when health, memory or energy is limited. Your job is to keep the person in charge of the choices while you take on the calls and the lifting. Familiar things in familiar places will help them settle more than anything new.

                ## Milestones
                1. The person's own wishes written down first.
                2. Doctor, pharmacy, care and equipment arranged at the new address before the day.
                3. A quiet place for them to be on moving day, with someone they trust.
                4. Their room set up like the old one, down to the lamp and the chair.

                ## Notes
                Ask their doctor or care team what to plan for, above all with dementia, oxygen, mobility equipment or regular nursing.
              priority: medium
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "Care, medicine and equipment were in place on the first day, and the person helped choose how their room was set up."
                cadence: phased
                effort_hours_estimate: "12"
              tasks:
                - "Ask them which ten things matter most to bring"
                - "Take photos of their room so you can set it up the same way"
                - "Arrange care, medicine and equipment at the new address"
                - "Call or visit to see how they are settling @recurring(weekly:wed)"
            - name: Two homes merged into one
              description: |-
                ## Purpose
                Moving in with a partner, a friend or family means two kettles, two sofas and two ideas of normal. Decide what stays before the vans arrive and you will not be doing it on the pavement. Talk about money and space at the same time, so nobody feels like a guest.

                ## Milestones
                1. Both lists of furniture compared, with one choice made for each double.
                2. Some space that belongs to each person agreed.
                3. Costs, bills and names on the contract settled.
                4. A date set to talk about how it is going.

                ## Notes
                Put who owns what in writing, however well you get on. If you are buying or signing together, get legal advice for your own situation.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Every double has one keeper, each person has a space of their own, and costs and ownership are written down."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Swap lists of the large things each of you owns"
                - "Choose between doubles one pair at a time"
                - "Agree who pays for what and who owns what, and write it down"
                - "Book a talk for a month after the move"
            - name: Moving on a very small budget
              description: |-
                ## Purpose
                It is possible to move with very little money if you start early and ask widely. Fewer things, free boxes, a quiet midweek day and shared transport all help. Some employers, charities, landlords and public services offer help, but you may need to apply before the move.

                ## Milestones
                1. A list of what can be borrowed, shared or given.
                2. Help available where you live checked before the move.
                3. Loads cut down so a smaller van, a shared trip or public transport will do.
                4. The cheapest safe day and time chosen.

                ## Notes
                Do not cut the things that keep you safe, such as insurance on the van, a second person for heavy lifting and time to sleep.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The move is planned within the amount you have, with help requested from at least two places."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Ask a local advice service what help with moving costs exists"
                - "Look for someone sharing a van in the same direction"
                - "Cut your load by one third before you price anything"
                - "Check free and borrowing groups for what you still need @recurring(weekly:mon)"
            - name: Moving when you are disabled or unwell
              description: |-
                ## Purpose
                Standard advice assumes you can lift, stand and rush. If you cannot, the plan needs more help, more rest and earlier calls. Start with what must work on the first night: getting in, the bathroom, your bed, your equipment and your medicine.

                ## Milestones
                1. Access at the new home checked, from the street to the shower.
                2. Equipment, adaptations and care moved or booked ahead of time.
                3. Packing split into short sessions, with someone else doing the lifting.
                4. A rest place set aside for you on the day.

                ## Notes
                Ask your doctor, an occupational therapist or a disability organisation about help with adaptations and moving. Start early, because there can be a wait.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The first night's essentials, from access to equipment and medicine, were checked and in place before moving day."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "List what must work for you on the first night"
                - "Ask for photos and measurements of the entrance, bathroom and bedroom"
                - "Call your equipment or care provider about the new address"
                - "Plan packing in short sessions with rest days between"
            - name: Long-distance move with an overnight gap
              description: |-
                ## Purpose
                When the new home is a day or more away, your things and your household may arrive at different times. That gap needs a plan: where you sleep, what you carry and who meets the van. Shared loads can cost less, but they often come with a delivery window instead of a date.

                ## Milestones
                1. The delivery window confirmed in writing, with the latest possible date.
                2. Overnight stay, meals and rest stops planned for everyone.
                3. Everything needed for three to five days carried with you.
                4. Someone named to meet the van if you are delayed.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The delivery window is in writing, and you can live from what you carry until the van arrives."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Ask the mover for the earliest and latest delivery dates"
                - "Book the overnight stop, or ask someone who lives on the way"
                - "Pack what you need for three to five days without the van"
                - "Give the driver a second contact at the new address"
            - name: Shipping belongings to another country
              description: |-
                ## Purpose
                Sending a home overseas is part packing, part paperwork. Some things are banned, some are taxed and some cost more to send than to replace. An exact list, made early, helps you decide what goes by sea, what goes by air and what stays.

                ## Milestones
                1. Customs rules for household goods read on the destination country's official website.
                2. A numbered packing list with a value for each box.
                3. Three quotes compared, including port charges and delivery to the door.
                4. Insurance and the expected arrival date confirmed in writing.

                ## Notes
                Rules on food, plants, medicine, wood and vehicles can be strict. Check with customs, not with friends who moved years ago, and ask a tax professional about duty if you are unsure.
              priority: low
              frontmatter:
                mode: research
                output_kind: deliverable
                success_criteria: "A numbered, valued packing list is accepted by the shipper, and the customs rules have been checked at the official source."
                cadence: phased
                effort_hours_estimate: "12"
              tasks:
                - "Read the official customs page for people moving to your new country"
                - "Mark each large item ship, sell, store or give"
                - "Ask three shippers what is not included in the price"
                - "Number every box and write its contents and value on the list"
            - name: Plan B for when the date slips
              description: |-
                ## Purpose
                Sales fall through, builders run late and landlords change their minds. If you already know where you would sleep and where your things would go, a delay is annoying instead of frightening. This matters most when your move depends on other people's moves.

                ## Milestones
                1. The three most likely delays named.
                2. A place to stay for a week agreed with someone, or priced.
                3. Change and cancellation terms for the van, storage and internet noted.
                4. A decision date set for switching to plan B.

                ## Notes
                Ask your landlord, agent or lawyer when it is safe to give notice on your current home, and get the answer in writing.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page plan B names where you would sleep, where your things would go and the date you would switch to it."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Write down three ways the date could slip"
                - "Ask one friend or relative whether you could stay for a week"
                - "Note the change and cancellation terms for every booking"
                - "Ask whoever controls the keys whether the date still holds @recurring(weekly:mon)"
            - name: Claim for something lost or broken
              description: |-
                ## Purpose
                If a box goes missing or a table arrives in two pieces, act quickly and calmly. Contracts and policies often give you only a short time to report damage. Clear photos, your box list and one polite letter do more than an angry phone call.

                ## Milestones
                1. Damage or loss photographed and noted on the day.
                2. The mover or insurer told in writing within the time the contract allows.
                3. Proof gathered: box list, earlier photos, receipts and a repair quote.
                4. A reply received, and the next step known if the claim is refused.

                ## Notes
                If you cannot agree, ask a consumer advice body or the firm's trade association what to do next.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A written claim with photos and proof was sent within the contract's time limit, and its outcome is recorded."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Photograph the damage before you move or mend anything"
                - "Find the time limit for claims in the contract"
                - "Ask the AI agent to draft a short, factual claim letter from your notes"
                - "Chase the claim if there has been no reply @recurring(weekly:fri)"
            - name: Working from home kept going through the move
              description: |-
                ## Purpose
                If your desk is at home, the move lands on your job as well. Tell clients or colleagues early, protect a few key dates, and move the desk as its own small project. You want to lose a day, not a fortnight.

                ## Milestones
                1. The people who rely on you told which days you will be slow.
                2. Files backed up and checked before the computer is unplugged.
                3. The desk, chair and screen packed last and unpacked early.
                4. A backup place to work found near the new home.

                ## Notes
                If you run a business from home, check your lease, your insurance and any registration for the new address with the right authority.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "You were working again by the date you promised people, with files backed up and no deadline missed."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Check your calendar for deadlines near the moving date"
                - "Tell the people who rely on you when you will be offline"
                - "Back up your files and test that one opens"
                - "Find a library, cafe or friend's table near the new home with internet"
            - name: Frequent mover's reusable kit
              description: |-
                ## Purpose
                Some people move every year or two for study, work, the armed forces or rent. If that is you, each move should be easier than the last. A small kit and a saved set of lists turn it into a routine.

                ## Milestones
                1. Lists from this move saved and corrected while they are fresh.
                2. What went wrong, and what you would do differently, written on one page.
                3. A small kit kept together: tape, marker, bags, tools and straps.
                4. Belongings kept to what fits a known number of boxes.

                ## Notes
                Start from the **Operational checklist** template, so the next move begins with a list that already works.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "One saved checklist, one page of lessons and one kit are ready for the next move."
                cadence: cyclic
              tasks:
                - "Write three things you would do differently next time"
                - "Save your lists as a checklist you can reuse"
                - "Put tape, markers, bags and tools in one labelled box"
                - "Go over the moving kit and update the lists @recurring(yearly)"
---

# Moving House Logistics

This area takes you from the first list to the last flattened box. It starts with small jobs that cost nothing, then covers how to move, who to tell, how to pack and lift, the day itself and settling in. Later projects are for particular lives: children, pets, a first home, an older relative, a tiny budget, a long distance or a move overseas.

While the move is on, a short weekly check-in, a few boxes and a batch of address changes keep it moving. Afterwards it is one room a week, then a monthly look at faults and stray post. The Purchase decision and Operational checklist templates pair with it. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
