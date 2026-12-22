---
id: nature-outdoors.day-hiking
name: Day Hiking
description: "Day walks that fit your legs, your weather and your transport: easy first outings, honest time estimates, a simple day bag, safety habits and a growing list of favourite routes."
category: personal
version: 1.0.0
tags: [nature-outdoors, day-hiking, everyone, walking, hiking, beginner-hiker, route-planning, car-free]
author: Aurum Technology
starter_structure:
  templates:
    - operational-checklist
    - habit-tracker
    - purchase-decision
    - training-program
  pillars:
    - name: Nature & Outdoors
      emoji: "🏞️"
      description: "Time outside, on purpose: hiking and wild camping, birding and wildlife, foraging and growing, water and mountains, outdoor skills and safety, and a seasonal rhythm that gets you out of the house."
      pillarFrontmatter:
        review_cadence: quarterly
      areas:
        - name: Day Hiking
          description: "Planning day hikes, covering route finding, distances, weather, kit, transport to trailheads and building a list of favourite walks."
          projects:
            - name: First easy walk from your own door
              description: |-
                ## Purpose
                The easiest hike to finish is the one that starts at your front door. Walk or wheel for thirty minutes on streets or paths you half know, and stop to look at something. It needs no kit, no lift and no plan beyond being home for a meal.

                ## Milestones
                1. A half-hour loop, or a there-and-back route, picked.
                2. The walk done at a pace where you can talk.
                3. One good place to stop and look found.
                4. A note made of time, distance and how your body felt.

                ## Notes
                If walking is hard or hurts, start with ten minutes and a bench. Ask your doctor first if you get chest pain, become very breathless or have been told to limit exercise.

                Before you start: this plan is general information, not training and not a guide to a place you do not know. Check the weather, the conditions and the local rules each time, tell somebody where you are going and when you will be back, and go with a qualified guide or instructor for anything beyond your experience. Check with a doctor first if you have a health condition. In an emergency, call the local emergency number.
              priority: medium
              deadlineOffsetDays: 7
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One walk of about thirty minutes from your own door is done, with the time and how you felt written down."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look at a map and pick a half-hour loop from home"
                - "Walk it at a pace where you can still talk"
                - "Stop once for five minutes and look around"
                - "Write down the time and how your legs felt"
            - name: Your real walking pace, timed
              description: |-
                ## Purpose
                Many route times assume a fit walker who never stops. Time yourself over one kilometre or mile on the flat, then again on a slope, and you have two honest numbers to plan with. They tell you more than any app's guess.

                ## Milestones
                1. One kilometre or mile timed on flat ground.
                2. The same distance timed on a slope or rough path.
                3. Your usual stops noted, such as photos, snacks and toilets.
                4. A personal pace written where you plan your walks.

                ## Notes
                Walk the test at your normal speed. A fast time now only leads to bad plans later.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Your pace on the flat and on a slope is written down from real timings, with your usual stops noted."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Measure one kilometre or mile on a free map app"
                - "Time yourself walking it on the flat"
                - "Time the same distance on a slope"
                - "Walk the test again and update your pace @recurring(quarterly)"
            - name: Shoes and socks you already own
              description: |-
                ## Purpose
                For easy paths in dry weather, comfortable trainers are usually fine. Before you spend anything, wear your best pair with your best socks for an hour and check for rubbing, slipping and worn soles. You will know whether you need different footwear or just better socks.

                ## Milestones
                1. Every likely pair of shoes tried on with walking socks.
                2. The best pair worn for an hour outdoors.
                3. Rubbing, slipping and sole wear noted.
                4. A rule written for which walks this pair can manage.

                ## Notes
                Short toenails and dry socks help more than people expect.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "You have chosen one pair of shoes and socks you own, worn them for an hour and written which walks they suit."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Line up every pair that might work"
                - "Press each sole and look for worn tread"
                - "Wear the best pair and your thickest socks for an hour"
                - "Write down which paths this pair can manage"
            - name: Walking kit already in the house
              description: |-
                ## Purpose
                A first day walk rarely needs new kit. An old school bag, a refilled drinks bottle, a jumper, a cheap waterproof, a hat and some plasters from the bathroom cover most of it. Lay it all out and see what is really missing.

                ## Milestones
                1. A bag that sits well on your back found.
                2. Warm, waterproof and sun layers gathered.
                3. Water bottle, snack box, torch and plasters added.
                4. Real gaps listed, with who might lend each one.

                ## Notes
                Cotton dries slowly and feels cold when wet, so wear wool or sports fabric next to your skin if you have it.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A bag packed with things from home is ready for a short walk, with a short list of real gaps."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Empty one bag and put it on the bed"
                - "Collect layers, a bottle, a torch and plasters from around the house"
                - "List what is missing"
                - "Ask two people whether they could lend something"
            - name: Five-minute forecast check
              description: |-
                ## Purpose
                Weather decides more walks than fitness does. Learn to find the hour-by-hour forecast for the place you are going, not the nearest city, and look at rain, wind, temperature, storms and sunset. Five minutes the evening before and two in the morning is enough.

                ## Milestones
                1. Your national weather service's page or app saved.
                2. The forecast for a walking place found, hour by hour.
                3. Your own comfortable limits written for rain, wind, heat and cold.
                4. The forecast checked before three walks and compared with what happened.

                ## Notes
                High ground is colder and windier than the town below. Use a mountain forecast if your country has one.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "You can find rain, wind, temperature and sunset for any walk in under five minutes and have written limits for each."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Save your national weather service's page"
                - "Find the hourly forecast for one walk near you"
                - "Write your own limits for wind, rain, heat and cold"
                - "Compare the forecast with the real day three times"
            - name: Someone who knows where you are
              description: |-
                ## Purpose
                The cheapest safety kit is a message. Tell one person where you are going, the route you plan, when you expect to finish and what they should do if they have not heard from you. Do it for small walks too, so it is a habit by the time the walks get bigger.

                ## Milestones
                1. One reliable person asked.
                2. A short message written that you can copy for every walk.
                3. A finish time and a worry time agreed.
                4. The finish message sent after three walks in a row.

                ## Notes
                Name the start, the route, who is with you and what you are wearing. Always say when you are back, or they may raise the alarm for nothing.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Someone has your route and finish time for every walk, and you have sent the finish message three times in a row."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask one person if they will hold your walk plans"
                - "Write a message with start, route, finish time and worry time"
                - "Agree what they should do if you do not reply"
                - "Send it for your next walk, however short"
            - name: Free places to find good routes
              description: |-
                ## Purpose
                Good routes do not have to cost anything. Libraries lend maps, parks and councils publish waymarked trails, walking charities share leaflets, and local groups know which paths flood. Find three sources you trust, because random routes online can be out of date or wrong.

                ## Milestones
                1. Three route sources saved, at least one from an official body.
                2. One printed or borrowed map of your area found.
                3. Two routes checked against a second source.
                4. One local person or group asked for a favourite.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Three trusted route sources are saved, and two routes have been checked against a second source."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Search your park, council or forest service site for marked trails"
                - "Ask the library about local maps and walking guides"
                - "Check one online route against an official map"
                - "Ask someone local for a path they love"
            - name: Five walks you can reach this month
              description: |-
                ## Purpose
                A walk you can get to on an ordinary Saturday is worth ten famous ones you cannot. List five within reach by foot, bus, train, bike or lift, and note the length, the climb and how you would get home. Choosing becomes easy when the homework is done.

                ## Milestones
                1. Five walks listed with length, climb and time.
                2. A way there and back found for each, with the last service noted.
                3. At least one step-free or very easy option included.
                4. One picked for this month.

                ## Notes
                No hills near you? Choose by water, trees or length instead.
              priority: medium
              deadlineOffsetDays: 28
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A list of five reachable walks shows length, climb and transport for each, with one date in the calendar."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Draw a circle on the map of what you can reach in an hour"
                - "List five walks inside it with length and climb"
                - "Look up how to get there and back for each"
                - "Pick your next walk from the list @recurring(monthly:2)"
            - name: Reading a route description before you go
              description: |-
                ## Purpose
                Words like moderate, exposed or strenuous mean different things to different writers. Read the whole description at home, trace it on a map and look for the parts that could stop you: a steep gully, a river crossing, a cliff edge, a long road section. Surprises are for birds and cakes, not for cliffs.

                ## Milestones
                1. Distance, climb, surface and grade noted for one route.
                2. The hardest part found and looked at on a map or in photos.
                3. Escape points, shelter, water and toilets marked.
                4. A yes, a no or a not yet decided for that route.

                ## Notes
                Check the landowner's or park's site for closed paths, tree felling, hunting or fire risk.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "For one route you can name the distance, the climb, the hardest part and two places to cut it short."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose one route and read every line of it"
                - "Trace it on a map with your finger"
                - "Find a photo of the steepest or narrowest part"
                - "Mark two places where you could turn off early"
            - name: Time estimate with climbs and breaks
              description: |-
                ## Purpose
                Walkers have used a simple sum for over a century, known as Naismith's rule: an hour for every five kilometres, plus an hour for every six hundred metres of climbing. It suits a fit walker who does not stop, so add your own breaks and slow patches. After a few walks your estimates get close.

                ## Milestones
                1. The sum worked out for two routes on your list.
                2. Breaks, photos and rough ground added.
                3. Your estimate compared with the real time on two walks.
                4. A personal correction written down, such as add a third.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Your estimate for a walk was within half an hour of the real time on two walks in a row."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find the distance and climb of your next walk"
                - "Work out the basic time, then add breaks"
                - "Write your estimate before you set off"
                - "Compare it with the real time and adjust"
            - name: Turn-back time for every walk
              description: |-
                ## Purpose
                Getting caught by darkness or the last bus usually starts with one more bend in the path. Before you leave, set the time at which you will turn round wherever you are, based on sunset, transport and the slowest walker. Say it out loud to everyone.

                ## Milestones
                1. Sunset and the last service home checked.
                2. A turn-back time set with at least an hour to spare.
                3. The time shared with the group and with your person at home.
                4. The rule kept on three walks, even with the top in sight.

                ## Notes
                Carry a torch even on a day walk. A phone is a poor torch, because its battery is also your map and your call for help.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Your last three walks each had a turn-back time set in advance, and you kept to it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look up sunset for your next walk"
                - "Count back an hour or more and write the time down"
                - "Set an alarm on your phone for it"
                - "Tell whoever is with you before you start"
            - name: Day bag that fits the walk
              description: |-
                ## Purpose
                Too much weight spoils a short walk and too little spoils a long one. Keep one core list that goes on every walk: water, food, a warm layer, a waterproof, a map, a torch, a whistle and a small first aid kit. Then add for season and distance. Weigh the bag once and you will start to leave things out.

                ## Milestones
                1. A core list of about ten things agreed.
                2. Extra lists written for hot days, cold days and long days.
                3. The bag packed and worn for an hour.
                4. The first aid kit, torch and whistle checked.

                ## Notes
                Start from the **Operational checklist** template. Many hiking groups publish a standard kit list, which is a good check on your own.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A written core list and three add-on lists exist, and the bag packed from them has been worn for an hour."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write your core list from the template"
                - "Pack it and wear the bag round the block"
                - "Add short lists for heat, cold and long days"
                - "Test the torch and look over the first aid kit @recurring(quarterly)"
            - name: Food and water for a day on foot
              description: |-
                ## Purpose
                Running out of water or energy turns a good walk sour in an hour. Many hiking guides suggest about half a litre of water an hour in mild weather and up to twice that in heat. Use it as a starting point and watch what you really drink. Pack food you like that survives being squashed.

                ## Milestones
                1. Water needed for your next walk worked out, with a bit spare.
                2. Safe places to refill found, or enough carried.
                3. A lunch and two snacks that travel well chosen.
                4. What you really ate and drank noted on two walks.

                ## Notes
                Do not drink from streams unless you know how to treat the water. If you have a heart, kidney or blood sugar condition, ask your doctor how much to eat and drink on a long walk.
              priority: medium
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "You finished two walks with a little food and water left, and have your usual amounts written down."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Measure how much your bottles hold"
                - "Work out water for your next walk, plus a bit spare"
                - "Pack a lunch that will not mind being squashed"
                - "Note what came home uneaten"
            - name: Layers for changing weather
              description: |-
                ## Purpose
                You will be hot going up, cold when you stop and wet when the forecast is wrong. Three thin layers, one to move sweat, one to keep you warm and one to stop wind and rain, work better than one thick coat. Most of it can come from sports clothes you already have.

                ## Milestones
                1. A base, a warm and a waterproof layer put together.
                2. Hat, gloves and sun cover added for the season.
                3. The layers tested on one cold or wet walk.
                4. A rule set: take a layer off before you sweat, put one on when you stop.

                ## Notes
                It gets about one degree Celsius colder for every 100 to 150 metres you climb, before you count the wind.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "You stayed dry and warm enough on one cold or wet walk using layers you can put on in two minutes."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Pick three layers from your wardrobe"
                - "Stand in the rain or shower in your waterproof for five minutes"
                - "Practise adding and removing a layer in under two minutes"
                - "Add hat, gloves and sun cover for the season"
            - name: Phone ready for a day without signal
              description: |-
                ## Purpose
                A phone is a fine map until the battery dies. Save the area offline, use flight mode to save power, and keep the phone warm and dry, because cold drains batteries. Then carry a paper map or a printed route as well.

                ## Milestones
                1. The map area saved offline and opened in flight mode.
                2. A way to read out or share your location learned.
                3. Battery use measured on one walk.
                4. A paper backup in the bag.

                ## Notes
                Turn flight mode off now and then if someone may need to reach you, and before you make any call for help.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "With the phone in flight mode you can show where you are on a saved map, and a paper backup is in your bag."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Save an offline map of your nearest walking area"
                - "Open it in flight mode and find your position"
                - "Learn how to read out your location from the app"
                - "Update offline maps and check the battery still lasts @recurring(monthly:27)"
            - name: Emergency call plan where you walk
              description: |-
                ## Purpose
                If someone breaks an ankle two hours from the road, you will want the steps ready. Find out which number to call where you walk, what rescuers will ask, and how to signal without a phone. It takes half an hour at home and could matter a great deal.

                ## Milestones
                1. The emergency number and any text or app service noted and set up.
                2. The local whistle or torch signal learned, as it differs between countries.
                3. A card written: where, who, what happened, how many, what you can see.
                4. Keeping someone warm and still practised at home.
                5. A basic outdoor first aid course looked up.

                ## Notes
                Use the official advice from your rescue service, park or emergency service. Stay put once you have called, unless they tell you to move.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can say the number, the signal and the five facts rescuers need, without looking at the card."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look up the emergency number and text service where you walk"
                - "Learn the whistle signal used in your area"
                - "Write the five facts on a card for your bag"
                - "Practise the call out loud with a friend"
            - name: Health questions before longer walks
              description: |-
                ## Purpose
                Walking suits most people, but going from the sofa to six hours in the hills is a big step. Talk to a doctor, nurse or physio first if you have a heart, lung, joint or blood sugar condition, or take regular medicine. Do the same if you are pregnant or have not been active for a long time. Ask what to watch for and how fast to build up.

                ## Milestones
                1. Your conditions, medicines and past injuries listed.
                2. The right person asked about distance, hills, heat and cold.
                3. Warning signs that mean stop written down.
                4. Medicines for the day added to your bag list.
                5. Walking companions told what they need to know.

                ## Notes
                Stop and get help for chest pain, fainting, sudden breathlessness or confusion, whoever it happens to.
              priority: high
              deadlineOffsetDays: 35
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "You have written advice on distance, hills and warning signs from a health professional, or a clear reason why you do not need it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List conditions, medicines and old injuries"
                - "Ask your doctor, nurse or physio how to build up safely"
                - "Write your stop signs on your bag card"
                - "Go over your health notes before the main walking season @recurring(yearly)"
            - name: Trailheads by bus, train and lift share
              description: |-
                ## Purpose
                You do not need a car to hike, and without one you never have to walk back to where you parked. Look for paths that start at stations, village stops or park shuttles, and save the timetable for the way home. Lift shares through a walking group fill the gaps.

                ## Milestones
                1. Three trailheads reachable by public transport listed.
                2. First and last services noted, with weekend and winter changes.
                3. A taxi or lift number saved as a backup.
                4. One walk done without a car.

                ## Notes
                Agree on fuel money before you set off if someone gives you a lift. If you drive, park where the signs allow and never block gates.
              priority: medium
              frontmatter:
                mode: research
                output_kind: artifact
                success_criteria: "Three trailheads are listed with times there and back, and one walk has been done without a car."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Search the transport map for stations near green space"
                - "Note the last service home for three trailheads"
                - "Join one walking group's lift share page"
                - "Look for timetable changes @recurring(quarterly)"
            - name: One walk in the diary every week
              description: |-
                ## Purpose
                Waiting for a free day and good weather means walking twice a year. Put one walk in the diary each week, even if it is forty minutes before work or a lap of the park after dinner. Small regular walks are what make the big ones possible.

                ## Milestones
                1. A regular day chosen, with a backup.
                2. Eight weekly walks done, whatever their length.
                3. A short bad weather route picked.
                4. One friend told, or one walk shared.

                ## Notes
                Start from the **Habit tracker** template. A missed week is only a missed week.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Eight weekly walks are ticked off within ten weeks."
                cadence: rolling
              tasks:
                - "Choose your walking day and a backup day"
                - "Pick a short route for bad weather"
                - "Go for this week's walk @recurring(weekly:sat)"
                - "Ask a friend to join one walk a month"
            - name: Evening-before routine for walk days
              description: |-
                ## Purpose
                Good mornings are made the night before. Check the forecast and transport, fill the bottles, pack the bag, charge the phone and put your clothes by the door. When the alarm goes, all that is left is breakfast.

                ## Milestones
                1. A list of six evening jobs on the fridge.
                2. Weather, transport and path closures checked by bedtime.
                3. The bag packed and by the door.
                4. The routine done before four walks.

                ## Notes
                Bad forecast? This is the moment to swap to your short, sheltered route, not the moment to cancel the week.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Before your last four walks, the bag was packed and the forecast checked the evening before."
                cadence: rolling
              tasks:
                - "Write your six evening jobs and put them on the fridge"
                - "Put walking clothes and shoes by the door"
                - "Check forecast, transport and bag for tomorrow @recurring(weekly:fri)"
                - "Make lunch before you go to bed"
            - name: Favourite walks list with honest notes
              description: |-
                ## Purpose
                In three years you will not remember which path flooded or where the good bench was. After each walk, write four lines: how to get there, how long it took, the best bit and who it would suit. It becomes the most useful walking guide you own.

                ## Milestones
                1. A simple format chosen, on paper or on your phone.
                2. Ten walks written up.
                3. Each marked for who it suits, such as toddlers, dogs or bad knees.
                4. Three favourites picked and shared.

                ## Notes
                Write a line on anything that went wrong too. A blocked path or a missed bus is worth remembering.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Ten walks are written up with access, time, best bit and who they suit."
                cadence: rolling
              tasks:
                - "Choose a notebook or one page on your phone"
                - "Write up the last walk you remember"
                - "Add this month's walks and star the best one @recurring(monthly:11)"
                - "Send one favourite to a friend"
            - name: Drying out and repacking after a walk
              description: |-
                ## Purpose
                Wet boots in a plastic bag and a forgotten banana make the next walk harder to start. Twenty minutes when you get home sorts it: shake, wipe, hang, refill. Keep shoes away from strong heat, which can crack leather and weaken glue.

                ## Milestones
                1. A drying spot chosen, with newspaper for wet shoes.
                2. Food, litter and damp things out of the bag the same day.
                3. Plasters, snacks and batteries replaced.
                4. The bag ready again within two days.

                ## Notes
                Follow the maker's care label for waterproofs and shoes.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "After your last four walks, the bag was emptied the same day and repacked within two."
                cadence: rolling
              tasks:
                - "Pick a place where wet things can drip"
                - "Empty, dry and repack the bag @recurring(weekly:sun)"
                - "Stuff wet shoes with newspaper"
                - "Keep a short list of what needs replacing"
            - name: A longer walk every month
              description: |-
                ## Purpose
                Stamina grows when you ask a little more of it now and then. Once a month, walk about half an hour longer than the month before, and keep the other weeks easy. Six months of that can turn a two-hour walker into a day walker.

                ## Milestones
                1. Your current comfortable walking time written down.
                2. A small step up planned for each of the next six months.
                3. Four monthly walks completed.
                4. Rest taken the day after, with no pain that lasts.

                ## Notes
                Pain that lasts more than a few days is a reason to ease off and ask a physio or doctor.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Four monthly walks are done, each a little longer than the one before, with no lasting pain."
                cadence: rolling
              tasks:
                - "Write down the longest walk that felt comfortable"
                - "Plan six small steps up from there"
                - "Do this month's longer walk @recurring(monthly:19)"
                - "Take it easy the next day and note how you feel"
            - name: Leg strength and balance twice a week
              description: |-
                ## Purpose
                Hills, steps and uneven ground ask more of your legs than pavements do. Ten minutes twice a week of step-ups, sit-to-stands, heel raises and standing on one leg makes climbs kinder and stumbles less likely. A stair and a kitchen worktop are all the gym you need.

                ## Milestones
                1. Four exercises chosen that suit your body.
                2. Two short sessions a week done for six weeks.
                3. Time standing on one leg measured at the start and the end.
                4. One hill walked again to feel the difference.

                ## Notes
                Hold on to something solid while you balance. If you have had a fall, an injury or an operation, ask a physio which exercises are right.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Twelve short sessions are done in six weeks, and you can balance on each leg for longer than when you began."
                cadence: rolling
              tasks:
                - "Time how long you can stand on each leg, holding on if needed"
                - "Choose four simple exercises"
                - "Do ten minutes of strength and balance @recurring(weekly:tue,thu)"
                - "Walk the same hill after six weeks and compare"
            - name: Walks chosen for each season
              description: |-
                ## Purpose
                One path can be four different walks in a year. Match routes to the season: shade and water in hot months, short sheltered loops in cold or dark ones, blossom, leaves, birds or waterfalls when they are at their best. Where you live may have wet and dry seasons instead, so follow those.

                ## Milestones
                1. Two walks picked for each season where you live.
                2. What to see and when to go noted for each.
                3. Closures for nesting, hunting, flood or fire checked.
                4. One walk done in every season.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "You have done at least one walk chosen for each season over a year."
                cadence: cyclic
              tasks:
                - "List what changes outdoors in each season near you"
                - "Match two walks to each season"
                - "Check for seasonal path closures"
                - "Choose and date the next season's walks @recurring(quarterly)"
            - name: Paper map practice on an easy path
              description: |-
                ## Purpose
                Phones fail, and a paper map shows the whole day at a glance. Learn on a path you already know, so you can match what you see to what is printed. Once streams, walls and bends make sense on paper, contour lines are the next thing to learn.

                ## Milestones
                1. The scale, key and grid of one local map understood.
                2. The map turned to match the ground on a real walk.
                3. Ten features ticked off as you pass them.
                4. Contour lines read well enough to tell uphill, downhill and steep.

                ## Notes
                On a 1:25,000 map, four centimetres is one kilometre on the ground. Contour lines close together mean steep ground.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You followed a two-hour path using only a paper map and could point to where you were at any time."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Borrow or print a map of a path you know"
                - "Read the key and learn ten symbols"
                - "Walk with the map turned to match the ground"
                - "Use only the paper map for part of a walk @recurring(monthly:8)"
            - name: Waymarks and trail grades where you live
              description: |-
                ## Purpose
                Painted stripes, coloured arrows, numbered posts and piles of stones all mean something, and it changes from place to place. Learn the system used near you and what each grade really asks of a walker. It stops you following a mountain bike trail into a ditch.

                ## Milestones
                1. The local waymark colours and symbols written down.
                2. Each trail grade matched to a walk you have done.
                3. Rules noted for shared paths, private land and access.
                4. One marked trail followed without looking at your phone.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can explain the waymarks and grades used near you and have followed one marked trail from start to finish."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find the official guide to trail marks in your area"
                - "Write the colours and grades on one card"
                - "Look up where you are allowed to walk"
                - "Follow one marked trail using only the signs"
            - name: Happy feet and fewer blisters
              description: |-
                ## Purpose
                Blisters start as a small hot spot, and that is the moment to stop. Cover it early, change damp socks and fix the lacing, and many never form. Learn what works for your feet on short walks, not on the day of the big one.

                ## Milestones
                1. Your usual rubbing spots known.
                2. A small foot kit in the bag: tape or plasters and spare socks.
                3. Two ways of lacing tried, for heel slip and for tight toes.
                4. A full walk finished with no new blister.

                ## Notes
                If you have diabetes, poor circulation or numb feet, ask a health professional about foot care before long walks.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Your last three walks ended with no new blisters, and your foot kit is in the bag."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look at your feet after your next walk and note sore spots"
                - "Put tape, plasters and spare socks in the bag"
                - "Try a different way of lacing for heel slip"
                - "Trim toenails and check laces and insoles @recurring(monthly:5)"
            - name: Easier knees going up and down
              description: |-
                ## Purpose
                Downhill often hurts more than up, because each step lands with a bump. Shorter steps, a slower pace and a pair of borrowed poles help many walkers, and so does stopping before you are worn out. Try one change at a time on the same hill.

                ## Milestones
                1. The same slope walked three ways: normal, short steps, and with poles.
                2. The most comfortable way noted.
                3. Poles set to the right height, if you like them.
                4. A limit on steep descents written down for now.

                ## Notes
                Swelling, locking, giving way or pain that does not settle needs a physio or doctor, not a longer walk.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You have tested three ways of going downhill on the same slope and know which one leaves your knees happiest the next day."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find a short slope you can repeat"
                - "Walk down it with short, slow steps"
                - "Borrow a pair of poles and try again"
                - "Note how your knees feel the next morning"
            - name: Stiles, streams and muddy ground
              description: |-
                ## Purpose
                Paths are full of small puzzles: a wobbly stile, stepping stones, a bog, a slope of loose stones. Learning to slow down, test each step and ask for a hand prevents a lot of twisted ankles. Practise the easy versions near home.

                ## Milestones
                1. Five kinds of awkward ground tried on easy paths.
                2. A rule written for water: if it is fast, deep or you cannot see the bottom, turn back.
                3. Three points of contact used on anything steep.
                4. A way round found for one obstacle you do not like.

                ## Notes
                Rivers rise quickly after rain. Never cross moving water to save time.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You have crossed five kinds of awkward ground safely and have a written rule for when to turn back at water."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Choose an easy path with stiles, steps or mud"
                - "Practise three points of contact on a steep bit"
                - "Write your rule for crossing water"
                - "Find a way round the obstacle you like least"
            - name: Ticks, stings and plants to avoid
              description: |-
                ## Purpose
                Small things can spoil a gentle walk: ticks, nettles, wasps, mosquitoes and plants that irritate the skin. Learn the handful that live where you walk, how to avoid them and what to do afterwards. A quick skin check at home is the best habit of all.

                ## Milestones
                1. A local list of biting, stinging and irritating things made from an official source.
                2. The correct way to remove a tick learned, with a tool in the bag.
                3. A skin check done after every walk in long grass or woods.
                4. Signs that need a doctor written down.

                ## Notes
                See a doctor if you get a rash, a fever or feel ill in the days or weeks after a tick bite. If you have a serious allergy, follow your own action plan and carry your medicine.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can name the local hazards, show how to remove a tick and list the signs that mean see a doctor."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your health service's page on ticks and bites"
                - "Learn to spot the two most common irritating plants near you"
                - "Add a tick tool or fine-tipped tweezers to your kit"
                - "Do a skin check after your next walk"
            - name: Animals on the path
              description: |-
                ## Purpose
                Most animals want to be left alone, and most problems start with getting too close. Give cows with calves a wide berth, read up on any larger wildlife where you live, and know what to do about loose dogs. Local advice beats general advice every time.

                ## Milestones
                1. Local advice read on farm animals and wildlife.
                2. A plan written for cattle, loose dogs and one local wild animal.
                3. Anyone who walks a dog with you told the lead rules.
                4. Another route found for one field you do not like.

                ## Notes
                With a dog near cattle, keep it on a short lead, but let go if the cattle chase you. Where there are bears, snakes or other large wildlife, follow the park's own rules.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can say what to do about cattle, loose dogs and the main wild animal where you walk, based on local official advice."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your park's or farming body's advice for walkers"
                - "Write what to do if cattle follow you"
                - "Find a way round one field with animals"
                - "Ask a local walker what to look out for"
            - name: Go, change or cancel rule
              description: |-
                ## Purpose
                The hardest decision in hiking is made at the kitchen table. Write down in advance what makes you go, what makes you pick a lower or shorter walk, and what makes you stay home. Think of storms, high wind, extreme heat, ice, floods and a group that is not up to it. Then the rule decides, not your pride.

                ## Milestones
                1. Clear limits written for wind, storms, heat, cold, rain and daylight.
                2. A lower or shorter spare route saved for each favourite walk.
                3. The rule shared with the people you walk with.
                4. One walk changed or cancelled because of it, without regret.

                ## Notes
                If you hear thunder, leave high or open ground and get into a proper building or a closed car. Weather services advise waiting 30 minutes after the last thunder before you go out again.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A written rule covers six kinds of bad conditions, and the people you walk with have seen it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write what would make you cancel, change or go"
                - "Pick a low, sheltered spare route near home"
                - "Show the rule to anyone you walk with"
                - "Read the rule the evening before your next big walk"
            - name: Path manners and leaving no trace
              description: |-
                ## Purpose
                Paths stay open when walkers treat them well. Take every scrap home, fruit peel included, leave gates as you find them, keep to the path when it is muddy and let faster people pass. Add five minutes of picking up other people's litter if you feel generous.

                ## Milestones
                1. The outdoor code for your country or park read.
                2. A litter bag in your day bag.
                3. Toilet plans made, including what to do with waste where there are none.
                4. One bag of litter brought home that was not yours.
              priority: low
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "You have read the local outdoor code and left nothing behind on your last three walks."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your country's or park's outdoor code"
                - "Put a litter bag and hand gel in your day bag"
                - "Learn the rules for toilets and dogs on your usual paths"
                - "Pick up one small bag of litter on your next walk"
            - name: Walking shoes or boots, chosen slowly
              description: |-
                ## Purpose
                Shoes are the one thing worth taking time over. Decide by the ground you walk on most: light shoes for dry paths, grippy soles for mud, boots if you want more support or carry weight. Try them late in the day with your own socks, when feet are a little bigger.

                ## Milestones
                1. The ground you walk on most written down.
                2. Three pairs tried on a slope with walking socks.
                3. Fit checked at heel, width and toes, with room at the front.
                4. One pair chosen, or a decision made to keep what you have.
                5. Any new pair worn on short walks before a long one.

                ## Notes
                Start from the **Purchase decision** template. Check the return rules, because some shops take back shoes worn only indoors.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One pair is chosen after trying three on a slope, and worn on at least three short walks before a long one."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write down the ground and weather you walk in most"
                - "Try on three pairs late in the day with your own socks"
                - "Walk up and down a slope in each"
                - "Look over the soles and seams of your pair @recurring(yearly)"
            - name: Borrowed and second-hand walking kit
              description: |-
                ## Purpose
                Good outdoor kit often outlives its first owner's enthusiasm, so there is plenty of it second-hand. Ask friends, walking clubs, charity shops, swap groups and kit libraries before you buy new. Rucksacks, fleeces and poles are safe bets. Used boots are shaped to somebody else's feet.

                ## Milestones
                1. A short list of real gaps, in order of need.
                2. Two places to borrow or find used kit near you.
                3. Zips, seams, straps and soles checked before you take anything.
                4. One gap filled for little or nothing.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "At least one real gap in your kit has been filled by borrowing or second-hand, after a check of zips, seams and straps."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List what you missed on your last two walks"
                - "Ask a friend or walking club what they could lend"
                - "Look in charity shops and swap groups"
                - "Test zips, straps and seams before you say yes"
            - name: First half-day hike with a hill
              description: |-
                ## Purpose
                Three or four hours with a proper climb is where a walk starts to feel like a hike. Choose a clear path, a dry day and a hill with a view and a short way down. Go slowly enough to talk on the way up, and stop before you need to.

                ## Milestones
                1. A marked route of three to four hours chosen, with a turn-back time.
                2. Bag, food, water and layers packed from your lists.
                3. Someone at home told the plan.
                4. The hill climbed, or turned back from with good reason.
                5. Notes added to your favourite walks list.

                ## Notes
                No hills where you live? Choose a longer flat route with a few flights of steps along the way.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One walk of three to four hours with a climb is finished, with the real time and how you felt written down."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Choose a hill with a clear marked path"
                - "Work out your time and turn-back time"
                - "Ask someone to come, or pick a well-used path if alone"
                - "Eat and rest at the top for fifteen minutes"
            - name: First full-day hike
              description: |-
                ## Purpose
                Whole days on foot are mostly a matter of pace, snacks and starting early. Pick a route you could cut short in two places, keep the first hour gentle and sit down for a real lunch. Plan the way home as carefully as the walk, because you will be tired.

                ## Milestones
                1. A route of five to seven hours chosen, with two ways to cut it short.
                2. At least three walks of about four hours done first.
                3. An early start and a real lunch stop planned.
                4. The way home arranged so nobody has to drive exhausted.
                5. Feet, knees and energy noted the next day.

                ## Notes
                Unsure about going that far? A walking club or a guided day is a good way to do the first one.
              priority: medium
              deadlineOffsetDays: 150
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One hike of at least five hours is complete, with your person at home told at the start and the finish."
                cadence: one-shot
                effort_hours_estimate: "9"
              tasks:
                - "Count how many four-hour walks you have done so far"
                - "Pick a route with two early exits"
                - "Set an early start and a turn-back time"
                - "Arrange an easy way home and a simple dinner"
            - name: Station to station walk
              description: |-
                ## Purpose
                Ending somewhere new makes a walk feel like real travel. Use a train or bus line as your guide: ride out a few stops and walk back towards home, so every step brings you closer to your own front door. Rivers, canals and old railway paths make good lines.

                ## Milestones
                1. Two stops a comfortable walk apart chosen.
                2. A path between them checked on the map, with few busy roads.
                3. Stops on the way found where you could end early.
                4. The walk finished and added to your list.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "You have walked from one station or stop to another without going back to where you started."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Look along your local line for stops near green space"
                - "Measure the walk between two of them"
                - "Ride out first and walk back towards home"
                - "Save the time of the last service from the end point"
            - name: Sunrise or sunset walk
              description: |-
                ## Purpose
                Light at either end of the day makes an ordinary hill look new. Choose a short path you know well, with one good viewpoint, and walk one way in the dark with a proper torch. Take a warm drink and an extra layer, because waiting is cold.

                ## Milestones
                1. A familiar path with a safe viewpoint chosen.
                2. Sunrise or sunset time and cloud checked.
                3. Torches, spare batteries and warm clothes packed.
                4. The walk done with someone else, or with a firm check-in time.
                5. Ten quiet minutes spent watching.

                ## Notes
                Walk the path in daylight first, and stay well back from edges in poor light.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "You watched one sunrise or sunset from a viewpoint on foot, on a path you had already walked in daylight."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Walk the path once in daylight"
                - "Look up the time of first light or last light"
                - "Check torches and spare batteries"
                - "Pack a warm drink and one extra layer"
            - name: Walking alone with confidence
              description: |-
                ## Purpose
                Going alone means your own pace, your own route and no waiting for anyone. It also means nobody to fetch help, so the plan has to be a little stronger. Build up from busy local paths to quieter ones, and leave a route and a worry time every single time.

                ## Milestones
                1. Three short solo walks done on busy paths.
                2. A check-in message sent before and after each.
                3. A whistle, charged phone and warm layer always in the bag.
                4. Your own rules written for people, dogs, weather and darkness.
                5. One longer solo walk finished.

                ## Notes
                If a person or place feels wrong, turn round. You do not need a reason. A walking group can be a good middle step.
              priority: high
              deadlineOffsetDays: 90
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "You have finished one solo walk of two hours or more, with your route left behind and both messages sent."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Choose a busy local path for your first solo walk"
                - "Send your route and worry time to one person"
                - "Write your own rules for when to turn round"
                - "Step up to a quieter path after three good walks"
            - name: Day hikes with children in tow
              description: |-
                ## Purpose
                Children walk further when there is something to find than when there is somewhere to get to. Choose a short route with water, rocks, trees or a den, double the time you would allow for adults, and pack twice the snacks. A good day ends before the last child is tired.

                ## Milestones
                1. A route with three things to explore picked.
                2. Time doubled and an early way out marked.
                3. Snacks, spare socks and a warm layer packed for each child.
                4. A lost plan taught: stop, stay, blow the whistle.
                5. The walk finished with everyone willing to go again.

                ## Notes
                Keep small children close near water, edges and roads. Follow the maker's instructions for baby carriers, and ask a nurse or doctor if you are unsure about a baby's age or position.
              priority: medium
              frontmatter:
                mode: building
                output_kind: event-completion
                success_criteria: "A walk with children finished early and happy, with each child able to name one thing they found."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Ask the children what they would like to find"
                - "Pick a route with water, rocks or a good tree"
                - "Practise the lost plan in a park or hallway"
                - "Pack twice the snacks you think you need"
            - name: Day hikes with a dog
              description: |-
                ## Purpose
                Dogs make cheerful companions with needs of their own: water, shade, rest and paws that can burn or cut. Build up a dog's distance the way you would your own. Learn where leads are required, and give farm animals and wildlife plenty of room.

                ## Milestones
                1. Your vet asked about distance, age, heat and parasites.
                2. Lead rules and livestock checked for each route.
                3. Water, a bowl, bags and a towel packed.
                4. The dog's distance built up over six walks.
                5. Paws, ears and coat checked after each walk.

                ## Notes
                Young, old and flat-faced dogs need special care. If the ground is too hot for the back of your hand, it is too hot for paws.
              priority: low
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Your dog has finished six walks, each a little longer, with water, rest stops and a paw check every time."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "Ask your vet how far your dog should walk"
                - "Look up lead rules for your three usual routes"
                - "Pack water, a bowl and bags"
                - "Check paws, ears and coat when you get home"
            - name: Back to walking after illness or a long break
              description: |-
                ## Purpose
                After an illness, an operation, a baby or a long dark spell, your old distances can feel out of reach. Start with what you can do on a bad day, not a good one, and repeat it until it feels dull. Then add a little.

                ## Milestones
                1. A starting distance agreed with your doctor, nurse or physio.
                2. The same short walk repeated for a week or two.
                3. Small steps up planned, with rest days between.
                4. Signs that mean slow down written and shared.
                5. One old favourite walked again, in part or whole.

                ## Notes
                Some conditions get worse if you push through tiredness. Follow the advice of the people treating you, above all after a long illness.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "You have walked regularly for six weeks within limits agreed with a health professional, with any setback written down and discussed."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "Ask the person treating you what a safe start looks like"
                - "Choose a flat route with places to sit"
                - "Repeat the same short walk until it feels easy"
                - "Write down how you feel the day after each walk"
            - name: Day hikes in later life
              description: |-
                ## Purpose
                Plenty of people do their best walking after they retire, on quiet weekday paths with time for a long lunch. Balance, eyesight, medicines and recovery deserve a little more thought than they once did. Plan around them and you can keep walking for a long time.

                ## Milestones
                1. Medicines, eyesight and balance talked over at a check-up.
                2. Routes chosen with good surfaces, seats and gentle slopes.
                3. Walking poles or other support tried.
                4. A weekday walking friend or group found.
                5. A rest day kept after each long walk.

                ## Notes
                Some medicines affect how you cope with heat, your balance or how often you need the toilet. Ask your pharmacist how to plan a day outdoors.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For three months you have walked at least monthly with a friend or group, on routes that suit your balance, eyesight and energy."
                cadence: rolling
              tasks:
                - "Ask your pharmacist how your medicines affect a day outdoors"
                - "List local walks with good surfaces and seats"
                - "Meet a friend or group for a weekday walk @recurring(monthly:24)"
                - "Book an eye test if you have not had one lately"
            - name: Step-free walks worth the trip
              description: |-
                ## Purpose
                Needing a wheelchair, a pushchair, a walking frame or a smooth surface should not mean settling for the view from the car park. Many parks, reservoirs, seafronts, forests and old railway lines have firm, gentle paths, but the details are often hidden. Collect the facts that matter and share them, because the next person is looking too.

                ## Milestones
                1. Surface, width, slope, gates and toilets noted for five paths.
                2. One path tried and described honestly, with photos.
                3. All-terrain chairs or scooters to borrow looked up.
                4. Transport and parking checked for access.
                5. Your notes shared with a group, park or access charity.

                ## Notes
                Ring ahead about gates, gravel and broken lifts. Ask for exact widths and slopes, not just whether it is accessible.
              priority: medium
              frontmatter:
                mode: research
                output_kind: artifact
                success_criteria: "Five step-free paths are described with surface, width, slope, gates and toilets, and one has been tried."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "List the surface, width and slope you need"
                - "Ask two parks for details of their firmest paths"
                - "Try one path and photograph every gate and steep part"
                - "Share your notes with a local access group"
            - name: Your own circular route from a map
              description: |-
                ## Purpose
                Following other people's routes is fine, but drawing your own is where maps become fun. Start and end at the same stop, link paths you are allowed to use, and aim for the best view or lunch spot around halfway. Check it on the ground before you invite anyone.

                ## Milestones
                1. A loop of two to four hours drawn on paths open to walkers.
                2. Distance, climb and time worked out.
                3. Road crossings, farmyards, rivers and escape points checked.
                4. The loop walked and corrected.
                5. A clear description written for a friend to follow.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A loop you designed has been walked by you and followed by someone else from your written description."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Pick a start point you can reach without trouble"
                - "Draw a loop using paths marked as open to walkers"
                - "Walk it and correct the map"
                - "Ask the agent to turn your notes into a clear route description"
            - name: Leading friends on a walk
              description: |-
                ## Purpose
                Suggest a route and people start to trust you with their day. Walk it yourself first, choose for the slowest person, and ask quietly about health, kit and worries before you set off. A good leader is mostly someone who counts heads and carries spare snacks.

                ## Milestones
                1. The route walked in advance within the last few weeks.
                2. An honest invitation sent with distance, climb, kit and finish time.
                3. Health needs and emergency contacts gathered privately.
                4. The pace set by the slowest walker, with someone at the back.
                5. Everyone home, and one thing to improve noted.

                ## Notes
                If you want to lead for a club or for money, look into leader training, insurance and the rules where you live.
              priority: low
              frontmatter:
                mode: service
                output_kind: event-completion
                success_criteria: "You led at least three people on a route you had checked, and everyone finished together and on time."
                cadence: one-shot
                effort_hours_estimate: "8"
              tasks:
                - "Choose a route that suits the slowest person you will invite"
                - "Walk it yourself and note the tricky parts"
                - "Send an invitation with distance, climb and kit"
                - "Ask someone steady to walk at the back"
            - name: A very long day on foot
              description: |-
                ## Purpose
                Some walkers want one big day: thirty kilometres, a ridge, a coast from end to end. It is a training project as much as a walk, with feet, food and daylight as the limits. Give it three to four months, and plan two places where you could stop and still be proud.

                ## Milestones
                1. A route, a date and two exit points chosen.
                2. A gradual plan followed, with the longest practice about two thirds of the distance.
                3. Shoes, socks, food and drink tested on long practice walks.
                4. A friend on call, or company for the day.
                5. The day finished, or ended early for a good reason, with notes.

                ## Notes
                Start from the **Training program** template. Rest in the last week, and see a physio about any pain that changes how you walk.
              priority: low
              deadlineOffsetDays: 210
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The long day was attempted after a written training plan, and you finished or stopped safely at a planned exit."
                cadence: phased
                effort_hours_estimate: "60"
              tasks:
                - "Pick the route and look up daylight on the date"
                - "Build a weekly plan from the template"
                - "Test food, shoes and socks on two long practice walks"
                - "Ask a friend to be on call for a lift home"
            - name: Looking after the paths you use
              description: |-
                ## Purpose
                Someone clears the fallen trees, mends the bridges and repaints the signs, and they can always use help. Report problems with a photo and a location, join one work party, or adopt a short stretch near home. After a season you will see paths differently.

                ## Milestones
                1. The right place to report path problems found.
                2. Three problems reported with photos and exact locations.
                3. One volunteer day or litter pick joined.
                4. A short stretch of path checked regularly.

                ## Notes
                Leave saws, bridges and heavy lifting to the organised groups, who have the training and the landowner's permission.
              priority: low
              frontmatter:
                mode: service
                output_kind: habit
                success_criteria: "Three path problems were reported with photos and locations, and you have joined one volunteer day."
                cadence: rolling
              tasks:
                - "Find out who looks after your nearest path"
                - "Report one problem with a photo and location"
                - "Look for a volunteer path day near you"
                - "Walk your adopted stretch and report anything broken @recurring(quarterly)"
---

# Day Hiking

Day Hiking is for anyone who wants to spend a few hours or a whole day on foot and be home by night. It begins at your own front door with your pace, your shoes and a weather check, then moves to routes, timing, food, layers and emergency plans. After that come weekly habits, map reading and foot care, first hills and full days, and projects for solo walkers, families, dog owners, older walkers and anyone who needs a step-free path.

The rhythm is one walk a week, a longer one each month, two short strength sessions and a quick bag and map check. The Operational checklist, Habit tracker, Purchase decision and Training program templates pair with the day bag, the weekly walk, your footwear and a very long day on foot. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
