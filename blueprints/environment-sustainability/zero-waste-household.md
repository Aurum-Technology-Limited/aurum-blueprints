---
id: environment-sustainability.zero-waste-household
name: Zero Waste Household
description: "A practical way to put out less rubbish, starting with a look in your own bin, then refusing, reusing, refilling and buying in bulk where it suits your budget."
category: personal
version: 1.0.0
tags: [environment-sustainability, zero-waste-household, everyone, refills, reusables, bulk-buying, bin-audit, low-waste]
author: Aurum Technology
starter_structure:
  templates:
    - metrics-log
    - purchase-decision
  pillars:
    - name: Environment & Sustainability
      emoji: "🌱"
      description: "Living more lightly: home energy and carbon, waste and repair, sustainable transport and food, climate-aware money, local conservation and the household changes that actually move the numbers."
      pillarFrontmatter:
        review_cadence: quarterly
      areas:
        - name: Zero Waste Household
          description: "Reducing household waste through refills, reusables and bulk buying, and auditing the bin to find what to change next."
          projects:
            - name: One-week look in the bin
              description: |-
                ## Purpose
                Your bin already knows what to change first. For one week, keep a tally of everything that goes in: food packets, kitchen paper, bottles, wipes, parcels. You need a sheet of paper and a pen, and you may be surprised by which three things turn up most.

                ## Milestones
                1. A tally sheet kept by the bin for seven days.
                2. Everything thrown away marked under a handful of headings.
                3. The three most common items circled.
                4. One item noted that could stop this month at no cost.

                ## Notes
                Tally things as they go in, so nobody needs to dig. If you do sort a bag, wear gloves and keep away from glass, medical waste and anything sharp.
              priority: high
              deadlineOffsetDays: 10
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "One full week of rubbish is tallied, and the three most common items are circled."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write six headings on a sheet of paper and put it by the bin"
                - "Ask everyone at home to mark what they throw away"
                - "Add up the marks after seven days"
                - "Circle the three things that turn up most"
            - name: Using up what you have first
              description: |-
                ## Purpose
                The least wasteful product is the one already in your cupboard. Before you buy a single bamboo brush, finish the half bottles, old sponges, freezer bags and open packets you own. It saves money straight away, and it stops this becoming a new kind of shopping.

                ## Milestones
                1. Half-used things gathered by room.
                2. A use it first box set up in the kitchen or bathroom.
                3. A no duplicates rule agreed until each thing is finished.
                4. At least ten items finished, not thrown out.

                ## Notes
                Check the dates on food, medicine and sun cream. Do not use anything unsafe just to avoid waste.
              priority: high
              frontmatter:
                mode: operating
                output_kind: deliverable
                success_criteria: "At least ten half-used items have been finished, and nothing new was bought to replace them early."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Gather every open bottle and packet from one room"
                - "Set up a use it first box where you will see it"
                - "Use up one thing from the box @recurring(weekly:thu)"
                - "Cross anything you already own off the shopping list"
            - name: Five things to say no to
              description: |-
                ## Purpose
                Refusing costs nothing and needs no storage. Extra napkins, plastic cutlery, free samples and carrier bags arrive whether or not you want them. Picking five things and practising one polite sentence stops a steady stream of rubbish at the door.

                ## Milestones
                1. Five free or automatic things chosen.
                2. One short sentence ready for shops and takeaways.
                3. Cutlery and napkins switched off in any food app you use.
                4. Two weeks of saying no, with the misses laughed off.

                ## Notes
                If you need a straw, a bag or a printed receipt for health, access or returns, take it. This list is yours, not a rule for other people.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Five things are on your refuse list, and you have turned each one down at least once."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down the free things you were handed this week"
                - "Choose five you never really use"
                - "Practise one friendly sentence, such as no bag, thank you"
                - "Switch off cutlery and napkins in a food app"
            - name: Reusables you already own put to work
              description: |-
                ## Purpose
                Many homes already have bags, boxes, bottles, jars, cloths and flasks hiding at the back of a cupboard. Bringing them out, matching lids and putting each one where it is needed does more than buying a new set. Do this before you spend anything.

                ## Milestones
                1. Every bag, bottle, box, flask and cloth collected in one place.
                2. Lids matched, and broken ones mended or used for something else.
                3. Each item given a job and a place.
                4. Spare ones offered to someone who has none.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Every reusable you own has a job and a place, and you know what, if anything, is truly missing."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Collect every bag, box, bottle and flask in one place"
                - "Match the lids and check for cracks and smells"
                - "Put each one where you will reach for it"
                - "Offer the spares to a friend or neighbour"
            - name: Jars and tubs saved for a purpose
              description: |-
                ## Purpose
                Empty jars are useful up to the point where they take over a shelf. Decide what you need them for, such as lentils, screws, leftovers or a refill trip, and keep only that many. The rest can go to recycling or to someone who makes jam.

                ## Milestones
                1. A number set for how many jars and tubs to keep.
                2. Labels soaked off and lids checked.
                3. Each jar given a use.
                4. A rule set for extras, so the shelf does not fill up again.

                ## Notes
                Jars from shop-bought food are not made for boiling water, the freezer or home canning, because they can crack. Keep food only in containers that were made for food.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Every jar and tub you kept has a use, and the extras have been passed on or recycled."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Count the jars and tubs you have"
                - "Soak the labels off the best ones"
                - "Decide the use for each before it goes on the shelf"
                - "Offer extras to someone who makes jam or sorts small parts"
            - name: Bag, bottle and box by the door
              description: |-
                ## Purpose
                Reusables only work if they are with you. A folding bag, a bottle and a box cover most of what gets bought on the move. Keep them by the door or in the bag you carry, and give the habit a few weeks to settle.

                ## Milestones
                1. Three items chosen from what you have.
                2. A fixed spot found by the door or on your bag, bike, pram or wheelchair.
                3. Each one used at least once a week.
                4. A way found to get them home, washed and back in place.

                ## Notes
                If you forget, just buy the thing you need. One slip changes nothing.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Your bag, bottle and box have each been used at least twice in two weeks and are back in their spot."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose a bag, a bottle and a box you already have"
                - "Put them where you pick up your keys"
                - "Use one of them today"
                - "Add a spare bag to the coat or bag you use most"
            - name: Junk mail and leaflets cut off at source
              description: |-
                ## Purpose
                Leaflets, catalogues and addressed adverts often go from letterbox to bin without being read. A note on the door, an opt-out form or two and five minutes of cancelling can stop much of it. You do the work once, and the quiet lasts for a long time.

                ## Milestones
                1. A no junk mail note on the letterbox, if it works where you live.
                2. Any official opt-out service in your country used.
                3. Catalogues and unread magazines cancelled.
                4. Bills and statements switched to email, if that suits you.

                ## Notes
                Paper copies are the right choice for some people. Check first with anyone at your address who relies on printed letters.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The opt-outs are done, and no more than one or two pieces of unwanted post arrive in a week."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Keep every leaflet for a week to see who sends them"
                - "Search for an official mail opt-out service in your country"
                - "Cancel two catalogues or magazines nobody reads"
                - "Deal with any new leaflets that get through @recurring(quarterly)"
            - name: Household agreement on what you will try
              description: |-
                ## Purpose
                One keen person and three reluctant ones is a common way for this to fail. Ask everyone what they would happily change and what they want left alone, then start with the easy yes. If you live alone, make the same deal with yourself.

                ## Milestones
                1. Each person's one yes and one no written down.
                2. Two changes agreed for the next month.
                3. A rule agreed: no nagging and no bin inspections.
                4. A date set to see how it went.

                ## Notes
                Keep the favourites that matter to people. One change everybody sticks to beats ten that one person enforces.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Everyone in the home has agreed two changes for the next month, and each person's no has been respected."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask each person for one thing they would happily change"
                - "Ask each person for one thing that stays as it is"
                - "Choose two changes to begin with"
                - "Put a date in the calendar to talk about how it went"
            - name: One swap chosen from your own bin
              description: |-
                ## Purpose
                Long lists of swaps online are written for somebody else's bin. Take the thing that turned up most in yours and find one way to stop it: refuse it, reuse something, refill it or buy it differently. One change that lasts is worth more than twelve that do not.

                ## Milestones
                1. The most common item from your bin tally chosen.
                2. Three ways to cut it written down, starting with the free one.
                3. One of them tried for a month.
                4. The tally for that item checked again.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "The item that filled your bin the most has been cut for a month, with a count from before and after."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Take the top item from your bin tally"
                - "Write three ways to avoid it, the free one first"
                - "Try one of them for a month"
                - "Count that item for a week to see whether it dropped"
            - name: Bin baseline counted for a month
              description: |-
                ## Purpose
                You cannot see progress without a starting number. Counting bags for four weeks, or weighing them if you have scales, gives you an honest average. A normal month is best, not one with visitors or a house move.

                ## Milestones
                1. A way of counting chosen: bags, how full the bin is, or weight.
                2. Four weekly numbers written down.
                3. An average worked out.
                4. A goal set for the next three months that feels possible.

                ## Notes
                Start from the **Metrics log** template. To weigh a bag, stand on bathroom scales with it and then without it.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Four weekly numbers and their average are written down, with one goal for the next three months."
                cadence: phased
                effort_hours_estimate: "1"
              tasks:
                - "Decide whether you will count bags or weigh them"
                - "Write down this week's number on collection day"
                - "Work out the average after four weeks"
                - "Set one goal for the next three months"
            - name: Refill and loose-goods shops mapped
              description: |-
                ## Purpose
                Refill shops are the best-known place to buy without packaging, but not the only one. Markets, butchers, bakers, international food shops, pharmacies and some supermarkets sell things loose or take back containers. A simple map shows what you can reach on trips you already make.

                ## Milestones
                1. Shops, markets and deliveries within reach listed.
                2. What each one sells loose, refills or takes back noted.
                3. Opening times, step-free access and transport checked.
                4. Two places chosen that are on a route you already use.
              priority: medium
              deadlineOffsetDays: 30
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A map or list shows the places within reach that sell loose or refilled goods, with two on routes you already take."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Search for refill, zero waste and wholefood shops near you"
                - "Ask at a market or small grocer whether they fill your own bag"
                - "Write down what each place sells and when it opens"
                - "Update the map with new shops and changed hours @recurring(yearly)"
            - name: Refill prices compared with packets
              description: |-
                ## Purpose
                Refills are sometimes cheaper and sometimes much dearer, and the shelf rarely makes it clear. Working out the price per kilo or litre for ten things you buy often shows which ones to switch. Let the numbers decide, and spend your effort where it pays.

                ## Milestones
                1. Ten regular purchases listed, with pack size and price.
                2. The same ten priced loose or refilled.
                3. The ones that cost the same or less marked to switch.
                4. The dearer ones left alone, or bought in the biggest pack you can use up.

                ## Notes
                Count the cost and time of getting there too.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Ten regular items have a price per kilo or litre for both options, and you have decided which to switch."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose ten things from your last few receipts"
                - "Work out the price per kilo or litre for each"
                - "Write down the refill price on your next visit"
                - "Mark the ones that cost the same or less"
            - name: First five staples bought loose or in bulk
              description: |-
                ## Purpose
                Rice, oats, pasta, lentils and washing powder are easy places to begin, because many homes use them often and they keep well. Take your own containers, weigh them empty, and fill only what you will use. After one trip the whole thing stops feeling strange.

                ## Milestones
                1. Five things chosen that your home always uses up.
                2. Containers cleaned, dried and weighed empty.
                3. The first trip done, with small amounts of each.
                4. A decision made on which of the five to keep buying this way.

                ## Notes
                If anyone has a food allergy or coeliac disease, ask how the shop prevents mixing before you buy anything loose.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Five staples have been bought loose or in bulk once, and you have decided which to carry on with."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose five staples you always finish"
                - "Weigh your empty containers and write the weight on them"
                - "Buy a small amount of each on the first trip"
                - "Note the date and the cooking time on each jar"
            - name: Storage that keeps bulk food fresh
              description: |-
                ## Purpose
                Buying in bulk only saves waste if the food gets eaten. Moths, damp and forgotten bags can undo a good bargain in a month. Airtight containers, a date on every jar and one fixed shelf keep it honest, even in a small kitchen.

                ## Milestones
                1. A cool, dry and dark spot chosen.
                2. Airtight containers in use for flour, grains, nuts and pulses.
                3. Every container marked with what it is and when it was filled.
                4. Older stock kept at the front.

                ## Notes
                Freezing flour and grains for a few days is a common way to stop insects. Throw out anything that smells wrong, and ask your food safety authority about storage times.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three monthly checks have found no pests, no damp and nothing past its best."
                cadence: rolling
              tasks:
                - "Pick one cool, dry shelf for bulk food"
                - "Label each container with its contents and the date"
                - "Look over the bulk jars for pests, damp and old dates @recurring(monthly:11)"
                - "Plan one meal around whatever has been there longest"
            - name: Cling film, foil and kitchen roll replaced
              description: |-
                ## Purpose
                These three fill a lot of kitchen bins, and most of their jobs can be done by a plate, a lid or a cloth. A bowl with a saucer on top needs no cling film at all. Put the rolls somewhere awkward for a month and see how often you truly miss them.

                ## Milestones
                1. The jobs each roll does in your kitchen listed.
                2. A free replacement found for each job, such as a plate, a tub or an old towel.
                3. One basket for clean cloths and one for used cloths in the kitchen.
                4. One month with the rolls out of easy reach.

                ## Notes
                Keep a little kitchen roll for raw meat juices and accidents if you prefer. Wash cloths hot and dry them fully.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "A month has passed with the rolls out of reach, and you know how long a new roll now lasts."
                cadence: phased
                effort_hours_estimate: "1"
              tasks:
                - "Move the rolls to a cupboard that is slightly awkward"
                - "Cover tonight's leftovers with a plate"
                - "Turn an old towel into kitchen cloths and put them in a basket"
                - "Write the date on a new roll to see how long it lasts"
            - name: Coffee and tea without pods and packets
              description: |-
                ## Purpose
                For many homes the daily hot drink is the most regular piece of rubbish there is. Loose tea, ground coffee, a washable filter or a refillable pod can cut it without spoiling the pleasure. Change one drink at a time, and keep the taste you love.

                ## Milestones
                1. The weekly number of pods, bags or packets counted.
                2. One alternative borrowed or tried before buying.
                3. Grounds and leaves put to use, or composted where you can.
                4. A choice made that still tastes good after two weeks.

                ## Notes
                If you keep your machine, ask its maker about refillable pods or a take-back scheme.
              priority: low
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "You have counted your hot drink waste before and after one change, and decided what to keep."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Count the pods, tea bags or packets used this week"
                - "Try loose tea or fresh ground coffee before you buy any equipment"
                - "Borrow a pot, filter or press for a week"
                - "Ask the maker of your machine about refillable pods"
            - name: Packed lunches without throwaway wrapping
              description: |-
                ## Purpose
                Five packed lunches can easily mean twenty wrappers in a week. One box with a few small pots, filled from bigger packs, does the same job and often costs less. It works for children, office workers and anyone who eats on the move.

                ## Milestones
                1. One box and two or three small pots found for each person.
                2. Snacks portioned from large packs, loose food or leftovers.
                3. A quick routine for filling them in the evening or at the weekend.
                4. Four weeks with no single-use wrapping in the lunch.

                ## Notes
                Check school or workplace rules on nuts and other foods. Use a cold pack, or choose foods that are safe without one.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Packed lunches have gone four weeks with no single-use wrapping."
                cadence: rolling
              tasks:
                - "Find a box and small pots for each lunch"
                - "Choose three snacks to buy in one large pack"
                - "Portion the week's snacks into pots @recurring(weekly:sun)"
                - "Ask whoever eats the lunch what came home uneaten"
            - name: Takeaway and coffee in your own container
              description: |-
                ## Purpose
                A cup and a box from home can save a lid, a sleeve, a bag and a tub each time. Many cafes are happy to fill them, but some cannot because of hygiene rules. Asking before you order keeps it friendly.

                ## Milestones
                1. A clean, leakproof cup and box chosen.
                2. Three regular places asked whether they accept them.
                3. The right moment learned: ask first, then hand it over open.
                4. The cup and box used five times.

                ## Notes
                Wash them well between uses. When it is not possible, sit in and use a real cup, or just turn down the extras.
              priority: low
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "You know which of your regular places accept your own container, and have used one five times."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask your usual cafe whether it fills your own cup"
                - "Check that your box is clean, empty and does not leak"
                - "Hand it over before they start your order"
                - "Make a short list of the places that say yes"
            - name: Drinking water without single-use bottles
              description: |-
                ## Purpose
                Bottled water is a habit for some homes and a necessity for others, so find out first what the official advice is on tap water where you live. If it is safe, a jug in the fridge and a bottle by the door may be all you need. If it is not, larger refillable containers still cut the rubbish.

                ## Milestones
                1. The official advice on your tap water read.
                2. The reason you buy bottles named: taste, safety, habit or being out.
                3. One answer tried, such as a cold jug, a filter or a large refillable container.
                4. Places to refill when you are out noted.

                ## Notes
                Do not drink tap water if your water company or health authority advises against it. In an older building, ask the landlord or water company about the pipes.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "The number of single-use water bottles bought in a month has been counted and cut, within official safety advice."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look up the official advice on tap water in your area"
                - "Count the bottles you bought last month"
                - "Put a jug of tap water in the fridge if it is safe to drink"
                - "Find two places where you can refill when you are out"
            - name: One packaged food made from scratch
              description: |-
                ## Purpose
                Bread, hummus, yoghurt, sauces or biscuits: pick the one whose packets keep appearing in your bin. Making it yourself once or twice a month is enough to make a dent. Choose something you would enjoy making, because duty does not last.

                ## Milestones
                1. One packaged food chosen from your bin tally.
                2. A simple recipe tried twice and adjusted.
                3. The cost and time written beside the shop version.
                4. A decision made: make it often, make it sometimes or go back to buying.

                ## Notes
                Follow a tested recipe for anything you plan to store, such as pickles or preserves.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "One food that used to come in a packet has been made at home for three months, or dropped on purpose."
                cadence: rolling
              tasks:
                - "Choose the food packet that fills your bin most"
                - "Find one simple recipe that uses things you already have"
                - "Make a batch and freeze or share half @recurring(monthly:23)"
                - "Compare the cost and time with buying it"
            - name: Bathroom bin cut in half
              description: |-
                ## Purpose
                Bathroom rubbish is often bottles, cotton pads, wipes, razors and tubes. Bar soap, refills, washable pads and a razor that takes new blades deal with much of it, one at a time as things run out. Nothing needs replacing today.

                ## Milestones
                1. The bathroom bin tallied on its own for two weeks.
                2. The next three things to run out listed, with a lower-waste choice for each.
                3. Washable pads made or found, with a bag to wash them in.
                4. The bin counted again after two months.

                ## Notes
                Do not flush wipes, because they can block pipes. Keep using anything your doctor, dentist or pharmacist recommends, whatever it comes in.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The bathroom bin needs emptying half as often as it did before."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Tally the bathroom bin for two weeks"
                - "List the next three products that will run out"
                - "Cut an old flannel or T-shirt into washable pads"
                - "Ask a pharmacy or shop which products it refills"
            - name: Refillable cleaning bottles set up safely
              description: |-
                ## Purpose
                One good spray bottle can be filled again and again, and concentrates take up far less space than ready-made sprays. The risk is mixing things up. Clear labels and one product per bottle keep refilling both cheap and safe.

                ## Milestones
                1. Two or three sturdy bottles kept from products you have finished.
                2. Each bottle used only for the same product, with its name and instructions on it.
                3. A refill source found: a shop, a large container or a concentrate.
                4. A place out of children's reach chosen for all of it.

                ## Notes
                Never put cleaning products in food or drink bottles, and never mix leftovers. Follow the label on how much to dilute.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "At least two bottles have been refilled with the same product, and each has a clear label with its instructions."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Save the next spray bottle you finish"
                - "Copy the product name and safety warnings onto a label"
                - "Compare refills, concentrates and large containers"
                - "Choose a high or locked shelf for refills"
            - name: Period products that can be used again
              description: |-
                ## Purpose
                If you have periods, washable pads, period underwear or a cup can replace a lot of boxes and may save money over time. The cost at the start is the hard part, so begin with one item. This is a private choice, and nobody else in the home gets a vote.

                ## Milestones
                1. Three options compared on cost, comfort, washing and privacy.
                2. One item tried for one or two cycles.
                3. A washing and drying routine that suits your home.
                4. A decision made to carry on, mix or go back.

                ## Notes
                Follow the maker's advice on cleaning and on how long to wear each product. Ask a nurse, doctor or pharmacist first if you use a coil, have a health condition or feel unsure about a cup.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One reusable option has been tried for at least one cycle, and you have decided what suits you."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Compare pads, underwear and cups in one short table"
                - "Take any question you have to a nurse or pharmacist"
                - "Find out whether a local charity or clinic gives out free products"
                - "Try one item at home on a light day"
            - name: Weekly shop with less packaging
              description: |-
                ## Purpose
                Much of a home's packaging walks in with the weekly shop. A list, your own bags and three rules, such as loose over wrapped, big over small and nothing wrapped twice, change what comes home. You do not need a special shop for any of it.

                ## Milestones
                1. A shopping list with three packaging rules at the top.
                2. Bags and a box packed before you leave.
                3. One item changed each week, not the whole basket.
                4. Eight weekly shops done this way.

                ## Notes
                If someone else shops for you, or it is delivered, add the rules to the order notes and ask for fewer bags.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Eight weekly shops have followed your three rules, and one item in your basket has changed most weeks."
                cadence: rolling
              tasks:
                - "Write three packaging rules at the top of your shopping list"
                - "Put bags and a box by the door the night before"
                - "Do the weekly shop by your three rules @recurring(weekly:sat)"
                - "Compare one wrapped item with its loose version"
            - name: Refill run once a month
              description: |-
                ## Purpose
                Refilling falls apart when it needs a special trip every week. One run a month, on a day you are already nearby, with a standing list and containers ready, keeps it easy. If you cannot carry much, do dry goods one month and liquids the next.

                ## Milestones
                1. A standing list of what you refill.
                2. Containers washed, dried and waiting in one bag.
                3. The run tied to an errand, a payday or a friend.
                4. Four months in a row completed.

                ## Notes
                Liquids are heavy. A trolley, a rucksack or a refill delivery may suit you better than your arms.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Four monthly refill runs have been done, each from the standing list."
                cadence: rolling
              tasks:
                - "Write your standing refill list"
                - "Keep one bag for empty, clean containers"
                - "Do the refill run from your list @recurring(monthly:19)"
            - name: Fewer parcels from online shopping
              description: |-
                ## Purpose
                Each small order brings its own box, tape and padding. Keeping a running list and ordering once a month cuts parcels, delivery costs and impulse buys together. It works for people who depend on delivery too, because the goods still come, only in fewer boxes.

                ## Milestones
                1. The number of parcels in the last month counted.
                2. One running list in place of buying on the spot.
                3. One order day a month, with a collection point or grouped delivery if offered.
                4. Boxes and padding saved, reused or given to someone who posts things.

                ## Notes
                Urgent needs such as medicine are not part of this. Check sizes and reviews first, because returns mean more packaging.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Fewer parcels have arrived in each of the last three months than in the month you first counted."
                cadence: rolling
              tasks:
                - "Count the parcels that arrived last month"
                - "Start one list for things you would normally order at once"
                - "Place one grouped order from the list @recurring(monthly:16)"
                - "Save clean boxes and padding for someone who sells or posts things"
            - name: Monthly bin count and one lesson
              description: |-
                ## Purpose
                A number once a month keeps this real and takes two minutes. Write down how many bags went out, what filled them and one thing you learned. Good months and bad ones both count, because visitors, illness and birthdays are part of life.

                ## Milestones
                1. The count written in the same place on the same date.
                2. One line on why it went up or down.
                3. One lesson carried into next month.
                4. Six months of numbers in a row.

                ## Notes
                A higher number is not a failure. It is the most useful kind of month to write a note about.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Six monthly counts are written down, each with one line about what changed."
                cadence: rolling
              tasks:
                - "Choose where the monthly number will live"
                - "Write down the month's bag count and one lesson @recurring(monthly:3)"
                - "Show the numbers to everyone at home"
            - name: One new swap each month
              description: |-
                ## Purpose
                Twelve small changes in a year, each given time to settle, will outlast one dramatic month. Choose the next swap from your bin and your real shopping list, not from an advert. If a swap fails, drop it and note why.

                ## Milestones
                1. A list of possible swaps, ordered by how often the item is binned.
                2. One swap tried each month.
                3. A verdict written: keep, change or drop.
                4. Six verdicts recorded.

                ## Notes
                Use up the old version first. Replacing something that still works is waste as well.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Six monthly swaps have been tried, each with a written verdict."
                cadence: rolling
              tasks:
                - "List the swaps you are curious about"
                - "Put the ones that would shrink your bin most at the top"
                - "Start one new swap and judge last month's @recurring(monthly:8)"
            - name: Reusables washed and back by the door
              description: |-
                ## Purpose
                Reusables fail when they are dirty, lost or left at work. Ten minutes once a week to wash bags, empty bottles, match lids and put everything back is the quiet job that makes the rest possible. Mend the strap while it is still a small tear.

                ## Milestones
                1. Bottles and cups cleaned, including the lids and seals.
                2. Shopping bags and produce bags washed.
                3. Each item back in its place.
                4. Anything torn mended or turned into something else.

                ## Notes
                Wash bags that have carried raw meat or fish straight away, and keep one only for that.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "All the everyday reusables have been clean and in place at the start of the week for a month."
                cadence: rolling
              tasks:
                - "Wash bottles, cups and bags and put them by the door @recurring(weekly:mon)"
                - "Take one lid seal apart and see whether it needs a scrub"
                - "Mend one strap, seam or handle"
            - name: Quarterly bin audit with the lid off
              description: |-
                ## Purpose
                Every three months, repeat the week-long tally. Seasons change what you throw away, and swaps that worked six months ago may have slipped. Comparing two tallies side by side shows what has truly gone and what has crept back.

                ## Milestones
                1. The same headings used as in the first tally.
                2. Seven days tallied again.
                3. The new top three compared with the old top three.
                4. One change chosen for the next quarter.

                ## Notes
                Pick an ordinary week each time, so that you are comparing like with like.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "Two quarterly audits sit side by side, with one change chosen from the comparison."
                cadence: cyclic
              tasks:
                - "Find your first tally sheet and copy its headings"
                - "Repeat the seven-day bin tally @recurring(quarterly)"
                - "Circle anything that has crept back"
                - "Ask the agent to compare the two tallies and point out patterns"
            - name: Year of bins added up
              description: |-
                ## Purpose
                At the end of a year, add it all together: bags out, money saved, swaps that lasted, swaps that did not. It makes a cheerful half hour, and it tells you what the next year is for. Share the story with someone who is thinking of starting.

                ## Milestones
                1. Twelve monthly numbers added up, or as many as you have.
                2. Swaps that lasted and swaps that failed listed.
                3. A fair estimate made of money saved or spent.
                4. One goal set for the year ahead.

                ## Notes
                If your household grew, or someone was ill, compare bags per person or simply write down why the year was different.
              priority: low
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "A half-page summary shows the year's bags, the swaps that lasted and one goal for next year."
                cadence: cyclic
              tasks:
                - "Put a date in the calendar for your yearly look back"
                - "Add up the year's bin numbers and list what lasted @recurring(yearly)"
                - "Tell one friend what worked and what did not"
            - name: Refuse, reduce, reuse, then recycle
              description: |-
                ## Purpose
                Recycling gets the attention, but it comes near the end of the list. The order matters: say no, use less, use again, and only then recycle what is left. Once you can place any item in that order, you no longer need anyone's list of tips.

                ## Milestones
                1. The order explained in your own words.
                2. Ten things from your bin matched to the highest step that would work.
                3. One thing moved up a step this month.
                4. The idea explained to someone else in under a minute.

                ## Notes
                Reuse has limits. Follow the label on anything to do with babies, medicine, hygiene or raw food.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Ten items from your own bin are each matched to refuse, reduce, reuse or recycle, with a reason."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read one short explanation of the waste hierarchy"
                - "Pick ten things from your bin tally"
                - "Write the highest step that would work for each"
                - "Choose one item to move up a step"
            - name: Reading green claims on packaging
              description: |-
                ## Purpose
                Words like eco, natural and biodegradable can mean very little. Some packaging marked compostable only breaks down in an industrial plant, not in a heap at home. Learning a few signs and questions saves you from paying extra for a nicer-looking kind of rubbish.

                ## Milestones
                1. The common symbols on packaging where you live looked up.
                2. The difference between recyclable, recycled, biodegradable and compostable understood.
                3. Five products at home checked against what they claim.
                4. Three questions ready for the next time you shop.

                ## Notes
                Look for a named certificate that you can check. A green leaf on its own proves nothing.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can explain four common packaging words, and have checked the claims on five products at home."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look up the packaging symbols used in your country"
                - "Check five products in your cupboard for vague claims"
                - "Ask your waste service whether it accepts compostable packaging"
                - "Write three questions to ask about any green claim"
            - name: When a reusable is worth buying
              description: |-
                ## Purpose
                New reusables have a cost too, in money and in what it took to make them. A new cotton bag, for example, needs a great many trips before it beats the thin ones it replaces. Asking how often you will truly use something, and whether you already own one, keeps your cupboard from filling with good intentions.

                ## Milestones
                1. A guess made at how many times you would use the item in a year.
                2. Second-hand, borrowed and already owned versions ruled out first.
                3. How it is washed, repaired and thrown away considered.
                4. A clear yes or no, with the reason.

                ## Notes
                Start from the **Purchase decision** template.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: decision
                success_criteria: "One planned purchase has been judged on likely uses, washing and what you already own, with a written yes or no."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose one reusable you are tempted to buy"
                - "Write how many times a month you would honestly use it"
                - "Ask two friends whether they have one they never use"
                - "Wait two weeks before you decide"
            - name: Asking for less packaging without awkwardness
              description: |-
                ## Purpose
                Plenty of people would like to ask for no bag, or hand over their own box, but feel shy. A friendly sentence, said early, is usually all it takes. Practise in a quiet shop first, and take no for an answer cheerfully.

                ## Milestones
                1. Three short sentences written for shops, cafes and deliveries.
                2. Each one used once in real life.
                3. A note made of what worked and what did not.
                4. One person who helped you thanked.

                ## Notes
                Staff do not write the rules. If they cannot do it, thank them and try elsewhere another day.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You have asked for less packaging in three real situations and know which words work best."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write one sentence for shops, one for cafes and one for deliveries"
                - "Try the first one at a quiet time of day"
                - "Ask a friend who does this how they put it"
                - "Write down the wording that felt easiest"
            - name: Cloths, bags and wraps made from old fabric
              description: |-
                ## Purpose
                Worn sheets, shirts and curtains can become produce bags, napkins, cleaning cloths and gift wraps. Some need only scissors, others a straight seam by hand or machine. It is a gentle evening's work that uses up one kind of waste to prevent another.

                ## Milestones
                1. A pile of old fabric sorted by weight and condition.
                2. Four cleaning cloths cut, with no sewing.
                3. One produce bag or napkin sewn with a straight seam.
                4. Each thing used in the first week.

                ## Notes
                Community groups and libraries sometimes lend sewing machines or run a class. A needle and thread is enough for a small bag.
              priority: low
              frontmatter:
                mode: learning
                output_kind: artifact
                success_criteria: "At least four cloths and one sewn item have been made from old fabric and are in use."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Choose one worn sheet, shirt or curtain"
                - "Cut four cloths and put them to work today"
                - "Watch a short lesson on sewing a straight seam"
                - "Make one bag for loose fruit and vegetables"
            - name: Zero waste week at home
              description: |-
                ## Purpose
                One focused week can teach you more than months of reading. Choose a normal week, tell the people you live with, and keep the bin as empty as you can. The point is to find the tricky moments, not to win.

                ## Milestones
                1. A week chosen without travel or visitors.
                2. Meals, lunches and shopping planned around less packaging.
                3. Everything that still had to be thrown away written down.
                4. The three hardest moments, and one answer to each, noted.

                ## Notes
                Do not go without food, medicine, hygiene or safety items to keep the bin empty.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One full week is complete, with a list of what was thrown away and an idea for each of the three hardest moments."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Pick a normal week in the next two months"
                - "Ask who at home would like to join in"
                - "Plan seven days of meals and lunches"
                - "Write down each thing you could not avoid"
            - name: Low-waste day out
              description: |-
                ## Purpose
                Days out are where good habits come undone: hungry people, kiosks and nowhere to refill. One packed bag with food, water, cloths and a tub for scraps means you buy what you fancy, not what you forgot. It is usually cheaper too, above all for a family or a group.

                ## Milestones
                1. A place chosen with a tap, a bench or some shelter.
                2. One bag packed with food, drinks, cloths and a tub for scraps.
                3. One treat bought on purpose and enjoyed.
                4. Everything you took brought home again.

                ## Notes
                Bring things you know people like to eat. A hungry group will head straight for the kiosk.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One day out has happened with no more than one piece of packaging thrown away for each person."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose a free place you would like to go"
                - "Write a packing list for food, water and cloths"
                - "Take an empty tub for peelings and wrappers"
                - "Agree the one treat you will buy on the way"
            - name: Visit to see where your rubbish goes
              description: |-
                ## Purpose
                Rubbish feels different once you have seen where it ends up. Some waste services and recycling centres run tours or open days, and others share films and maps. It makes a good outing for a class, a club or a curious family.

                ## Milestones
                1. Your local waste service asked about tours or open days.
                2. A visit made, or a film and map watched in its place.
                3. Three questions about your own bin answered.
                4. One thing you will do differently written down.

                ## Notes
                Ask about age limits, step-free access and what to wear before you go.
              priority: low
              deadlineOffsetDays: 120
              frontmatter:
                mode: event
                output_kind: knowledge
                success_criteria: "You can say where your general rubbish and your recycling go after collection, and have changed one thing because of it."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Ask your waste service whether it offers tours or open days"
                - "Write three questions about your own rubbish"
                - "Invite a friend, class or club to come along"
                - "Look for a film or map if no visit is possible"
            - name: Low waste on a tight budget
              description: |-
                ## Purpose
                Much of what is sold as zero waste is expensive, and you need almost none of it. Using less, using again, mending, sharing and refusing are how people with little money have always managed. Start with changes that put money back in your pocket this week.

                ## Milestones
                1. Three money-saving changes chosen from what you throw away.
                2. Anything that costs more ruled out for now.
                3. Free sources found, such as sharing groups, swaps and lending libraries.
                4. The money saved in one month written down.

                ## Notes
                Big packs are only cheaper if you can pay for them, store them and use them up. Buying small is not a failure.
              priority: high
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Three changes have saved money for a month, and nothing was bought to make them happen."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Find the item in your bin that costs you the most each month"
                - "Choose three changes that cost nothing"
                - "Join a free sharing or giveaway group near you"
                - "Write down what you saved after a month"
            - name: Children as bin detectives
              description: |-
                ## Purpose
                Children often like counting, sorting and catching adults out, which makes them very good at this. Give them gloves, a tally sheet and a title, and let them choose the change. It works at home, with grandparents or in a classroom.

                ## Milestones
                1. A detective kit made: gloves, tally sheet and pencil.
                2. One clean paper or card bin sorted with an adult.
                3. The child's idea for one change tried for two weeks.
                4. The result reported back to everyone.

                ## Notes
                Keep children away from glass, sharp edges, batteries, medical waste and nappies, and wash hands well afterwards. Keep it light, because this is not their problem to fix.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The children have counted the bin twice and seen one of their own ideas put into practice."
                cadence: rolling
              tasks:
                - "Make a tally sheet with pictures or words"
                - "Sort the paper and card bin together with gloves on"
                - "Let a child count the bin and choose one change @recurring(monthly:21)"
                - "Thank them by telling someone else what they found"
            - name: Housemates sharing one low-waste kitchen
              description: |-
                ## Purpose
                In a shared house, four people often buy four bottles of oil and four rolls of foil. Sharing a few basics, one set of tubs and a shelf of things anyone can take cuts both rubbish and costs. Ask for agreement, not for converts.

                ## Milestones
                1. Three or four basics agreed to be shared.
                2. A fair way to pay for them, such as a jar or an app.
                3. A take what you like shelf in use.
                4. A monthly word about what is working.

                ## Notes
                Leave out anyone who would rather not join. Think about allergies and religious or dietary rules before you share pans, boards and food.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "At least three basics have been shared for two months, and everyone agrees the cost is split fairly."
                cadence: rolling
              tasks:
                - "Ask housemates which basics they would be happy to share"
                - "Agree how they will be paid for"
                - "Clear one shelf for food and things that anyone can take"
                - "Check with housemates that the sharing still feels fair @recurring(monthly:14)"
            - name: Low waste where there is no refill shop
              description: |-
                ## Purpose
                Many places have no refill shop, farmers market or delivery scheme. You can still cut a lot by choosing bigger packs, simple packaging your area can recycle, concentrates and things made to last. Distance counts too, so a long drive for a jar of oats is not a win.

                ## Milestones
                1. The lowest-waste choices in your nearest ordinary shop listed.
                2. Three concentrates or large packs found that you can use up.
                3. One person asked to share a bulk order or a trip.
                4. The ideas that do not suit where you live crossed off.

                ## Notes
                Frozen, dried and tinned food often comes in simple packaging, keeps for a long time and is easy to find.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Five regular items come with less packaging, all bought from places you already use."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Walk one aisle of your usual shop looking only at packaging"
                - "Choose three things to buy in a larger pack or as a concentrate"
                - "Ask the shop whether it would sell anything loose"
                - "Place one bulk order to share or store @recurring(quarterly)"
            - name: Low waste with a health condition or disability
              description: |-
                ## Purpose
                Some single-use things keep people well, clean, fed or independent, and those are not the target. This is for anyone who has been made to feel guilty about ready-cut vegetables, straws or medical packaging. Keep what you need, and look for easy wins in everything else.

                ## Milestones
                1. A keep list written of things that stay, with no apology.
                2. Two changes found that save effort as well as waste.
                3. A pharmacist or supplier asked about returning or reducing medical packaging.
                4. Someone else doing the heavy or fiddly parts, if that helps.

                ## Notes
                Never reuse single-use medical items or stretch medicine to cut waste. Ask your pharmacist, nurse or supplier what can safely be returned or recycled.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A keep list exists, two changes have made life easier, and a pharmacist or supplier has been asked about returns."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Write the list of things you will keep using, guilt free"
                - "Choose two changes that would save you effort"
                - "Ask your pharmacist what medical packaging can be returned"
                - "Ask a supplier whether deliveries can be grouped safely"
            - name: Less waste at work, college or school
              description: |-
                ## Purpose
                Plenty of the day's rubbish happens away from home: cups, lunch packets, printing, snacks. A small kit in your bag or locker and one friendly suggestion can change more than your own bin. Keep it light and lead by doing.

                ## Milestones
                1. Your own rubbish away from home tallied for a week.
                2. A cup, a box and cutlery kept at your desk, in your locker or in your bag.
                3. One idea suggested to whoever runs the kitchen or canteen.
                4. Two other people joining in.

                ## Notes
                On sites with hygiene or safety rules, check before you bring in your own containers.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Your own rubbish away from home has been counted before and after, and one shared change has been suggested."
                cadence: rolling
              tasks:
                - "Count what you throw away on one normal day out of the house"
                - "Keep a cup, a box and a fork where you work or study"
                - "Bring your cup, box and cutlery home to wash @recurring(weekly:fri)"
                - "Suggest one change to the person who runs the kitchen"
            - name: Pet food, litter and packaging cut down
              description: |-
                ## Purpose
                Pouches, tins, litter bags and toys add up quickly in a home with animals. Larger packs, packaging your area can recycle, mended toys and loose food from a pet shop can all help. The animal's health comes first, always.

                ## Milestones
                1. A week of pet rubbish tallied.
                2. One larger pack or refill found that stays fresh long enough.
                3. Litter or bedding options compared on waste, cost and comfort.
                4. Any change made slowly, with the animal's reaction noted.

                ## Notes
                Ask your vet before you change food or litter. Follow local rules for pet waste, and do not put dog or cat mess in compost for food plants.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Pet packaging is down for two months, the animal is well, and a vet has agreed any change of food."
                cadence: rolling
              tasks:
                - "Tally the pet rubbish for one week"
                - "Ask your vet whether a larger pack or another food would suit"
                - "Order the largest pack of pet food that will stay fresh @recurring(monthly:26)"
                - "Mend or swap toys before you buy new ones"
            - name: Shared bulk order with neighbours
              description: |-
                ## Purpose
                A big sack of rice or a large drum of washing liquid often costs each person less when five homes split it. One order every few months needs a list, a table, some scales and somebody who likes organising. It is also a good way to get to know the people around you.

                ## Milestones
                1. Four or five homes interested, with a list of what they would take.
                2. A supplier found that sells to groups, with its minimum order checked.
                3. Money collected before the order is placed.
                4. A clean place and a time set for sharing out.

                ## Notes
                Keep food off the floor, use clean scoops, and pass on the ingredient and allergy details. If you plan to sell to the public, ask your food authority about the rules first.
              priority: low
              frontmatter:
                mode: operating
                output_kind: event-completion
                success_criteria: "Two shared orders have been placed, paid for and divided, with everyone's money settled."
                cadence: cyclic
              tasks:
                - "Ask five neighbours or friends what they would split"
                - "Find a wholesaler or farm that sells to small groups"
                - "Collect the money and send off the group order @recurring(quarterly)"
                - "Share out the goods with clean scoops and labelled bags"
            - name: Asking a shop or brand to cut packaging
              description: |-
                ## Purpose
                Once your own bin is under control, the rest is designed by someone else. A short, polite message to a shop, a maker or a school kitchen, with a photo and one clear request, is easy to send. Several customers asking for the same thing is harder to ignore.

                ## Milestones
                1. One product or place chosen where the packaging bothers you most.
                2. A message sent with a photo, the problem and one request.
                3. The reply saved and answered.
                4. Two other people asked to send their own message.

                ## Notes
                Be kind to the person who reads it. Say what you like about the product first.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "One message with a clear request has been sent, and a reply has been received or chased."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose the most annoying packaging you met this month"
                - "Take a photo and find the company's contact page"
                - "Ask the agent to draft a short, polite request from your notes"
                - "Share the message with two friends who use the same product"
            - name: Whole building waste cut with neighbours
              description: |-
                ## Purpose
                Living in a block means your good work shares a bin with everyone else's. A few neighbours, a notice with pictures and a talk with the building manager can cut the overflow for all of you. This suits tenants' groups, residents' committees and anyone tired of a messy bin area.

                ## Milestones
                1. Two neighbours and the building manager talked to.
                2. The real problem named: too few bins, unclear signs, bulky items or missed collections.
                3. One fix tried for two months, such as clearer signs or a giveaway shelf.
                4. Before and after photos shared with residents.

                ## Notes
                Get permission before you put up signs or leave a giveaway shelf in a shared space. Hallways and exits must stay clear.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "One agreed fix has run for two months, with before and after photos of the bin area."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Talk to two neighbours about what goes wrong with the bins"
                - "Find out from the building manager who looks after the bin area"
                - "Make one clear sign with pictures instead of long words"
                - "Look at the shared bins with a neighbour @recurring(monthly:12)"
            - name: Near-empty bin month
              description: |-
                ## Purpose
                For people who have been at this for a while, a month with almost nothing in the bin is a good test. It shows what is left when the easy things are done: health items, repairs, gifts, other people's choices. Keep the few things you could not avoid in one jar or bag, and learn from them.

                ## Milestones
                1. A month chosen and a limit set, such as one small bag.
                2. Everything that had to be thrown away listed.
                3. What could not be avoided split into your choice and someone else's.
                4. A summary written and shared with someone.

                ## Notes
                Health, safety and kindness come before an empty bin. Accept the gift, take the medicine and eat the cake.
              priority: low
              deadlineOffsetDays: 240
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "A full month has passed within your chosen limit, or you can say exactly what broke it and why."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Pick a month and write down your limit"
                - "Set aside one jar or bag for what you cannot avoid"
                - "Divide what is left into your choice and someone else's"
                - "Write half a page on what the month taught you"
---

# Zero Waste Household

This area helps a home throw away less, without guilt and without a shopping spree, because zero is a direction and not a test. It starts with your own bin and the things you already own, then moves through refills, bulk buying and swaps in the kitchen and bathroom. Later projects cover skills, a zero waste week, and versions for tight budgets, children, housemates, health needs and places with no refill shop.

The steady rhythm is a weekly shop with less packaging, a monthly bin count, one refill run, one new swap and a proper audit every quarter. The Metrics log and Purchase decision templates pair with it. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
