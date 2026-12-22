---
id: home-household.household-cleaning-schedule
name: Household Cleaning Schedule
description: "A cleaning rhythm that fits real life, with short daily jobs, a set day for each room, one rotating extra job a week and a fair share for everyone at home."
category: personal
version: 1.0.0
tags: [home-household, household-cleaning-schedule, everyone, cleaning-routine, chores, shared-home, habits]
author: Aurum Technology
starter_structure:
  templates:
    - household-chores
    - habit-tracker
    - purchase-decision
  pillars:
    - name: Home & Household
      emoji: "🏠"
      description: "The place you live and the machinery that keeps it running: cleaning and chores, maintenance and repairs, renovations, moving house, garden, storage, utilities and the household routines everyone shares."
      pillarFrontmatter:
        review_cadence: monthly
      areas:
        - name: Household Cleaning Schedule
          description: "Keeping the home clean with a rotating schedule of daily, weekly and monthly tasks shared fairly across everyone who lives there."
          projects:
            - name: Good enough written down for each room
              description: |-
                ## Purpose
                Clean means different things to different people, and many arguments about chores are really about that. Write one line per room that says what good enough looks like on an ordinary day, not for a magazine. It tells everyone what to aim for, and it gives you permission to stop.

                ## Milestones
                1. One line written for each room you use.
                2. Anyone who shares the home has agreed or changed the lines.
                3. Health and safety must-haves marked, such as a clean toilet and clear stairs.
                4. One thing crossed off that nobody really minds.

                ## Notes
                If money, health or small children make this a hard season, write the line for now. You can raise it later.

                Before you start: this plan is general information, not a safety manual or a substitute for proper training. Follow the law where you live and work, the manufacturer's and label instructions for machinery, chemicals, animal medicines and equipment, and any site safety rules. Use trained, licensed or certified people for regulated work such as electrical, gas, structural, pesticide or veterinary work, and stop if something seems unsafe.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Each room has one line that says what good enough looks like, and everyone who lives there has seen it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Stand in each room and write what would bother you if it were dirty"
                - "Mark what matters for health and safety"
                - "Read the lines to anyone who shares your home and adjust them"
                - "Cross off one job you only do because you think you should"
            - name: Fifteen-minute clean with a timer
              description: |-
                ## Purpose
                Before any plan, find out what fifteen minutes can do. Pick the room that bothers you most, set a timer and work from the door to the far wall without stopping to sort anything. The result is usually enough to show that small, regular cleans beat a lost weekend.

                ## Milestones
                1. One room chosen and a timer set.
                2. Rubbish, dishes and laundry moved out first.
                3. Surfaces wiped, then the floor, until the timer rings.
                4. A note made of what fitted into the time.
              priority: medium
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "One room has had a timed fifteen-minute clean, and you have a note of what fitted into it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose the room that bothers you most"
                - "Carry out rubbish, dishes and laundry before you wipe anything"
                - "Clean until the timer rings, then stop"
                - "Write down what you managed in fifteen minutes"
            - name: Kitchen closed down each night
              description: |-
                ## Purpose
                Waking up to a clear sink changes how the next day starts. Ten minutes after the last meal, with dishes done, counters wiped and the bin checked, also keeps smells and insects away. If you do only one thing in this area, do this.

                ## Milestones
                1. A short closing list written: dishes, counters, cooker, floor, bin.
                2. One person named for each evening, or the jobs split.
                3. The list finished on at least five nights a week.
                4. A month of mornings with a clear sink.

                ## Notes
                Start from the **Habit tracker** template. On bad nights, stack the dishes, wipe one counter and call it done.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The kitchen has been closed down on at least twenty nights in a month."
                cadence: rolling
              tasks:
                - "Write your closing list and stick it inside a cupboard door"
                - "Agree who closes down on which nights"
                - "Close down the kitchen after the last meal @recurring(daily)"
            - name: Every cleaning job listed room by room
              description: |-
                ## Purpose
                You cannot share or schedule work that only one person can see. Walking through each room and writing every job down, from wiping taps to washing the bath mat, brings the hidden work into the open. Do it with everyone who lives there if you can.

                ## Milestones
                1. Every room walked through with a list in hand.
                2. Each job marked daily, weekly, monthly or now and then.
                3. The jobs one person has been doing unseen added.
                4. Jobs for a once or twice a year deep clean put on a separate list.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One list holds every regular cleaning job in the home, each with how often it needs doing."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Walk through the home and write down every cleaning job you see"
                - "Ask each person what they do that nobody notices"
                - "Mark each job daily, weekly, monthly or now and then"
                - "Ask the agent to sort your list by room and by how often"
            - name: Cleaning kit made from what you have
              description: |-
                ## Purpose
                Shops sell a different spray for every surface, but most homes already hold enough. Old T-shirts make good cloths, a toothbrush reaches corners, and washing-up liquid with warm water handles a lot of everyday dirt. Start with what is in the cupboard.

                ## Milestones
                1. Everything under the sink brought out and grouped.
                2. Old T-shirts or towels cut into cloths, with a separate one for the toilet.
                3. One bucket or bag holding the everyday kit.
                4. A short list of what is truly missing.

                ## Notes
                Mark the toilet cloth clearly, or use a different colour, so it never reaches the kitchen.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A basic cleaning kit sits in one bucket or bag, made mostly from things you already had."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Bring out every cleaning product and cloth you own"
                - "Cut an old T-shirt into cloths"
                - "Put the five things you use most in one bucket"
                - "Write down anything you have truly run out of"
            - name: Cleaning products checked and stored safely
              description: |-
                ## Purpose
                Some everyday cleaners are dangerous when they are mixed, splashed or swallowed. Bleach with ammonia, or with vinegar or other acids, gives off harmful gas. Half an hour spent checking what you have and where it lives protects children, visitors, pets and you.

                ## Milestones
                1. Every product in its original bottle with a readable label.
                2. Products stored out of reach and away from food.
                3. A one-line rule by the shelf: one product at a time.
                4. The poison advice or emergency number saved in your phone.

                ## Notes
                Open a window when you use strong cleaners. If someone swallows, breathes in or is splashed with a product, follow the label and call your emergency or poison advice line at once.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Every cleaning product is labelled, in its own bottle and out of reach, and the poison advice number is saved."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Check that every bottle still has its label"
                - "Move strong products to a high or locked cupboard"
                - "Look up the poison advice number where you live and save it"
                - "Find out where to hand in old or unknown products"
            - name: One-page weekly plan on the fridge
              description: |-
                ## Purpose
                Jobs with a day tend to get done, and jobs without one get argued about. Give each main job a day that suits your real week, leave one day empty, and put the page where everyone sees it. The first version will be wrong, and that is fine.

                ## Milestones
                1. Each weekly job given a day.
                2. No day with more than about thirty minutes in it.
                3. One day left empty on purpose.
                4. The page tried for two weeks, then changed.

                ## Notes
                Start from the **Household chores** template.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page weekly plan has been followed for two weeks and corrected once."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write the days of the week across one page"
                - "Give each weekly job a day that suits your real week"
                - "Leave one day with nothing on it"
                - "Change whatever did not work after two weeks"
            - name: Cleaning shared out by minutes, not jobs
              description: |-
                ## Purpose
                Taking the bins out and cleaning the bathroom are both one job, but they are not the same work. Adding up minutes, and counting the planning as work too, gives a fairer picture. This is for any home with two or more people, whatever their ages or hours.

                ## Milestones
                1. A rough number of minutes written beside each job.
                2. Each person's total added up, including planning and reminding.
                3. Jobs moved until everyone agrees the split is fair for now.
                4. A date set to look again.

                ## Notes
                Fair does not have to mean equal. Long hours, illness, pregnancy and age all count. If you live alone, archive this one.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Everyone who lives in the home has a named share of the cleaning, with the minutes added up and agreed."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write a guess at the minutes beside each job"
                - "Add up who does what at the moment"
                - "Let each person choose the job they mind least"
                - "Set a date to look at the split again"
            - name: Jobs timed for one ordinary week
              description: |-
                ## Purpose
                People put off cleaning a bathroom because it feels like an hour, when it may take twelve minutes. Time each job once during a normal week and you can plan with facts. It also shows which jobs are eating your day off.

                ## Milestones
                1. Every regular job timed once.
                2. The three shortest and the three longest marked.
                3. Short jobs matched with gaps in the day, such as while food cooks.
                4. The longest job split or done less often.

                ## Notes
                Work at your normal pace. Rushing once gives you numbers you cannot repeat.
              priority: low
              deadlineOffsetDays: 28
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Every regular cleaning job has a real time beside it, and the longest one has been split or cut."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Time the next three cleaning jobs you do"
                - "Replace your guesses with the real minutes"
                - "Pair one short job with something you already wait for"
                - "Decide how to shrink the longest job"
            - name: Paper, app or whiteboard chosen for the schedule
              description: |-
                ## Purpose
                The best place for a cleaning schedule is wherever the people in your home already look. For some that is the fridge, for others a phone. Trying two for a week each is cheaper than buying a system nobody opens.

                ## Milestones
                1. Two options tried for a week each.
                2. Everyone able to read it and tick things off, whatever their age or eyesight.
                3. One kept and the other removed.
                4. Repeating jobs set up so nobody has to rewrite them.

                ## Notes
                If someone at home does not read easily or speaks another language, use pictures or symbols beside the words.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One shared place holds the schedule, and everyone in the home has ticked something off in it."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Ask everyone where they would really look"
                - "Try a paper version for a week"
                - "Try a phone reminder or app for a week"
                - "Keep the one that got more ticks"
            - name: Morning five minutes for beds and bathroom
              description: |-
                ## Purpose
                Five minutes before you leave or start work can hold two rooms steady. Straighten the bed, open a window, wipe the basin and hang up the towel. When evenings are hard to predict, mornings are often easier to protect.

                ## Milestones
                1. A list of three or four things that fit in five minutes.
                2. A cloth kept in the bathroom, ready to use.
                3. The routine tied to something fixed, such as brushing your teeth.
                4. Twenty mornings done in a month.

                ## Notes
                If mornings are chaos, move it to any other fixed point in the day.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The bed is straight and the basin wiped on at least twenty mornings in a month."
                cadence: rolling
              tasks:
                - "Choose the three things that make your morning rooms feel better"
                - "Put a cloth where you can reach it from the basin"
                - "Spend five minutes on the bed and basin @recurring(daily)"
            - name: Weekly bathroom clean in twenty minutes
              description: |-
                ## Purpose
                Bathrooms are quick if they are done every week and miserable if they are not. One order, the same each time, turns it into twenty minutes: spray, wait, basin, bath or shower, toilet, floor. Once your hands know the order, you hardly have to think.

                ## Milestones
                1. A fixed day and a fixed order written down.
                2. The product left to work while you do something else.
                3. The toilet done last, with its own cloth or brush.
                4. Six weeks in a row completed.

                ## Notes
                Open a window or door, use one product at a time and rinse it away before you use another. Wash your hands when you finish.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The bathroom has been cleaned on its day for six weeks in a row, in about twenty minutes."
                cadence: rolling
              tasks:
                - "Write the order you will always follow"
                - "Keep a separate cloth or brush for the toilet"
                - "Clean the bathroom in the same order @recurring(weekly:wed)"
            - name: Weekly kitchen clean beyond the dishes
              description: |-
                ## Purpose
                Daily wiping misses the cooker knobs, the sink itself, cupboard fronts and the spot behind the toaster. Twenty minutes once a week stops grease from setting hard. It also makes any deep clean far easier later on.

                ## Milestones
                1. Cooker top, knobs and the wall behind wiped.
                2. Sink and taps scrubbed, with the cloth or sponge changed.
                3. Cupboard fronts and handles done where hands and splashes land.
                4. Crumbs cleared from under the toaster and small machines.

                ## Notes
                Unplug small machines and let hot surfaces cool before you wipe them.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The weekly kitchen clean has been done for six weeks, and nothing on the cooker needs scraping."
                cadence: rolling
              tasks:
                - "Write the five places your daily wipe misses"
                - "Do the weekly kitchen clean and change the sponge or cloth @recurring(weekly:thu)"
                - "Move one thing off the counter for good"
            - name: Floors done on a set day
              description: |-
                ## Purpose
                Floors show everything, so doing them on one fixed day makes the whole home feel cleaner. Go over the busiest paths again midweek if you have children, animals or muddy boots. Pick up first, then sweep or vacuum, then mop only where it is needed.

                ## Milestones
                1. Busy paths and quiet corners marked apart.
                2. Everything lifted off the floor before you start.
                3. The main day kept for six weeks.
                4. A mat or a shoes-off rule in place at the door.

                ## Notes
                Wet floors are slippery. Warn people, and leave a dry path for anyone unsteady on their feet.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "All the floors have been done on their day for six weeks, and a mat or shoe rule is in use at the door."
                cadence: rolling
              tasks:
                - "Decide which floors need weekly care and which can wait"
                - "Put a mat or a shoe spot by the door"
                - "Sweep or vacuum every floor, then mop where needed @recurring(weekly:sun)"
            - name: Dust and surfaces once a week
              description: |-
                ## Purpose
                Dust gathers on the same few ledges, screens and shelves. Ten minutes with a slightly damp cloth picks it up, where a dry duster mostly moves it around. Do it before the floors, because whatever falls will be caught.

                ## Milestones
                1. A route written that passes every ledge, shelf and screen.
                2. Things on shelves cut down so that dusting is quick.
                3. Cloths washed after each use.
                4. Four weeks completed.

                ## Notes
                Switch screens off first and follow the maker's advice on cleaning them.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The dusting route has been done four weeks in a row and takes ten minutes or less."
                cadence: rolling
              tasks:
                - "Walk your dusting route once and count the stops"
                - "Clear one crowded shelf so it can be wiped in one go"
                - "Dust the route with a damp cloth @recurring(weekly:sat)"
            - name: Bed linen and towels on a fixed day
              description: |-
                ## Purpose
                Sheets and towels get forgotten because nobody remembers when they were last changed. Give them a day and the question goes away. With several beds, do one each week and rotate, so there is never a mountain of washing.

                ## Milestones
                1. How often each bed and towel is changed decided.
                2. Beds spread over different weeks if there are several.
                3. Spare sets stored near the bed they fit.
                4. A month of changes made on the right day.

                ## Notes
                If you have only one set, choose a day when it can be washed, dried and back on the bed by night.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every bed has had clean sheets on its planned day for a month."
                cadence: rolling
              tasks:
                - "Count the sets you have for each bed"
                - "Write which bed is changed in which week"
                - "Change this week's bed and towels @recurring(weekly:mon)"
            - name: Bins out and washed on time
              description: |-
                ## Purpose
                One missed collection can mean a week of smells. Tie the bins to the evening before collection, give the job to one named person, and rinse the kitchen bin while it is empty. In a building with shared bins, pick your own regular evening.

                ## Milestones
                1. Collection days and rules written where everyone can see.
                2. One named person and one backup.
                3. Every small bin in the home emptied on the same evening.
                4. The kitchen bin washed and dried once a month.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "No collection has been missed for two months, and the kitchen bin has been washed in both."
                cadence: rolling
              tasks:
                - "Look up your collection days and put them on the schedule"
                - "Empty every bin and take the bags out @recurring(weekly:tue)"
                - "Wash and dry the kitchen bin @recurring(monthly:13)"
            - name: Fridge wiped before the main shop
              description: |-
                ## Purpose
                A fridge is emptiest just before you shop, so that is the moment to wipe it. Five minutes to clean one shelf and see what needs eating saves food as well as scrubbing. Rotate the shelves, and the whole fridge gets done over the month.

                ## Milestones
                1. The clean tied to your normal shopping day.
                2. One shelf or drawer wiped each week.
                3. Food that needs eating soon moved to the front.
                4. Every shelf done at least once in a month.

                ## Notes
                Keep raw meat and fish at the bottom in something that cannot leak. Your food safety authority has advice on what goes where.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Each shelf and drawer in the fridge has been wiped within the last month."
                cadence: rolling
              tasks:
                - "Number the fridge shelves so you can rotate them"
                - "Wipe one fridge shelf and bring older food to the front @recurring(weekly:fri)"
                - "Put an eat first box on the middle shelf"
            - name: Handles, switches and remotes wiped weekly
              description: |-
                ## Purpose
                Some of the most touched things in a home are on nobody's list: door handles, light switches, the kettle, remote controls and phones. Five minutes a week with a barely damp cloth keeps them pleasant. It matters more when a cold or stomach bug is going round.

                ## Milestones
                1. The ten most touched spots in your home listed.
                2. A safe way to clean each one known, above all for electrical things.
                3. The round done weekly for a month.
                4. An extra round added when someone is ill.

                ## Notes
                Never spray liquid onto switches, sockets or electronics. Put it on the cloth, and keep the cloth barely damp.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The ten most touched spots have been wiped every week for a month."
                cadence: rolling
              tasks:
                - "Walk through the home and list what hands touch most"
                - "Check the maker's advice for phones and remotes"
                - "Wipe the most touched spots with a barely damp cloth @recurring(weekly:mon)"
            - name: Rotating job of the week
              description: |-
                ## Purpose
                Skirting boards, the inside of the microwave, lampshades and the tops of doors need doing now and then, not weekly. One extra job a week, picked from a rotating list, reaches them all without a special day. Twelve jobs make a three-month cycle.

                ## Milestones
                1. A list of twelve small extra jobs.
                2. One job matched to each week.
                3. Each job done in fifteen minutes or less.
                4. One full cycle finished.

                ## Notes
                Leave anything that needs a ladder, heavy lifting or a whole afternoon for a separate deep clean.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "All twelve extra jobs have been done once within three months."
                cadence: cyclic
              tasks:
                - "List twelve small jobs that never get a day"
                - "Put them in an order that mixes easy and dull"
                - "Do this week's rotating job @recurring(weekly:thu)"
            - name: Machines that clean, cleaned once a month
              description: |-
                ## Purpose
                When the washing machine smells or the vacuum has lost its pull, every other job gets harder. Once a month, clear the filters, wipe the seals and empty the dust. The manual tells you how, and it usually takes a few minutes.

                ## Milestones
                1. Manuals found for each machine you have, such as a vacuum or washing machine.
                2. Filters, brushes and seals located.
                3. One monthly date set for all of them.
                4. Three months completed.

                ## Notes
                Unplug each machine first. Check the manual before you put any cleaner inside. A tumble dryer cannot wait a month: clear its lint filter at every load, because lint can catch fire.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Filters and seals on each cleaning machine have been cleared every month for three months."
                cadence: rolling
              tasks:
                - "Find the manuals online or in a drawer"
                - "Locate the filter on each machine"
                - "Clean the filters, seals and brushes @recurring(monthly:17)"
            - name: Limescale kept down month by month
              description: |-
                ## Purpose
                Hard water leaves a chalky crust on taps, kettles and shower screens, and it gets tougher the longer it stays. If your water is hard, a short monthly round with something mildly acidic, such as vinegar, keeps it easy to wipe away. If your water is soft, archive this one.

                ## Milestones
                1. Whether your water is hard checked with your water supplier.
                2. The places where scale shows listed.
                3. A method tested on one hidden spot of each surface.
                4. Three monthly rounds done.

                ## Notes
                Acids can damage natural stone, some taps and some enamel, so check the maker's advice. Never use them with bleach or straight after it.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Taps, kettle and shower have had three monthly rounds, and scale wipes off without scraping."
                cadence: rolling
              tasks:
                - "Look up how hard your water is"
                - "Try the method on one hidden spot of each surface"
                - "Go round the taps, kettle and shower for limescale @recurring(monthly:10)"
            - name: Mirrors, windows and doors on a slow rotation
              description: |-
                ## Purpose
                Glass and doors get dirty so slowly that nobody notices until the sun comes in. One room a month, inside only, keeps them bright without a ladder or a lost weekend. A damp cloth, then a dry one, is usually enough.

                ## Milestones
                1. Rooms listed in the order you will do them.
                2. Inside glass, mirrors, frames and the door done in one room a month.
                3. Anything cracked, rotten or mouldy noted for repair.
                4. Every room done once in the year.

                ## Notes
                Stay inside with both feet on the floor. Outside glass above ground level is a job for someone with the right equipment.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "A different room's glass and door have been cleaned each month for three months."
                cadence: cyclic
              tasks:
                - "List the rooms in the order you will do them"
                - "Clean the glass, mirror and door in this month's room @recurring(monthly:22)"
                - "Write down any cracked glass or damp frame you find"
            - name: Quarterly look at what is not working
              description: |-
                ## Purpose
                Schedules fail quietly: one job always slips, or one person stops. Every three months, look at what was skipped and change the plan, not the people. New hours, new seasons, a baby, a visitor or an illness are all good reasons to redraw it.

                ## Milestones
                1. The jobs skipped most often listed.
                2. One job dropped, moved or made smaller.
                3. Everyone at home asked what feels unfair.
                4. The new version put up in place of the old one.

                ## Notes
                Say what went well too. A plan that people follow most of the time is working.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: decision
                success_criteria: "The schedule has been changed at least once because of what was really skipped, and everyone has seen the new version."
                cadence: cyclic
              tasks:
                - "Look back over the schedule and count what was skipped"
                - "Ask each person for one thing they would change"
                - "Redraw the cleaning plan with one job fewer @recurring(quarterly)"
            - name: Cleaning a room from top to bottom
              description: |-
                ## Purpose
                Cleaning the floor first and the shelves second means doing the floor twice. The order that works is simple: tidy, high, middle, low, and dry before wet. Learn it once in one room and you will use it everywhere.

                ## Milestones
                1. The order written on a card.
                2. One room cleaned in that order without going back.
                3. The same room timed on two different days.
                4. The order explained to someone else.

                ## Notes
                If bending or reaching is hard, do the middle layer yourself and ask someone else to do high and low.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You have cleaned one room twice in the right order, and the second time was quicker."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read or watch one short guide to cleaning a room in order"
                - "Clean one room high to low and dry before wet"
                - "Time the same room again next week"
                - "Show someone else the order"
            - name: Matching the cleaner to the dirt
              description: |-
                ## Purpose
                Grease, limescale, mould and plain dust each need something different, which is why one spray disappoints. Learning four pairings saves money and scrubbing. Many homes can manage with washing-up liquid, something mildly acidic, a cream cleaner and one disinfectant.

                ## Milestones
                1. The common kinds of dirt in your home named.
                2. One product matched to each.
                3. Surfaces that need care listed, such as stone, wood and screens.
                4. Products you no longer need used up, not replaced.

                ## Notes
                Use one product at a time and never mix them. If mould keeps coming back, find the damp behind it.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A short chart shows which product deals with grease, limescale, mould and dust, and which surfaces to keep each one off."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read the labels on the products you own"
                - "Write which one you will use for grease, scale, mould and dust"
                - "Note the surfaces each product must not touch"
                - "Stick the chart inside the cupboard door"
            - name: Giving products time to work
              description: |-
                ## Purpose
                Spraying and wiping at once is a habit that leads to hard scrubbing. Many cleaners and disinfectants need to stay wet for a few minutes, and the label says how long. Waiting does part of the work for you.

                ## Milestones
                1. The waiting time found on three labels.
                2. One greasy or chalky surface used to compare waiting with not waiting.
                3. A habit set: spray, do something else, then wipe.
                4. Disinfectant kept for the places that need it.

                ## Notes
                Wash off the dirt first, because disinfectants work poorly on dirty surfaces.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You know the waiting time for three products you use, and your cleaning order now allows for it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find the contact time on three product labels"
                - "Clean one dirty surface with and without waiting"
                - "Decide what you will do during the wait"
                - "List the places in your home that truly need disinfectant"
            - name: Floors cleaned without damaging them
              description: |-
                ## Purpose
                Wood, laminate, stone, tile and carpet all have something that ruins them: too much water, the wrong product, grit under a vacuum head. Ten minutes spent finding out what you have prevents expensive mistakes. Tenants can ask the landlord what the floor is.

                ## Milestones
                1. Each floor in your home identified.
                2. The maker's care advice found for each type.
                3. The right tool and amount of water known.
                4. One stain method tested in a hidden corner.

                ## Notes
                Acids such as vinegar can mark natural stone, and standing water can swell wood and laminate.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Every floor in the home is named on a short list, with how to clean it and what to keep off it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down what each floor is made of"
                - "Ask the landlord or look for leftover packets if you are not sure"
                - "Look up the care advice for each type"
                - "Test a stain method in a corner nobody sees"
            - name: Cleaning with asthma, allergies or sensitive skin
              description: |-
                ## Purpose
                Dust, mould, pet hair and strong sprays can all set off symptoms, and so can the cleaning itself. A few changes often help: damp cloths, open windows, liquids instead of sprays, gloves, and someone else doing the dusty jobs. Build them into the schedule and you will not have to think about them each time.

                ## Milestones
                1. The triggers that matter in your home noted.
                2. Products that cause symptoms stopped or swapped.
                3. The dustiest jobs given to someone else or done with protection.
                4. A doctor, nurse or pharmacist asked about anything that keeps happening.

                ## Notes
                Follow your own asthma or allergy plan first. Get medical help at once if breathing becomes difficult.
              priority: medium
              frontmatter:
                mode: research
                output_kind: deliverable
                success_criteria: "The schedule shows who does the trigger jobs and how, and the products that caused symptoms are out of use."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Write down which cleaning jobs make symptoms worse"
                - "Swap one spray for a liquid put on a cloth"
                - "Ask your doctor, nurse or pharmacist what else would help"
                - "Move the dustiest job to someone who does not react"
            - name: Cleaning while someone at home is ill
              description: |-
                ## Purpose
                A stomach bug or flu can go round a whole home in days. A simple plan, with separate towels, clean hands and extra attention to the bathroom and handles, can lower the chances. Decide it now, while everyone is well and you can think straight.

                ## Milestones
                1. Your health service's advice on cleaning during illness read.
                2. A small kit set aside: gloves, bags, cloths, soap and a suitable disinfectant.
                3. A plan for towels, cups, bedding and the toilet agreed.
                4. The weekly schedule cut to the essentials until everyone is better.

                ## Notes
                Some bugs need particular products, so follow official advice. Ask a doctor or pharmacist what to do if anyone at home is very young, old, pregnant or has a weak immune system.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A one-page illness plan and a small kit are ready, based on your health service's advice."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your health service's page on stopping bugs at home"
                - "Put gloves, bags, soap and cloths together in one box"
                - "Decide which towels and which toilet an ill person would use"
                - "Write the three cleaning jobs that would matter most that week"
            - name: Whole-home circuit in thirty minutes
              description: |-
                ## Purpose
                Some weeks there is only one half hour for the entire home. A circuit, with a fixed route and a fixed number of minutes in each room, keeps everything just about right. It also works well with a friend, a podcast or loud music.

                ## Milestones
                1. A route planned that never doubles back.
                2. Minutes set for each room, adding up to thirty.
                3. The kit carried with you in one bucket or bag.
                4. The circuit finished three times, with the route improved after each.
              priority: low
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Three thirty-minute circuits have been finished, and every room was reached each time."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Draw the shortest route through your home"
                - "Give each room a number of minutes"
                - "Carry the kit with you and do the circuit once"
                - "Change the route where you had to go back"
            - name: Clear floors and surfaces for faster cleaning
              description: |-
                ## Purpose
                Moving things can take longer than wiping under them. Look at one counter, one shelf and one floor that are slow to clean, and ask what could live somewhere else. A hook, a tray or one less ornament can save minutes every week.

                ## Milestones
                1. The three slowest spots to clean named.
                2. Things moved, grouped on a tray or lifted off the floor.
                3. The same spots timed again.
                4. One more spot chosen for next month.

                ## Notes
                This is about making cleaning easier, not about getting rid of things you love.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Three slow spots now take less time to clean, with before and after minutes written down."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Name the three spots that take longest to clean round"
                - "Lift everything possible off one floor"
                - "Group small things on a tray that moves in one go"
                - "Time those spots again on the next cleaning day"
            - name: Most hated job split, swapped or dropped
              description: |-
                ## Purpose
                Every home has one job that sits there all week, making people feel guilty. It may be the plughole, the litter tray or the stairs. Naming it out loud and finding a way round it can remove more stress than any new product.

                ## Milestones
                1. The most hated job named by each person.
                2. Ways round it listed: swap, split, shorten, do less often or pay for help now and then.
                3. One way tried for a month.
                4. The result kept or changed.

                ## Notes
                A job nobody will do may not need doing so often. Check whether it matters for health before you drop it.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "The most hated job has been done four weeks running under the new arrangement, without a reminder."
                cadence: phased
                effort_hours_estimate: "1"
              tasks:
                - "Ask each person which job they dread"
                - "Offer a swap for a job you do not mind"
                - "Cut the job into two shorter ones if nobody wants it"
                - "Check after a month whether it is getting done"
            - name: Vacuum, mop or borrowed machine chosen
              description: |-
                ## Purpose
                The wrong machine ends up in a cupboard. Think about your floors, stairs, storage, hearing and strength before you look at brands. For a carpet that needs washing once a year, borrowing or hiring can make more sense than buying.

                ## Milestones
                1. Your floors, stairs and storage space written down.
                2. Weight, noise, running costs and spare parts compared for three choices.
                3. Second-hand, repaired and shared options considered.
                4. One choice made, with the reason.

                ## Notes
                Start from the **Purchase decision** template. If lifting is hard, try the weight in a shop or at a friend's home first.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One machine, or a way to borrow one, is chosen against written needs, with the reason recorded."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Check whether the one you have only needs a new filter, belt or brush"
                - "List your floor types and any stairs"
                - "Ask friends which machine they would buy again"
                - "Compare three options by weight, noise and spare parts"
            - name: First shared power hour
              description: |-
                ## Purpose
                Cleaning alone while others relax breeds resentment. Cleaning together for one hour, with music on and a treat at the end, gets through a surprising amount. Try it once with everybody who lives in the home and see who wants to do it again.

                ## Milestones
                1. A time picked that suits everyone.
                2. Jobs written on slips of paper, with one easy one for each person.
                3. One hour of cleaning, with everybody starting and stopping together.
                4. Something nice planned for straight after.

                ## Notes
                If you live alone, do it with a friend on a call, each in your own home.
              priority: medium
              deadlineOffsetDays: 30
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Everyone in the home has cleaned for the same hour, and a date for the next one is set."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Pick an hour this month when everyone is home"
                - "Write each job on a slip of paper"
                - "Let people draw or choose their slips"
                - "Plan the treat for the end"
            - name: One-hour clean before visitors
              description: |-
                ## Purpose
                Friends call to say they are round the corner, and suddenly the home looks different. A fixed one-hour list, in order of what visitors really notice, gets you calm and ready. Entrance, bathroom, somewhere to sit, kitchen: that is nearly all of it.

                ## Milestones
                1. A one-hour list written in order of what matters.
                2. A shorter fifteen-minute version below it.
                3. The list tried once before a real visit.
                4. A basket ready for sweeping up clutter, to be sorted later.

                ## Notes
                People come to see you. If time runs out, wipe the toilet, open a window and get the drinks out.
              priority: medium
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Visitors have been welcomed after a one-hour clean done from your written list."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Stand at your front door and note what a visitor sees first"
                - "Write a one-hour list and a fifteen-minute list"
                - "Try the short list this week as a test"
                - "Keep both lists with your cleaning kit"
            - name: Rental inspection ready in one day
              description: |-
                ## Purpose
                Inspections by a landlord or agent are part of renting in many places, and they make people nervous. One planned day, using the inventory or check-in photos as your guide, covers most of what they look at. It is also a good time to report repairs.

                ## Milestones
                1. The notice and the date checked against your agreement.
                2. The check-in list or photos used as the guide.
                3. Kitchen, bathroom, floors and walls done in that order.
                4. Repairs that are the landlord's job listed in writing.

                ## Notes
                If the notice or the number of visits seems unfair, a local housing advice service can explain your rights.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The inspection has taken place, dated photos of each room are saved, and repairs have been reported in writing."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Read the inspection notice beside your agreement"
                - "Find your check-in photos or inventory"
                - "Clean in order of kitchen, bathroom, floors and walls"
                - "Photograph each room when you finish"
            - name: Reset after a party, trip or holiday
              description: |-
                ## Purpose
                Coming home to chaos can undo a good break. A short reset, split into tonight, tomorrow and later in the week, gets the home working again without spoiling the memory. Do the smelly and the wet things first and leave the rest.

                ## Milestones
                1. Food, rubbish and wet things dealt with on the first evening.
                2. Laundry started, one load at a time.
                3. Floors and bathroom done within a few days.
                4. The normal schedule picked up again, without trying to catch up.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The home was back to its normal schedule within three days of the event or trip."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write your tonight, tomorrow and later list"
                - "Clear the fridge and bins of anything that will spoil before you go"
                - "Unpack one bag completely before you sit down"
                - "Restart the schedule at today's job and skip the missed ones"
            - name: Festival or new year clean planned ahead
              description: |-
                ## Purpose
                Many families clean the whole home before Eid, Passover, Lunar New Year, Diwali, Nowruz, Christmas or another important day. Spreading it over three or four weeks keeps the meaning and loses the exhaustion. Everyone can take a part, including those who can only sit and polish.

                ## Milestones
                1. The date and what must be ready by then written down.
                2. The work spread over three or four weeks.
                3. A part given to every person, old and young.
                4. The last day kept free for cooking, rest or prayer.

                ## Notes
                If your tradition has its own rules for this clean, ask a family elder or your own teacher.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The home was ready the day before the festival, with the work shared and spread over at least three weeks."
                cadence: cyclic
              tasks:
                - "Write down what must be ready and by which date"
                - "Split the work into weekly parts"
                - "Ask each person which part they would like"
                - "Start the festival clean four weeks ahead @recurring(yearly)"
            - name: Cleaning with a baby or toddler around
              description: |-
                ## Purpose
                With a small child, the day is made of ten-minute gaps and you are tired. Cut the schedule to what protects health: feeding things, the bathroom, floors where they crawl, and laundry. The rest can wait for a season without harm.

                ## Milestones
                1. A short list of four or five jobs that really matter now.
                2. Jobs matched to naps or to another adult being home.
                3. Products, buckets and cords kept out of reach, always.
                4. One offer of help accepted.

                ## Notes
                Never leave water in a bucket near a small child, and lock away washing and dishwasher capsules. Ask your midwife, nurse or doctor how to clean bottles and feeding equipment.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The short list has been kept for a month, and every cleaning product is out of a child's reach."
                cadence: rolling
              tasks:
                - "Choose the four jobs that matter most right now"
                - "Say yes to the next person who offers to help, and name a job"
                - "Make sure products and buckets are still out of reach @recurring(monthly:6)"
                - "Pause the rest of the schedule without guilt"
            - name: Children's share of the cleaning
              description: |-
                ## Purpose
                Children can help from a young age if the job is small, safe and truly theirs. Wiping a table, matching socks, emptying a small bin or sweeping a step all count. Expect it to be slower for a while, and thank them for the work, not the result.

                ## Milestones
                1. One or two jobs chosen with each child, to suit their age and ability.
                2. The job shown, done together, then done alone.
                3. Water or a damp cloth used, and no strong products.
                4. Six weeks kept, with the job changed when it gets boring.

                ## Notes
                Every child is different. Go by what they can do safely, not by a chart.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Each child has done their own cleaning job most weeks for six weeks."
                cadence: rolling
              tasks:
                - "Ask each child which job they would like to own"
                - "Do it together twice before they do it alone"
                - "Spend ten minutes cleaning side by side with the children @recurring(weekly:sat)"
                - "Swap jobs when someone gets fed up"
            - name: Shared house kitchen and bathroom kept fair
              description: |-
                ## Purpose
                In a shared house, nobody owns the mess in the rooms everyone uses. A short rota for the kitchen, bathroom, bins and floors, agreed by everybody, prevents most of the cross notes on the fridge. Keep it to shared spaces and leave bedrooms alone.

                ## Milestones
                1. Shared jobs agreed, with what done means for each.
                2. A rota that moves round every week.
                3. A shared fund or a turn system for basic products.
                4. A ten-minute chat held once a month.

                ## Notes
                If one person keeps missing their turn, talk to them early and in person, before you message the whole group.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The rota has gone round everyone at least once, and no shared job was missed two weeks running."
                cadence: rolling
              tasks:
                - "List only the jobs in rooms that everyone uses"
                - "Ask everyone to agree what done means for each"
                - "Do your turn and move the rota on @recurring(weekly:sun)"
                - "Suggest a ten-minute house chat about how it is going"
            - name: Schedule for one person living alone
              description: |-
                ## Purpose
                Living alone means every job is yours, but there is less mess and nobody to argue with. Small daily habits can carry nearly all of it. Put something you enjoy at the end, because no one else is there to say well done.

                ## Milestones
                1. The week cut to one job a day of fifteen minutes or less.
                2. Big jobs split across a month.
                3. A plan for heavy or high jobs, with someone to ask.
                4. A visitor, a call or a treat planned as a reason to finish.

                ## Notes
                Tell someone before you climb a step ladder or move anything heavy, and keep your phone on you while you do it.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The one-a-day plan has been kept for a month, and you know who to ask for heavy jobs."
                cadence: rolling
              tasks:
                - "Choose one fifteen-minute job for each weekday"
                - "Name a person or service for heavy lifting and high places"
                - "Invite someone round or plan a treat once the month's cleaning is done @recurring(monthly:27)"
                - "Drop the jobs that one person's mess does not need"
            - name: Schedule for shift work and long hours
              description: |-
                ## Purpose
                Any plan built on Saturdays is useless if you work Saturdays. Tie jobs to the shape of your shifts instead: before a run of lates, after a run of nights, on the first day off. Keep noise away from anyone who sleeps in the day.

                ## Milestones
                1. Jobs matched to kinds of day, such as work day, changeover and day off.
                2. Quiet jobs and noisy jobs separated.
                3. Rest protected on the first day after nights.
                4. The plan tested over one full shift pattern.

                ## Notes
                If two people work opposite hours, leave each other a note of what is done. It saves a row at seven in the morning.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A cleaning plan based on your shift pattern has worked for one full cycle."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Write your next shift pattern on one page"
                - "Put one small job on each work day and two on days off"
                - "Mark which jobs are too noisy when someone is sleeping"
                - "Adjust the plan after one full shift pattern"
            - name: Cleaning with pain, fatigue or a disability
              description: |-
                ## Purpose
                Energy is the budget here, not time. Sitting down, using long-handled tools, doing one room a day and letting machines work can keep a home comfortable without making tomorrow worse. Some jobs belong to somebody else, and asking is part of the plan.

                ## Milestones
                1. Jobs sorted into can do, can do sitting and cannot do.
                2. The cannot do jobs given to a person or service.
                3. Light tools or long handles borrowed or tried.
                4. Rest written into the schedule as a real item.

                ## Notes
                Ask an occupational therapist or your doctor about tools, pacing and any home help where you live.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The schedule has been kept for a month at a pace your body can manage, and someone else does the jobs you cannot."
                cadence: rolling
              tasks:
                - "Sort your jobs into can do, can do sitting and cannot do"
                - "Ask your local services about home help"
                - "Try one long-handled tool before you buy it"
                - "Plan the week around your energy and move one job off your list @recurring(weekly:sun)"
            - name: Bare minimum list for hard weeks
              description: |-
                ## Purpose
                Grief, burnout, exams, illness or a new baby can make any schedule impossible. A list of five things, written now, tells you what still matters and lets you leave everything else alone. Clean dishes, clean clothes, rubbish out, a usable toilet and a clear path to the door will do.

                ## Milestones
                1. Five jobs or fewer chosen as the bare minimum.
                2. The list written on a card where you will find it.
                3. One person told they can ask how you are doing.
                4. A plan to return to normal slowly, one job at a time.

                ## Notes
                A shop-bought meal, or a friend doing one load of washing, is a good answer. If you have felt low for more than a couple of weeks, please talk to a doctor. If you ever feel unsafe, ring a crisis line or your emergency number now.
              priority: high
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A card with no more than five jobs is up in the home, and one person you trust knows about it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write the five jobs that would keep you safe and fed"
                - "Put the card where you will see it on a bad day"
                - "Tell one person you trust that the card exists"
                - "Keep a small stock of easy meals and bin bags"
            - name: Pet hair, litter and muddy paws
              description: |-
                ## Purpose
                Animals bring joy and a steady layer of hair. A towel by the door, a daily minute on the worst spot and a washable cover do more than one heroic clean. Some cleaners and scented oils can harm animals, so the products matter as much as the schedule.

                ## Milestones
                1. The two or three spots where hair and mud gather named.
                2. Washable covers or towels on those spots.
                3. Litter, cage or bowl cleaning given its own day.
                4. Products checked for safety around your animal.

                ## Notes
                Ask your vet which cleaners are safe for your kind of animal. If you are pregnant or have a weak immune system, ask your doctor before you handle cat litter.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Covers are washed weekly, bowls and litter have a set day, and the products you use are safe for your animal."
                cadence: rolling
              tasks:
                - "Find the two spots that collect the most hair"
                - "Put an old towel by the door for wet days"
                - "Wash the animals' covers and bowls @recurring(weekly:fri)"
                - "Show your vet a list of the cleaners you use"
            - name: Relative's home kept clean alongside yours
              description: |-
                ## Purpose
                Looking after a parent's or friend's home as well as your own can take every free hour. Pick the few jobs that keep them safe and comfortable, do those each visit, and find help for the rest. They should still decide how their own home is run.

                ## Milestones
                1. The person asked what matters most to them.
                2. A visit list of four or five jobs: kitchen, bathroom, floors, bins, bed.
                3. Other relatives, neighbours or a cleaning service asked to take a share.
                4. Something enjoyable kept in each visit.

                ## Notes
                Look out for trip hazards, out-of-date food and anything that has changed. If you are worried, talk with them about contacting their doctor or care team.
              priority: medium
              frontmatter:
                mode: service
                output_kind: habit
                success_criteria: "The visit list has been kept for two months, at least one other person helps, and your own schedule has survived."
                cadence: rolling
              tasks:
                - "Ask them which jobs would help the most"
                - "Write a visit list that fits in one hour"
                - "Do the visit list, then sit down together @recurring(weekly:thu)"
                - "Ask one other person to take a regular turn"
            - name: Catch-up plan after weeks of nothing
              description: |-
                ## Purpose
                Life happens, and some homes go weeks without a clean. Facing the whole mess at once is how people give up. Go in layers instead: rubbish, dishes, laundry, then surfaces, then floors, across the entire home, stopping after each one.

                ## Milestones
                1. Rubbish out of every room.
                2. Dishes and laundry gathered, then done in batches.
                3. Bathroom and kitchen made safe and usable.
                4. The normal schedule restarted with only three jobs.

                ## Notes
                If it feels too big, ask one person to sit with you while you start. If there is sewage, spreading mould or pests, get professional advice first.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The rubbish, dishes, laundry, bathroom and kitchen are done, and three regular jobs have restarted."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Go through every room with one rubbish bag"
                - "Wash one sink of dishes or one load of clothes and leave the rest"
                - "Clean the toilet and basin"
                - "Choose the three jobs you will restart first"
            - name: Schedule anyone could follow without you
              description: |-
                ## Purpose
                In many homes one person carries the whole plan in their head. If they are ill, away or simply tired, everything stops. Writing it so that a guest, a teenager or a relative could run the week frees that person, and it is useful in any emergency.

                ## Milestones
                1. Each job written with where things are and what done looks like.
                2. Bin days, machine settings and product rules included.
                3. A full week run by someone else from the page.
                4. The questions they had to ask added to it.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Another person has run the cleaning for one full week using only the written schedule."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Write how you do one job as if explaining it to a guest"
                - "Add bin days, machine settings and where things live"
                - "Take a week off and let someone else follow it"
                - "Bring the written schedule up to date @recurring(yearly)"
---

# Household Cleaning Schedule

This area gives a home a simple cleaning rhythm, so nobody has to work out what needs doing or lose a whole day to it. It starts with what clean enough means to you, then builds daily, weekly and monthly routines room by room. After that come the skills, the one-off cleans for visitors and inspections, and versions for babies, shift work, living alone, illness and hard weeks.

Repeating is the whole point: two short daily resets, a set day for each room, one rotating extra job a week and a look back every quarter. The Household chores, Habit tracker and Purchase decision templates pair with it. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
