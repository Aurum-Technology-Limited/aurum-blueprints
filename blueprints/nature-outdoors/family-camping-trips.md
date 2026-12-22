---
id: nature-outdoors.family-camping-trips
name: Family Camping Trips
description: "Camp with children and enjoy it: free practice nights, a first site close to home, warm and dry beds, simple camp meals, fire and stove safety, and plenty to do whatever the weather."
category: personal
version: 1.0.0
tags: [nature-outdoors, family-camping-trips, parent, children, family-tent, camp-cooking, first-time-campers, low-budget]
author: Aurum Technology
starter_structure:
  templates:
    - purchase-decision
    - weekly-meal-plan
    - operational-checklist
    - trip
  pillars:
    - name: Nature & Outdoors
      emoji: "🏞️"
      description: "Time outside, on purpose: hiking and wild camping, birding and wildlife, foraging and growing, water and mountains, outdoor skills and safety, and a seasonal rhythm that gets you out of the house."
      pillarFrontmatter:
        review_cadence: quarterly
      areas:
        - name: Family Camping Trips
          description: "Camping with children, covering campsites, tents, camp cooking, activities and keeping everyone warm and dry."
          projects:
            - name: Camp night on the living room floor
              description: |-
                ## Purpose
                The first camp needs no tent, no car and no good weather. Put blankets on the floor, turn the lights off early, tell stories by torchlight and see who actually sleeps. You will find out who needs a teddy, who gets cold and who wants the bathroom at three.

                ## Milestones
                1. A den or floor bed made from things at home.
                2. Lights out, with only torches from dinner onwards.
                3. A whole night slept there, or an honest retreat to bed.
                4. Notes made on cold spots, toilet trips and comfort toys.

                ## Notes
                Never light candles, a stove or a barbecue indoors or in a den. Babies should stay in their usual safe sleep space.

                Before you start: this plan is general information, not training and not a guide to a place you do not know. Check the weather, the conditions and the local rules each time, tell somebody where you are going and when you will be back, and go with a qualified guide or instructor for anything beyond your experience. Check with a doctor first if you have a health condition. In an emergency, call the local emergency number.
              priority: medium
              deadlineOffsetDays: 10
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The family has spent one evening and night camping indoors, with three lessons written down."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Let the children design the den"
                - "Switch off the lights after dinner and use torches"
                - "Ask everyone at breakfast what kept them awake"
                - "Hold another indoor camp night @recurring(quarterly)"
            - name: One wish and one worry from everyone
              description: |-
                ## Purpose
                Children will tell you what makes a camp good if you ask before you plan it. Collect one wish, such as marshmallows or staying up late, and one worry, such as spiders or the dark, from every person. Then plan one thing to answer each.

                ## Milestones
                1. One wish and one worry written down for each person, adults included.
                2. An answer or a small plan beside every worry.
                3. At least one wish per person built into the first trip.
                4. The list kept to look back on afterwards.

                ## Notes
                Take the funny worries seriously too. A child who is scared of moths wants a plan for moths.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A list shows one wish and one worry for each person, with a plan beside every worry."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask for wishes and worries at one meal"
                - "Write one small answer next to each worry"
                - "Pick one wish per person for the first trip"
                - "Ask again at the start of each camping season @recurring(yearly)"
            - name: Camping kit you already own or can borrow
              description: |-
                ## Purpose
                Many families already own half of what a short camp needs: duvets, pans, torches, picnic plates, rubber boots and a washing-up bowl. Write the list before you visit a shop, then ask around for the big things. Tents and mats spend most of the year in other people's cupboards.

                ## Milestones
                1. A list split into own, borrow, hire and buy.
                2. Household things for sleeping, cooking and washing set aside.
                3. Two people or a kit library asked about a tent and mats.
                4. The last column cut to the few things nobody can lend.

                ## Notes
                Agree with the owner what happens if something breaks, and give it back clean and dry.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A kit list shows where every item will come from, with fewer than five things left to find."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Walk round the house and list what would work at camp"
                - "Ask friends, relatives or a scout group about a tent"
                - "Look for a kit library near you"
                - "Mark the few things nobody can lend"
            - name: Getting used to the dark together
              description: |-
                ## Purpose
                For many children, the hardest part of camping is how dark and noisy the night is. Practise with short evening walks close to home: first with torches, then standing still for a minute with them off. Name the sounds, and the dark becomes ordinary.

                ## Milestones
                1. Three short night walks done in places you know.
                2. One minute in the dark managed by everyone.
                3. Night sounds listed and named.
                4. Each child able to use their own torch and find the toilet with it.

                ## Notes
                Stay on familiar, safe paths, hold hands near roads and water, and wear something bright.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every child has done three night walks and can stand in the dark with you for a minute without upset."
                cadence: rolling
              tasks:
                - "Give each child a torch and let them test it"
                - "Walk round the block after dark"
                - "Stand still for one minute and count the sounds"
                - "Take a short night walk together @recurring(monthly:9)"
            - name: Three campsites within easy reach
              description: |-
                ## Purpose
                The best first campsite is close enough to leave at midnight if it all goes wrong. Find three within an hour or so by whatever transport you have, and look for flat grass, clean toilets, drinking water and other families. Looking is free, and some sites will let you visit first.

                ## Milestones
                1. Three sites listed with distance and how to get there.
                2. Toilets, water, lighting and quiet hours noted for each.
                3. Recent reviews by families read.
                4. One site visited by day, if possible.

                ## Notes
                No car? Search along bus and train lines first, then measure the walk with bags and small legs.
              priority: medium
              deadlineOffsetDays: 28
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Three nearby campsites are compared on the same points, with a favourite chosen."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Search for campsites within an hour of home"
                - "Note toilets, water, lighting and quiet hours for each"
                - "Read what other families say"
                - "Ask your favourite if you can look round one afternoon"
            - name: Carbon monoxide rules every camper knows
              description: |-
                ## Purpose
                Barbecues, camping stoves, gas heaters and fuel lamps give off carbon monoxide, a gas with no smell that can kill people in a closed space. A barbecue that looks dead can still give it off for hours. The rule is short: never bring or use any of them in a tent, awning or den, whatever the weather.

                ## Milestones
                1. The rule learned by every adult and every child old enough to say it.
                2. A place for cooking outdoors planned, well away from the tent door.
                3. A wet weather plan that does not move the stove inside.
                4. Warning signs known: headache, dizziness, feeling sick, tiredness, confusion.

                ## Notes
                If anyone feels unwell near a stove, fire or heater, get everyone into fresh air at once and call for medical help. Do not rely on an alarm to make cooking or heating inside safe. Your fire service has advice for campers.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Everyone in the family can say the rule and four warning signs, and your camp plan keeps every flame outside."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your fire service's page on camping and carbon monoxide"
                - "Teach the children the rule in one sentence"
                - "Decide what you will eat if it is too wet to cook outside"
                - "Go over the rule before the first camp of the year @recurring(yearly)"
            - name: One-pot camp meal tested at home
              description: |-
                ## Purpose
                A camp stove is slow and a hungry child is not patient. Test a meal at home that uses one pan, a few ingredients from the cupboard and no oven, and time how long it takes. If they eat it at the kitchen table, they will probably eat it in a field.

                ## Milestones
                1. Two one-pot meals chosen that everyone likes.
                2. Each cooked at home with only camp tools: one pan, one knife, one spoon.
                3. Time and washing-up noted.
                4. Dry ingredients measured into jars or bags you could pack.
              priority: low
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "Two one-pot meals have been cooked at home with camp tools, eaten by everyone and written down."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask the family to name two easy favourites"
                - "Cook one using a single pan and no oven"
                - "Write down time, amounts and washing-up"
                - "Let a child help lead a one-pot supper at home @recurring(monthly:12)"
            - name: A camp job for every age
              description: |-
                ## Purpose
                Camps run better when nobody is only a passenger. Even a toddler can hand out spoons, a seven-year-old can fill water bottles and a teenager can run supper. Choose jobs at home, so there is no debate in a wet field.

                ## Milestones
                1. A list of camp jobs with a name beside each.
                2. Every job matched to age and ability.
                3. Each job practised once at home.
                4. A swap agreed for longer trips.

                ## Notes
                Keep stoves, knives, mallets and fuel as adult jobs, or closely watched ones.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A written job list gives every person, however young, one camp job they have practised."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List every job from pitching to washing up"
                - "Let each person choose one they like and one they do not"
                - "Practise the jobs at the next picnic"
                - "Write the names on a card for the camping kit"
            - name: Questions to ask a campsite before booking
              description: |-
                ## Purpose
                Campsites range from a field with a tap to a small town with a pool. A few questions sort out which is which: toilets at night, hot water, ponds and rivers, traffic, dogs, campfires, noise and what happens in a storm. Ask by phone if you can, because you learn a lot from how people answer.

                ## Milestones
                1. Eight questions written that matter for your children's ages.
                2. Answers from two sites noted.
                3. Rules on fires, barbecues, balls, bikes and quiet hours read.
                4. Water, roads and steep ground near the pitches asked about.
                5. Refund terms for bad weather checked.

                ## Notes
                Thinking of an electric pitch? Use only proper camping hook-up leads, unroll the cable fully so it cannot overheat, and ask the staff if you are unsure.
              priority: medium
              deadlineOffsetDays: 35
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Two sites have answered the same eight questions, and one is booked or ruled out with a reason."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write eight questions with your children in mind"
                - "Phone two sites at a quiet time of day"
                - "Ask for a pitch near the toilets but not beside them"
                - "Save the site's rules and refund terms"
            - name: A tent that fits your family
              description: |-
                ## Purpose
                A tent sold for four usually means four people lying shoulder to shoulder, with no room for bags. Think about how many will really sleep in it, how tall the tallest person is, how you will carry it and how many adults can pitch it. Hire or borrow one first if you can.

                ## Milestones
                1. Sleeping spaces, bags and wet weather living space drawn on paper.
                2. Weight and packed size checked against how you travel.
                3. Two or three tents seen fully pitched.
                4. One tent borrowed, hired or bought for a clear reason.

                ## Notes
                Start from the **Purchase decision** template. Many families choose a tent rated for one or two people more than they have.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One tent has been chosen after seeing it pitched, and it fits your people, your bags and the way you travel."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Write down your top three needs before you look at prices"
                - "Mark a tent's floor size on the ground with string"
                - "Lie down inside it with everyone and their bags"
                - "See two tents pitched at a shop, club or friend's place"
            - name: Practice pitch before the real trip
              description: |-
                ## Purpose
                Nobody should meet their tent for the first time in the rain at dusk. Put it up once in a park, a garden or a friend's yard, with the people who will be there, and count every pole and peg. You will fix the missing parts while there is still time.

                ## Milestones
                1. Permission checked, if you use a park.
                2. Every pole, peg, rope and sheet counted against the maker's list.
                3. The tent pitched and taken down twice by the same team.
                4. A photo taken of each step.
                5. The tent packed back into its bag, which is the hardest part.

                ## Notes
                No outdoor space? Ask a friend, a school or a community group whether you can use theirs for an hour.
              priority: high
              deadlineOffsetDays: 42
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Your team can pitch the tent in daylight without the instructions, and nothing is missing."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Find the maker's instructions and parts list"
                - "Choose a flat open space and a dry afternoon"
                - "Pitch it, take it down and pitch it again"
                - "Do a practice pitch before the season's first camp @recurring(yearly)"
            - name: Beds off the cold ground
              description: |-
                ## Purpose
                Much of the cold at night comes up from the ground, so what is under a child matters as much as what is on top. Put a proper mat under everyone, add a blanket on top of an air bed, and fill the gaps where small people roll. Test it on a hard floor first.

                ## Milestones
                1. A mat or insulated layer found for each person.
                2. Air beds, if used, topped with a blanket or foam.
                3. A night on a hard floor tested by at least one adult.
                4. A sleeping plan drawn that shows who lies where.

                ## Notes
                An air bed on its own can feel cold, because the air inside cools down. Babies should not sleep on air beds or other soft surfaces.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Everyone has a layer between them and the ground, tested on a hard floor, and a sleeping plan is drawn."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Gather mats, foam, blankets and rugs from home"
                - "Lie on a hard floor for twenty minutes and feel where it is cold"
                - "Draw who sleeps where, with adults near the door"
                - "Borrow what is missing"
            - name: Warm sleeping bags and night clothes
              description: |-
                ## Purpose
                Cold children wake everyone. Look at the comfort temperature on a sleeping bag, not the extreme one, and remember that the ratings are worked out for adults, so children may need an extra layer. Dry clothes kept only for bed, a hat and a warm drink before brushing teeth do the rest.

                ## Milestones
                1. Each bag's comfort rating compared with the likely night temperature.
                2. One full set of dry night clothes per person, kept apart from day clothes.
                3. Blankets or a second layer ready for the cold hours before dawn.
                4. Bags that fit each child, without a lot of empty space at the feet.

                ## Notes
                Never put a baby in an adult or child sleeping bag, or under loose bedding. Follow your health service's safe sleep advice, and ask a nurse or health visitor about clothing for cool nights.
              priority: high
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every person has a bag or bedding suited to the forecast low, plus a dry set of clothes kept only for bed."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Read the comfort rating on each sleeping bag you have"
                - "Look up typical night temperatures for your first camp"
                - "Pack night clothes in one waterproof bag"
                - "See who has outgrown their bag or warm layers @recurring(yearly)"
            - name: Staying dry when it rains
              description: |-
                ## Purpose
                It will rain, so plan for it and nobody minds. Keep one dry zone inside the tent where boots, coats and wet dogs never go, and hang wet things in the porch or under a tarp. Dry feet and a dry bed rescue almost any day.

                ## Milestones
                1. A rule for wet things agreed: off at the door, into one box.
                2. Waterproofs and spare shoes tested in real rain.
                3. Bedding and clothes packed in waterproof bags.
                4. A small sheltered space outside the sleeping area arranged.
                5. A dry indoor place near the site found.

                ## Notes
                Keep bedding off the tent walls, where damp collects, and keep plastic bags away from babies and small children.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "After one wet day at camp or in practice, every bed and one full set of clothes per person were still dry."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Send everyone out in the rain in their waterproofs for ten minutes"
                - "Choose one box or bag for all wet things"
                - "Line clothes and bedding bags with something waterproof"
                - "Find a cafe, hall, library or shelter near the site"
            - name: Safe stove and cooking corner
              description: |-
                ## Purpose
                Boiling water and a wobbly stove near running children are the riskiest mix at camp. Choose one flat, sheltered spot outside, well away from the tent, and mark a line that children do not cross. Learn the stove outdoors near home, before anyone is hungry.

                ## Milestones
                1. The maker's instructions read and the stove lit outdoors as a test.
                2. A no-go line for children marked with rope, chairs or a blanket.
                3. Gas changed and stored outdoors, away from any flame.
                4. A bucket of water and a fire blanket within reach.
                5. Burns covered in your first aid plan.

                ## Notes
                Water is for wood fires and for cooling burns, never for burning fat. If a hose or seal looks worn, do not use the stove until the maker or a gas specialist has looked at it. Never leave a lit stove alone.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "An adult can light, use, shut down and refuel the stove safely, and the children know where the line is."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Read the stove's instructions from start to finish"
                - "Boil one kettle outdoors as a test"
                - "Practise the no-go line at a picnic"
                - "Inspect hoses, seals and gas before each season @recurring(yearly)"
            - name: Camp boundaries and lost child plan
              description: |-
                ## Purpose
                Campsites feel safe, all tents look alike, and children vanish in seconds. Walk the edges together as soon as you arrive: this tree, that tap, never past the road or the water. Give each child a way to find home, such as a flag on your tent and a pitch number on their wrist.

                ## Milestones
                1. The boundary walked with every child on arrival.
                2. Water, roads, farm machinery and steep drops pointed out.
                3. The tent marked with something easy to spot.
                4. A lost plan practised: stop, stay, shout, ask a family or staff.
                5. Swap times agreed, so one named adult is always watching small children.

                ## Notes
                Near water, an adult should be within arm's reach of small children and weak swimmers. Learn the local emergency number and the site's exact address for an ambulance.
              priority: high
              deadlineOffsetDays: 50
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Each child can point out the boundary, find your tent from the toilets and say what to do if lost."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Make a flag or ribbon for your tent"
                - "Practise stop, stay and shout in a park"
                - "Write the pitch number or a phone number on a wristband"
                - "Ask the site for its address and nearest road access"
            - name: First aid and health notes for camp
              description: |-
                ## Purpose
                Camp injuries are usually small: burns, splinters, stings, grazes, trips over ropes. Pack a kit that suits your family, note allergies and medicines, and find out where the nearest clinic and hospital are. Do it once and update it each season.

                ## Milestones
                1. A family first aid kit packed and checked.
                2. Medicines, allergies and the doctor's instructions written on one card.
                3. Nearest clinic, hospital and late pharmacy saved.
                4. One adult's first aid training up to date.
                5. Tick, sun and insect advice read for the area.

                ## Notes
                Ask a pharmacist what suits your children's ages. Keep medicines locked or out of reach, which takes more thought in a tent than at home.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The kit is complete and in date, and a health card with nearby care is packed with it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write one card with medicines, allergies and emergency contacts"
                - "Ask a pharmacist to look over your kit list"
                - "Save the nearest clinic and hospital to the site"
                - "Check dates and refill the kit @recurring(quarterly)"
            - name: Simple menu for a camp weekend
              description: |-
                ## Purpose
                Two days of camp food can fit on one page: porridge, sandwiches, one-pot suppers, fruit and something sweet. Plan it meal by meal, so you carry the right amounts and do not end up paying for chips in the rain. Put the easiest meal on the first night, when everyone is busy with tents.

                ## Milestones
                1. Every meal and snack written for one weekend.
                2. The first supper cold or ready-made.
                3. Amounts measured and packed by meal.
                4. Food allergies and fussy eaters catered for.
                5. Notes made on what was eaten and what came home.

                ## Notes
                Start from the **Weekly meal plan** template.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page menu for two days was used at camp, with notes on what to change."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Fill in the meal plan for one camp weekend"
                - "Choose a no-cook supper for the first night"
                - "Pack dry food in labelled bags, meal by meal"
                - "Write down what was left over"
            - name: Cool box and food safety
              description: |-
                ## Purpose
                A cool box keeps cold food cold for a while, but it does not cool warm food down. Chill or freeze everything before you leave, put raw meat in a sealed box at the bottom or leave it at home, and open the lid as little as you can. An upset stomach is bad anywhere and worse in a tent.

                ## Milestones
                1. A packing order set: frozen things and raw meat low, ready-to-eat food on top.
                2. Ice packs or frozen bottles planned, with a way to refreeze them.
                3. Food that spoils fastest planned for the first day.
                4. Hands washed with soap before every meal.
                5. Leftovers thrown away rather than saved.

                ## Notes
                Cook meat all the way through, and follow your food safety agency's advice for outdoor cooking. Hand gel does not replace soap and water when hands are dirty.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "On your last camp, cold food stayed cold, raw and ready-to-eat food were kept apart, and leftovers were thrown away."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your food safety agency's page on picnics and camping"
                - "Freeze water bottles to use as ice packs"
                - "Ask the site whether it has a fridge or freezer for campers"
                - "Plan day two around food that needs no chilling"
            - name: Getting there with all the kit
              description: |-
                ## Purpose
                Camping kit expands to fill whatever you travel in. Whether you have a car, a cargo bike, a bus pass or a lift from a friend, decide what goes where before the day. Pack the tent last, so it comes out first.

                ## Milestones
                1. A trial load done with everything you plan to take.
                2. The tent, coats and snacks packed where you can reach them first.
                3. A plan for the last stretch from the stop or car park to the pitch.
                4. At least five things left behind after the trial.

                ## Notes
                In a car, keep the driver's view clear, stay within the weight limits in the handbook and tie heavy things down. Going by bus or train? Look for sites near a stop, or ones with tents already up.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Everything fits in your vehicle, or can be carried by your family in one go, with the tent ready to come out first."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Lay out all the kit on the floor"
                - "Load it once and take five things out"
                - "Ask the site how far the pitch is from the stop or car park"
                - "Give each child one bag they can carry"
            - name: First one-night camp close to home
              description: |-
                ## Purpose
                One night is enough to learn almost everything. Go close to home, arrive early enough to pitch in daylight, eat something easy and let bedtime slide. Leave after breakfast while everyone still wants more.

                ## Milestones
                1. A fair forecast checked before you set off.
                2. Tent up and beds made before supper.
                3. One wish from each child included.
                4. The night finished, or ended early without blame.
                5. Three things to change written down on the way home.

                ## Notes
                Going home at midnight is allowed. It keeps camping fun for next time.
              priority: medium
              deadlineOffsetDays: 75
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The family has camped for one night and written three changes for the next trip."
                cadence: one-shot
                effort_hours_estimate: "20"
              tasks:
                - "Pick a date with a free day after it"
                - "Look at the forecast two days before and the evening before"
                - "Aim to arrive at least four hours before dark"
                - "Ask everyone for one change on the way home"
            - name: Ready-packed camping box
              description: |-
                ## Purpose
                The families who camp most are often the ones who can leave quickly. Keep one or two boxes with the things that live nowhere else: pans, torches, matches, pegs, string, washing-up kit and a card that lists it all. Then a free weekend and a dry forecast are all you need.

                ## Milestones
                1. One or two boxes chosen that one person can lift.
                2. A contents card taped inside the lid.
                3. Used-up things replaced within a week of each trip.
                4. A camp packed in under an hour.

                ## Notes
                Store matches, gas and fuel away from children and heat, and follow the maker's advice on where gas may be kept.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "You packed for a one-night camp in under an hour because the box was complete."
                cadence: rolling
              tasks:
                - "Gather small camping things from around the house"
                - "Write the contents card"
                - "Refill and test what is in the box @recurring(monthly:25)"
                - "Time how long it takes to pack for one night"
            - name: Family camping checklist kept up to date
              description: |-
                ## Purpose
                Forgetting the pegs is funny once. A checklist made by you, for your family, beats any list on the internet because it knows about the inhaler and the blue blanket. Cross things off as they go into the bag, not as you think about them.

                ## Milestones
                1. A list split into sleep, cook, wear, wash, play and papers.
                2. Each child's must-have thing on it.
                3. The list used and corrected on two trips.
                4. A short version made for one night.

                ## Notes
                Start from the **Operational checklist** template.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "The checklist has been used on two camps, corrected after each, and has a one-night version."
                cadence: cyclic
              tasks:
                - "Build the list from the template with the family"
                - "Add the things only your family needs"
                - "Mark what you never used after each trip"
                - "Tidy the list into a clean copy for the new season @recurring(yearly)"
            - name: Camping season planned each year
              description: |-
                ## Purpose
                Popular sites fill up early, and good weekends disappear under other people's birthdays. Choose two or three camping weekends at the start of the season and put them in the calendar before anything else. Cheap, close and repeated beats one grand trip.

                ## Milestones
                1. Two or three weekends chosen with the whole family.
                2. One new site and one old favourite picked.
                3. Bookings made, with refund terms known.
                4. A backup plan for each date if the weather is bad.

                ## Notes
                School dates, heat, storms or insects may rule out some months where you live. Pick the season that suits your own climate.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Two or three camping dates for the season are in the calendar, with sites booked or chosen and a backup for each."
                cadence: cyclic
              tasks:
                - "Ask everyone which site they would go back to"
                - "Put two or three camping weekends in the calendar @recurring(yearly)"
                - "Find out when your favourite sites open for booking"
                - "Choose a bad weather plan for each date"
            - name: Tent dried and stored after every trip
              description: |-
                ## Purpose
                Mould can ruin a tent in a few damp days, and nobody wants to unpack one after a long trip home. Hang it over a door, a line, a stair rail or a friend's fence until it is bone dry, then look at pegs, poles and seams before it goes away. Twenty minutes now saves a soggy surprise next year.

                ## Milestones
                1. A drying place found, even in a small flat.
                2. The tent fully dry before it is packed.
                3. Broken pegs, bent poles and small holes noted and fixed.
                4. The tent stored somewhere dry and loosely folded.

                ## Notes
                Follow the maker's instructions for cleaning. Never put a tent in a washing machine or tumble dryer unless they say so.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "After your last trip, the tent was completely dry and checked before it was put away."
                cadence: rolling
              tasks:
                - "Choose where a wet tent could hang at home"
                - "Wipe off mud and dry every part"
                - "Count pegs and mark anything broken"
                - "Open the tent bag and look for damp or mould @recurring(quarterly)"
            - name: A camp skill practised every month
              description: |-
                ## Purpose
                Skills learned in a park on a sunny Sunday are there when you need them in a muddy field. Pick one small thing a month: a knot, lighting a stove, reading a cloud, packing a bag, toasting bread. Let the children teach it back to you.

                ## Milestones
                1. A list of twelve skills, easy ones first.
                2. One practised each month for six months.
                3. Each child able to teach one to somebody else.
                4. A simple record kept with dates or photos.

                ## Notes
                An adult stays beside any child using flame, fuel, tools or water.
              priority: low
              frontmatter:
                mode: learning
                output_kind: habit
                success_criteria: "Six camp skills have been practised in six months, and each child can teach one."
                cadence: rolling
              tasks:
                - "List twelve skills with the children"
                - "Practise this month's camp skill together @recurring(monthly:16)"
                - "Ask a child to teach it to a friend or grandparent"
                - "Mark it off with the date"
            - name: Evening and morning rhythm at camp
              description: |-
                ## Purpose
                Camp days have no walls, so children lose track of when things happen. A loose order helps: supper, wash, story, one torch walk to the toilet, bed. In the morning, have cold breakfast and a quiet game ready, because someone will be awake at five.

                ## Milestones
                1. An evening order of five steps agreed.
                2. Night clothes, torches and water laid out before dark.
                3. An early waker plan with food, books and a quiet rule.
                4. The site's quiet hours respected.

                ## Notes
                If a child needs a light to sleep, use a small battery lamp, never a candle or a gas lamp.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "On your last camp the evening order was followed each night, and early wakers had something quiet to do."
                cadence: cyclic
              tasks:
                - "Ask the children to put the evening steps in order"
                - "Draw the steps on a card for the tent"
                - "Pack a small bag for early wakers"
                - "Try the same order at home for one evening"
            - name: Weather check and bad weather rule
              description: |-
                ## Purpose
                Rain is part of camping. High wind, lightning, floods and extreme heat are not. Decide before you leave what would make you stay home, move to a building or pack up in the night, and who makes the call.

                ## Milestones
                1. The official forecast and warnings checked before you leave and each evening at camp.
                2. Written limits set for wind, storms, heat and cold.
                3. The nearest solid building or car known.
                4. A leaving plan ready, with keys, shoes and torches by the door.
                5. The rule used once without arguing.

                ## Notes
                A tent gives no protection from lightning. Go into a proper building or a closed car, and wait at least 30 minutes after the last thunder. Do not pitch under dead branches, in a dip or beside a river that can rise.
              priority: high
              deadlineOffsetDays: 50
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A written rule says what weather ends or moves the camp, who decides and where you would go."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Save your national weather warnings page"
                - "Write your limits for wind, storms, heat and cold"
                - "Ask the site what it does in severe weather"
                - "Choose who makes the call"
            - name: Pitching in wind and rain
              description: |-
                ## Purpose
                Sooner or later you will arrive in a downpour. Learn the order that keeps the inside dry, turn the low end of the tent towards the wind and have someone hold every pole. Practise on a breezy day when it does not matter.

                ## Milestones
                1. Your tent's pitching order learned, inner first or outer first.
                2. Wind direction found and the low end turned towards it.
                3. Every guy rope used and pegged at an angle.
                4. Children given a dry place and a job while you pitch.
                5. A practice done on a breezy day.

                ## Notes
                If the wind is too strong to hold the tent, stop. Sit it out in a building or a vehicle.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You have pitched the tent on a windy or wet day with all ropes in place and the inside kept dry."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Read whether your tent goes up inner or outer first"
                - "Find the wind direction with a ribbon or some grass"
                - "Practise pitching on a breezy afternoon"
                - "Decide where the children wait in bad weather"
            - name: Knots and guy ropes for children
              description: |-
                ## Purpose
                Rope is a toy, a washing line and a lesson in patience. Three knots cover most of camp: one to join, one to make a loop and one that slides to tighten. Teach them on a chair leg at home, then let the children look after the guy ropes.

                ## Milestones
                1. A reef knot, a bowline and a sliding hitch learned by each child old enough.
                2. A washing line or tarp put up using them.
                3. Guy ropes checked morning and evening.
                4. Ropes marked with bright ribbon so nobody trips.

                ## Notes
                Teach children that rope never goes round a neck, and take down lines between trees at night. These knots are for camp jobs, not for climbing or holding a person.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Each child old enough can tie three knots without help and has used them to hang a line or tighten a tent rope."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Find a clear video or library book on basic knots"
                - "Practise one knot on a chair leg"
                - "Tie bright ribbon on the tent ropes"
                - "Race each other to tie all three"
            - name: Campfires lit and put out safely
              description: |-
                ## Purpose
                For many children, the fire is the camp. Check first that fires are allowed, then keep it small, in the proper fire pit, with an adult beside it at all times. Putting it out is part of the job: pour on water, stir, pour again and feel for heat.

                ## Milestones
                1. Site rules and any local fire ban checked on the day.
                2. A clear circle around the fire that children do not enter.
                3. Water and a stick for stirring ready before the first match.
                4. The fire put out until no heat can be felt above the ashes.
                5. Each child able to show stop, drop and roll.

                ## Notes
                If it is too hot to touch, it is too hot to leave. Never bury hot coals, because they stay hot and can burn feet or start a fire. Never pour petrol or other fuel on a fire.
              priority: high
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A small campfire was lit where it is allowed, watched the whole time and left with no heat in the ashes."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask the site about fire pits, wood and fire bans"
                - "Teach stop, drop and roll at home"
                - "Set out water and a stirring stick before lighting"
                - "Let an older child help put the fire out with you"
            - name: Rainy day games tin
              description: |-
                ## Purpose
                One tin of small games can save a wet afternoon. Cards, dice, paper, pencils, a ball of string and a list of games that need nothing will do. Keep it with the camping kit and nowhere else, so it still feels special.

                ## Milestones
                1. A tin filled with things from home.
                2. Ten games listed, five with no kit at all.
                3. One long story or audiobook saved for storms.
                4. The tin used on a wet day and topped up.

                ## Notes
                Keep dice, string and other small things away from children under three.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The tin kept everyone busy for at least one wet hour, and ten games are on the list."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Fill a tin with cards, dice, paper and string"
                - "Ask grandparents or friends for games that need nothing"
                - "Write the list and tape it inside the lid"
                - "Swap two games so the tin stays fresh @recurring(quarterly)"
            - name: Night sky and night sounds
              description: |-
                ## Purpose
                Staying up late in a dark field is a gift you can give for nothing. Lie on a blanket, turn the torches off for twenty minutes and see how many more stars appear as your eyes adjust. Listen as well, because owls, frogs and wind are half the show.

                ## Milestones
                1. A dark, safe patch near the tent found in daylight.
                2. The phase of the moon and cloud checked.
                3. Three star patterns, or the moon and a planet, found.
                4. Three night sounds named.
                5. A drawing or note made the next morning.

                ## Notes
                A dim red light keeps your eyes used to the dark. Wrap up, because lying still gets cold quickly.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "The family has found three things in the night sky and named three night sounds on one camp or evening out."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Borrow a star guide from the library or use a free app"
                - "Check the moon and cloud for your next camp"
                - "Find one star pattern from home first"
                - "Spend ten minutes looking at the night sky together @recurring(monthly:21)"
            - name: Explorer trail around the campsite
              description: |-
                ## Purpose
                Children who know a place treat it as theirs. On the first morning, walk round the site with a blank map and let them draw what matters: the good tree, the tap, the muddy bit, the friendly dog. It gives them something to do, teaches them the edges and uses up breakfast energy.

                ## Milestones
                1. A hand-drawn map made by the children.
                2. Ten things to find listed, such as a feather, a smooth stone or a snail.
                3. One plant, bird or insect identified with a book or app.
                4. The map shown to another family or kept with the camping kit.

                ## Notes
                Look, draw and photograph rather than pick. Nobody eats berries, leaves or mushrooms they find, and everyone washes their hands after touching animals.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Each child has helped draw a campsite map and ticked off at least seven of ten finds."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Draw a blank map with your tent in the middle"
                - "Write or draw a list of ten things to find"
                - "Walk the edges together and fill in the map"
                - "Put the finished map with your camping kit"
            - name: Leaving the pitch as you found it
              description: |-
                ## Purpose
                Somebody else will sleep on your patch of grass next week. Give each child a small area to search for pegs, string and wrappers, take rubbish home or to the right bin, and pour dirty water only where the site says. Ten minutes of treasure hunting does it.

                ## Milestones
                1. Site rules on rubbish, recycling and waste water followed.
                2. Every peg counted back into the bag.
                3. The pitch searched in a line by the whole family.
                4. A photo taken of the clean pitch.

                ## Notes
                Ash and charcoal can stay hot for a long time, so ask the site where they should go.
              priority: low
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "The last pitch you left had no litter, no pegs and no marks beyond flattened grass."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Count your pegs when you pitch"
                - "Pack one bag for rubbish and one for recycling"
                - "Walk the pitch in a line before you leave"
                - "Let the youngest do the final check"
            - name: Toilets, washing and clean hands at camp
              description: |-
                ## Purpose
                Toilet trips decide how well a family sleeps. Choose a pitch within an easy walk, keep shoes, a torch and a coat by the door, and decide what to do about the small child who cannot wait. A bowl, soap and a towel outside the tent keep hands clean and stomachs happy.

                ## Milestones
                1. A night toilet plan made for each child.
                2. A potty, bucket or travel toilet tested at home, if you need one.
                3. A handwashing spot set up by the tent.
                4. The route to the toilets walked by day and after dark.

                ## Notes
                Empty a potty or travel toilet only where the site allows. Wash hands with soap and water after the toilet, before food and after touching farm animals.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Every child managed the nights with a toilet plan, and hands were washed with soap before every meal."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask each child how they feel about camp toilets"
                - "Put shoes, a torch and a coat by the door each night"
                - "Set up a bowl, soap and towel where children can reach"
                - "Walk to the toilets together in daylight and after dark"
            - name: Trying a hired or ready-pitched tent
              description: |-
                ## Purpose
                You do not have to own anything to find out whether you like camping. Many sites rent tents that are already up, some with beds and a stove, and some clubs lend kit to beginners. One stay shows you what you would really use, before any money goes on gear.

                ## Milestones
                1. Two places with ready-pitched tents or kit hire compared.
                2. What is included, and what you must bring, listed.
                3. One stay finished.
                4. A decision made to borrow, hire or start your own kit.

                ## Notes
                The carbon monoxide rule still applies. If a hired tent has a stove fitted inside, ask the owner how it is made safe, follow their instructions and check that there is a working carbon monoxide alarm. Do not leave the stove burning low through the night.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "You have stayed one night in a hired or ready-pitched tent, or ruled it out, and decided how you will get your kit."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Search for sites with tents already up near you"
                - "Ask what is included, down to the pillows"
                - "Compare the cost with borrowing or buying"
                - "Write down which kit you really used"
            - name: Second-hand tent check before you pay
              description: |-
                ## Purpose
                Used family tents can be a bargain or a bag of mould. Ask to see it pitched, smell it, run your hand along the seams and work every zip. Ten careful minutes tell you whether it has years left or one wet night.

                ## Milestones
                1. A usual price looked up for the model and its age.
                2. The tent seen fully pitched, inside and out.
                3. Zips, seams, poles, groundsheet and windows checked.
                4. Missing or broken parts priced.
                5. A yes or no given without rushing.

                ## Notes
                Meet in a public place or bring someone with you, and do not send money before you have seen the tent.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "You have inspected one second-hand tent with a checklist and bought it or walked away for a written reason."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write a checklist for zips, seams, poles and floor"
                - "Look up whether spare poles are still sold"
                - "Ask the seller to pitch it while you watch"
                - "Shine a torch through the fabric to find small holes"
            - name: What to upgrade first
              description: |-
                ## Purpose
                After three camps you know what really bothered you. Fix that, and ignore the adverts. It is often something dull, such as thicker mats, a better lamp or a box with a lid, rather than a bigger tent.

                ## Milestones
                1. Notes from three trips read through together.
                2. The top three annoyances named.
                3. One fix chosen for each, with the cheapest tried first.
                4. One thing sold, lent or given away.

                ## Notes
                Wait a month before any big purchase. If you have forgotten about it by then, you did not need it.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One upgrade has been made based on notes from at least three camps, and one unused item has left the house."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your notes from the last three trips"
                - "Let everyone vote for the biggest annoyance"
                - "Try a free or home-made fix first"
                - "Pass on one thing you never used"
            - name: First full weekend under canvas
              description: |-
                ## Purpose
                Two nights turn a camp from a stunt into a holiday. Most people sleep better on the second night, and there is a whole day in the middle with nowhere to be. Plan one outing at most and leave the rest to sticks, puddles and new friends.

                ## Milestones
                1. Two nights booked at a site you know or trust.
                2. A menu, a weather plan and a job list ready.
                3. One outing planned and the rest left open.
                4. One hour of rest for each adult built in.
                5. Changes written down for next time.
              priority: medium
              deadlineOffsetDays: 120
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The family has camped for two nights in a row, with rest for every adult and a list of changes."
                cadence: one-shot
                effort_hours_estimate: "40"
              tasks:
                - "Book two nights with one empty day in the middle"
                - "Share out jobs before you leave"
                - "Plan who rests when"
                - "Write down the best moment for each person"
            - name: A week-long camping holiday
              description: |-
                ## Purpose
                Seven nights in a tent need more washing, more food and more patience than a weekend. Choose a site with a laundry and a shop nearby, plan one easy day for every busy one, and rest before anyone falls apart. By midweek the tent feels like home.

                ## Milestones
                1. A site chosen with washing, water and shops within reach.
                2. A rough week plan with two empty days.
                3. Food planned for three days at a time.
                4. A midweek reset done: laundry, shower, tidy, early night.
                5. A full week finished, or cut short by choice.

                ## Notes
                Start from the **Trip** template. Check whether your travel or home insurance covers camping kit and cancelled plans.
              priority: low
              deadlineOffsetDays: 270
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One camping holiday of about a week is complete, with a midweek reset and notes for next year."
                cadence: phased
                effort_hours_estimate: "60"
              tasks:
                - "Create a trip page from the template"
                - "Mark two empty days before adding outings"
                - "Find the nearest laundry and shop"
                - "Plan the midweek reset"
            - name: Camping with another family
              description: |-
                ## Purpose
                Two families can share the cooking, the watching and the washing up, as long as you agree how. Talk first about bedtimes, food, money, alcohol, dogs and what you do when children fall out. An honest chat beforehand is easier than a silent breakfast.

                ## Milestones
                1. Dates, site and pitches agreed together.
                2. Meals and costs split in writing.
                3. Rules agreed for bedtimes, water and fire.
                4. A watching rota for small children made.
                5. A quiet hour apart planned each day.

                ## Notes
                When everyone is watching the children, nobody is. Name one adult at a time, above all near water or fire.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Two families have camped together for at least one night, with jobs shared, costs settled and a named adult always watching."
                cadence: one-shot
                effort_hours_estimate: "20"
              tasks:
                - "Invite one family and ask what worries them"
                - "Share out meals and big kit, so nothing is doubled"
                - "Agree who watches the children and when"
                - "Settle the costs within a few days of getting home"
            - name: Camping with a baby
              description: |-
                ## Purpose
                Babies can camp, but they cannot tell you they are too hot or too cold. Choose mild weather, a short trip and a site where you could leave at once. Sleep is the part to plan with care: the same firm, flat, clear sleep space as at home.

                ## Milestones
                1. The plan talked through with your midwife, health visitor or doctor.
                2. A safe sleep space that fits in the tent, tested at home.
                3. Clothing and bedding worked out from safe sleep advice for the expected temperature.
                4. Feeding, sterilising and nappies planned without relying on the site.
                5. One mild night completed, or postponed with no regrets.

                ## Notes
                Never share an air bed or sleeping bag with a baby, and keep loose blankets, pillows and toys out of the sleep space. Ask your health visitor or nurse how to check that a baby is not too hot or too cold at night.
              priority: high
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One mild night has been spent camping with the baby in a safe sleep space, after advice from a health professional."
                cadence: phased
                effort_hours_estimate: "15"
              tasks:
                - "Read your health service's safe sleep advice"
                - "Ask your health visitor or doctor about camping at this age"
                - "Set up the travel cot inside the tent as a trial"
                - "Choose a site within an easy trip home"
            - name: Toddlers on a campsite
              description: |-
                ## Purpose
                Toddlers are fast, curious and at the exact height of a guy rope. Set up the pitch for them: a clear floor to play on, hot and sharp things out of reach, and one adult whose only job is to follow. Expect less from the day and you will enjoy it more.

                ## Milestones
                1. A pitch away from roads, water and the main path.
                2. A play area made with a rug and a few toys.
                3. Hot, sharp and small things kept in closed boxes.
                4. A plan for who follows the toddler, with a carrier or pushchair if you are alone.
                5. Darkness for naps and bedtime sorted.

                ## Notes
                A bell on the tent zip tells you when someone is escaping. Choose one too big to swallow and tie it high, out of a toddler's reach.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A toddler-safe pitch plan exists and was used on one camp, with a named adult always following."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Sit on the ground and list what a toddler could reach"
                - "Pack a rug, a bucket and a few favourite toys"
                - "Ask the site for a quiet pitch away from roads and water"
                - "Tie a bell too big to swallow high up on the tent zip"
            - name: Teenagers in their own tent
              description: |-
                ## Purpose
                Give a teenager their own small tent and camping stops being something for little kids. Agree where it goes, who shares it, when phones go off and what would make them wake you up. Then let them pitch it and live in their own mess.

                ## Milestones
                1. A small tent borrowed or chosen by the teenager.
                2. Rules agreed on visitors, noise, phones and leaving the site.
                3. The tent pitched by the teenager alone, within sight of yours.
                4. One camp job handed over completely, such as breakfast.

                ## Notes
                No stoves, candles, barbecues or heaters inside, ever. Ask the site about its rules for tents used by under-eighteens.
              priority: low
              frontmatter:
                mode: building
                output_kind: event-completion
                success_criteria: "A teenager has slept in a tent they pitched themselves and run one camp job without being reminded."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Ask your teenager what would make camping worth it"
                - "Write five rules together"
                - "Let them practise pitching alone"
                - "Hand over one job and do not step in"
            - name: Camping as the only adult
              description: |-
                ## Purpose
                Plenty of parents camp alone with children and love it, but one pair of hands changes the plan. Choose a small tent you can pitch by yourself, a site with friendly staff, and food that does not need watching. Think through the two hard moments in advance: pitching with small children around, and being ill in the night.

                ## Milestones
                1. A tent you have pitched alone twice.
                2. A pitch near the toilets and other families, agreed with the site.
                3. A way to keep small children safe while you pitch.
                4. A friend on call who could come or answer the phone.
                5. An older child, if you have one, able to ring for help and give the address.

                ## Notes
                Tell the staff you are there alone with children, so they know to look in on you after a storm.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "You have pitched alone twice, the site knows your situation, and one friend is on call for the night."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Time yourself pitching the tent alone"
                - "Tell the site you are coming alone with children"
                - "Plan snacks and a game for the pitching half hour"
                - "Write the site's address on a card by the tent door"
            - name: Camping with a child who has additional needs
              description: |-
                ## Purpose
                Camping can suit a child who finds busy places hard, and it can also be loud, bright, uneven and strange. Ring the site, explain what helps and ask for details: surfaces, lights, showers, power for equipment, quiet corners. Build up slowly, from a picnic to an evening to a night.

                ## Milestones
                1. A one-page note on what helps, what hurts and what to do in a crisis.
                2. The site's answers on access, power, toilets and quiet pitches in writing.
                3. Medicines, feeds and equipment planned, with a backup for power cuts.
                4. Familiar bedding, food and routines packed.
                5. A visit by day done before the first night.

                ## Notes
                Talk to your child's doctor, nurse or therapist about sleep, medicines, seizures, wandering or equipment before you go.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The site has confirmed in writing that it can meet your child's needs, and you have visited together by day."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Write the one-page note with your child"
                - "Ask the site about surfaces, showers, lights and power"
                - "Ask your child's nurse or doctor about medicines at camp"
                - "Plan a picnic at the site before any night there"
            - name: Cooler nights in spring and autumn
              description: |-
                ## Purpose
                Spring and autumn sites are often quieter, and the nights can be properly cold. Treat the temperature as the main thing to plan: more layers under you, hats in bed, hot food early and a way out if it drops too far. Never solve the cold with a stove or heater in the tent.

                ## Milestones
                1. Last year's night temperatures looked up for the site.
                2. Extra insulation and layers tested on a cool night near home.
                3. An early supper and a short evening planned for dark nights.
                4. A cut-off temperature set, below which you stay home.

                ## Notes
                Small children lose heat quickly, so warm them up at the first shiver. Babies are different: use an extra layer of clothing, never a hat in bed, and follow safe sleep advice. Get medical help at once for confusion, unusual sleepiness or cold, pale skin.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A written cut-off temperature is set, and everyone slept warm on one cool night or the camp was moved."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Find out how cold the nights were at the site last year"
                - "Test beds and layers on a cool night near home"
                - "Write your cut-off temperature on the kit list"
                - "Pack hats, gloves and spare socks for bed"
            - name: Short walk-in camp with children
              description: |-
                ## Purpose
                Carrying everything to a quiet pitch half an hour from the road is a small expedition. Choose a place where it is allowed, a short flat path and one warm, dry night, and let every child carry something that matters. Halve the kit, then halve it again.

                ## Milestones
                1. A place chosen where this is allowed, with permission from the park or owner.
                2. A practice walk done with loaded bags.
                3. Kit cut to shelter, warm beds, water, simple food and safety things.
                4. Route, return time and worry time left with someone.
                5. One night finished, with the place left clean.

                ## Notes
                Keep children's bags light. Stay within easy reach of help and phone signal for a first try, and take safe drinking water with you.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The family has walked in, camped one night and walked out, with permission in place and no trace left."
                cadence: phased
                effort_hours_estimate: "20"
              tasks:
                - "Ask the park or landowner where walk-in camping is allowed"
                - "Weigh each bag after packing"
                - "Do a loaded walk to a local park"
                - "Leave your route and worry time with a friend"
            - name: A camp run by the children
              description: |-
                ## Purpose
                Once children know the routine, hand it over. Let them choose the site from your shortlist, plan the menu, set the jobs and boss you about for a night. You keep hold of money, fire, water, weather and medicines, and keep your hands off everything else.

                ## Milestones
                1. The adult-only list agreed: money, fire, water, weather and medicines.
                2. A site, menu and job list chosen by the children.
                3. Packing done by the children from the checklist.
                4. The camp run by them for one night.
                5. A review over a meal, led by the youngest.

                ## Notes
                Offer help once, then wait to be asked.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One night of camping was planned and led by the children, with adults doing only the agreed adult jobs."
                cadence: one-shot
                effort_hours_estimate: "20"
              tasks:
                - "Offer the children a shortlist of three sites"
                - "Agree the list of things only adults decide"
                - "Ask the agent to turn their menu into a shopping list"
                - "Follow their instructions for one whole evening"
---

# Family Camping Trips

Family Camping Trips is for parents and carers who would like to sleep outdoors with children without anyone ending the night cold, wet or cross. It starts indoors and for free, with a living room camp, borrowed kit, a walk in the dark and the safety rules every camper should know. Then come the site, the tent, warm beds, rain, cooking and camp routines, followed by longer trips and camping with babies, teenagers, one adult alone or a child with additional needs.

A few small things repeat: a monthly camp skill, a quick look at the camping box, an airing for the tent each season and a yearly practice pitch. The Purchase decision, Weekly meal plan, Operational checklist and Trip templates pair with the tent, the camp menu, the kit list and a week away. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
