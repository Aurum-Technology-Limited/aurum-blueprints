---
id: home-household.diy-home-repairs
name: DIY Home Repairs
description: "A safe way into small home repairs, from finding the water shut-off and tightening loose handles to taps, tiles, plaster and knowing when to call a professional."
category: personal
version: 1.0.0
tags: [home-household, diy-home-repairs, homeowner, renter, diy, home-repairs, tools, plumbing-basics]
author: Aurum Technology
starter_structure:
  templates:
    - operational-checklist
    - savings-goal
  pillars:
    - name: Home & Household
      emoji: "🏠"
      description: "The place you live and the machinery that keeps it running: cleaning and chores, maintenance and repairs, renovations, moving house, garden, storage, utilities and the household routines everyone shares."
      pillarFrontmatter:
        review_cadence: monthly
      areas:
        - name: DIY Home Repairs
          description: "Fixing common household problems yourself, covering leaks, sticking doors, tiling, plaster, paint touch-ups and knowing when to call a professional."
          projects:
            - name: Walk-round repair list for every room
              description: |-
                ## Purpose
                Small faults stay broken because they live in your head, one at a time, whenever you trip over them. Walk through each room with a phone and write down everything that drips, sticks, wobbles or shows a crack. A full list turns a nagging feeling into jobs you can choose from.

                ## Milestones
                1. Every room, hallway and outside door looked at once.
                2. Each fault written down with a photo and where it is.
                3. Anything wet, sparking, smelling or sagging marked urgent.
                4. The three easiest jobs marked to do first.

                ## Notes
                Call the right person now for anything urgent. The rest of this area can wait.

                Before you start: this plan is general information, not a safety manual or a substitute for proper training. Follow the law where you live and work, the manufacturer's and label instructions for machinery, chemicals, animal medicines and equipment, and any site safety rules. Use trained, licensed or certified people for regulated work such as electrical, gas, structural, pesticide or veterinary work, and stop if something seems unsafe.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One list covers every room, with a photo of each fault, the urgent ones marked and three easy jobs chosen."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Walk through each room and photograph everything that does not work"
                - "Mark anything that could cause harm or damage as urgent"
                - "Pick the three easiest jobs to start with"
                - "Walk round again and update the repair list @recurring(quarterly)"
            - name: Water shut-off found and tested
              description: |-
                ## Purpose
                When a pipe leaks, the first minute decides how much gets ruined. Your home should have a valve or tap that stops the water. Try under the kitchen sink, in a cupboard, by the meter or where the pipe comes in. Finding it and testing it now takes about ten minutes and needs no tools.

                ## Milestones
                1. The main shut-off found, plus any small ones under sinks and behind the toilet.
                2. The main one turned off gently, checked at a tap, and turned back on.
                3. A photo and a label made so anyone can find it.
                4. Everybody at home shown how it works.

                ## Notes
                Do not force a stiff valve. Ask a plumber or your landlord to free it. In a shared building, ask the manager where your own shut-off is before you touch anything.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "Everyone at home can find the water shut-off, and it has been turned off and on again without trouble."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look for the shut-off under the sink, in cupboards and near the meter"
                - "Turn it off, check that a tap runs dry, then turn it back on"
                - "Label it and photograph where it is"
                - "Turn the water shut-off gently so it does not seize @recurring(yearly)"
            - name: Fuse box and gas shut-off located
              description: |-
                ## Purpose
                In the dark, or with a smell of gas, nobody wants to start searching. Knowing where the fuse box is, which switch controls which room and where the gas turns off lets you act calmly. You only need to find and label them, never open them up.

                ## Milestones
                1. The fuse box found, with a clear path to it.
                2. Each switch matched to a room or appliance and labelled.
                3. The gas shut-off found, if your home has gas.
                4. The numbers for the gas emergency line and power company saved in your phone.

                ## Notes
                Before you switch anything off, save work on computers and make sure no medical equipment depends on it. If you smell gas, do not touch switches or light anything. Leave the building and call the gas emergency line from outside. If a fuse or breaker keeps tripping, call an electrician.
              priority: high
              deadlineOffsetDays: 10
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "The fuse box is labelled, the gas shut-off is known, and the emergency numbers are saved in every adult's phone."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find the fuse box and clear the way to it"
                - "Label each switch by seeing which lights and sockets go off"
                - "Find the gas shut-off, or ask your landlord or supplier where it is"
                - "Save the gas and power emergency numbers in your phone"
            - name: Line between your jobs and a professional's
              description: |-
                ## Purpose
                Knowing what to leave alone is the first skill of doing repairs yourself. Gas, most electrical wiring, roofs, main drains and anything holding the building up belong to someone qualified. Writing your own line down in a calm moment stops you crossing it on a frustrating afternoon.

                ## Milestones
                1. A list of jobs you are happy to try.
                2. A list of jobs that always go to a professional.
                3. Local rules on electrical, gas and plumbing work checked with the building authority.
                4. Names of a plumber, an electrician and a general handyperson noted.

                ## Notes
                The rules on who may do electrical and gas work differ from place to place. When in doubt, treat it as a job for a professional.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Two short lists show which repairs you do and which go to a professional, checked against your local rules."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Sort your repair list into mine, not mine and not sure"
                - "Look up your building authority's rules on home electrical and plumbing work"
                - "Ask friends or neighbours for the names of people they trust"
                - "Put the not mine list where everyone in the home can see it"
            - name: Permission checked if you rent or share
              description: |-
                ## Purpose
                If you rent, live in a shared building or have an old protected home, some repairs are not yours to make. An unapproved hole or a new lock can cost you money or cause a row. Ten minutes with your agreement tells you what is allowed, what needs a yes, and what the landlord must do.

                ## Milestones
                1. The parts of your tenancy or building rules about repairs read.
                2. A list made of what you can do without asking.
                3. One message sent for anything that needs a yes.
                4. The landlord's or manager's own repair duties noted.

                ## Notes
                A local housing advice service can help if the agreement is unclear or you are worried about asking.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "You know in writing which repairs you may do, which need permission and which belong to the landlord or building manager."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find the pages about repairs in your agreement or building rules"
                - "List three things you want to fix and check each one"
                - "Send one clear message asking for permission where you need it"
                - "Save the answer with your tenancy or home papers"
            - name: Tools you already own gathered in one place
              description: |-
                ## Purpose
                Most homes own more tools than they think, spread over drawers, bags and boxes. Bringing them together shows what you can already fix and stops you buying a third screwdriver. A shoebox or bucket is a perfectly good toolbox to begin with.

                ## Milestones
                1. Every tool in the home collected on one table.
                2. Broken, rusty or unsafe ones set aside.
                3. The rest wiped, sorted and put in one box.
                4. A short list made of what you do not have.

                ## Notes
                Keep blades, glue and power tools out of reach of children.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "All your tools live in one box in one place, and you have a short list of what is missing."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Search every drawer and cupboard for tools and spare screws"
                - "Throw out anything with a cracked handle or damaged cable"
                - "Put the rest in one box or bucket"
                - "Write down the three tools you wished you had found"
            - name: Loose screws, knobs and handles tightened
              description: |-
                ## Purpose
                Loose handles become broken ones if they are left. Many wobbles in a home need only a screwdriver and a minute: door handles, cupboard knobs, toilet seats, chair legs, towel rails. This is the quickest hour of repairs you will ever do, and it needs nothing new.

                ## Milestones
                1. Every handle, knob, seat and rail in the home tested by hand.
                2. Loose screws tightened until snug, not forced.
                3. Screws that only spin noted for a proper fix later.
                4. At least five things made firm again.

                ## Notes
                A screw that spins has lost its grip. A slightly larger screw, or a sliver of wood and a little glue in the hole, often holds it.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Every handle, knob and seat has been tested, and at least five loose ones are firm again."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Fetch a screwdriver and start with the door you use most"
                - "Test every handle, knob, toilet seat and rail"
                - "Note any screw that turns without tightening"
                - "Go round the handles and hinges with a screwdriver @recurring(yearly)"
            - name: Slow sink drain cleared by hand
              description: |-
                ## Purpose
                Slow sinks are usually holding hair, soap or grease near the top. You can often clear one with gloves, an old toothbrush and hot water, and no chemicals at all. It is a slightly unpleasant ten minutes with a very pleasing end.

                ## Milestones
                1. The plug or strainer lifted out and cleaned.
                2. Hair and gunk pulled out of the opening.
                3. Hot tap water run through until it drains fast.
                4. A habit agreed to keep hair, fat and food out of the drain.

                ## Notes
                If a drain cleaner has already been poured in, do not open the pipe, and warn anyone who helps you. If several drains are slow at once, the trouble is further down, so call your landlord or a professional.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The sink empties quickly, and everyone knows what should not go down it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Put on gloves and lift out the plug or strainer"
                - "Pull out what you can reach and scrub the opening"
                - "Run hot tap water and watch how fast it drains"
                - "Agree where cooking fat and hair go from now on"
            - name: Squeaky hinge quietened with what you have
              description: |-
                ## Purpose
                Squeaky doors wake babies, housemates and light sleepers. A little petroleum jelly, candle wax or dry bar soap rubbed on the hinge often stops it, and most homes have one of them. It is a two-minute repair that you will notice every day.

                ## Milestones
                1. The noisy hinge found by listening with the door moving slowly.
                2. Old dirt wiped off the hinge.
                3. A thin layer of wax, soap or jelly worked in.
                4. The door opened and closed twenty times without a sound.

                ## Notes
                If you lift out a hinge pin, do one hinge at a time and have someone hold the door. Leave heavy front doors and fire doors to the building manager.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The noisiest door in your home opens and closes in silence."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find the door that squeaks the most"
                - "Wipe the hinge clean with a dry cloth"
                - "Rub in a little wax, soap or petroleum jelly"
                - "Wipe off the extra so it does not gather dust"
            - name: Asbestos, old paint and hidden hazards checked
              description: |-
                ## Purpose
                Before you drill, sand or pull anything out, find out how old your home is. Older buildings can contain asbestos in boards, tiles, textured coatings and pipe wrapping, and old paint can contain lead. Both are mainly a danger when they are disturbed, which is exactly what repairs do.

                ## Milestones
                1. The rough age of the building and of any major work found.
                2. Official advice on asbestos and lead paint read for your country.
                3. Suspect materials listed and left alone.
                4. A qualified tester or your landlord asked about anything you need to disturb.

                ## Notes
                Never sand, scrape, drill or break something you suspect. If you already have, stop, keep people out of the room and ask your health and safety body or a specialist what to do.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "You know the age of the building, have read the official advice, and have a list of materials that must not be disturbed until tested."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find out when your home was built or last renovated"
                - "Read your health and safety body's advice on asbestos and lead paint"
                - "List any old boards, tiles, textured ceilings or flaking paint"
                - "Ask your landlord or a qualified tester about anything on the list"
            - name: Safety kit and safe habits before any tool
              description: |-
                ## Purpose
                Eyes, lungs and ladders are where small jobs go wrong. Goggles, gloves, a dust mask that suits the job and a steady ladder cost little compared with an injury. The habits cost nothing: power off, sleeves up, floor clear, and someone who knows what you are doing.

                ## Milestones
                1. Eye protection, gloves and a suitable mask ready with the tools.
                2. The ladder checked for cracks, loose feet and wobbles.
                3. A one-line start routine written and stuck inside the toolbox.
                4. A first aid kit in reach, with nothing out of date.

                ## Notes
                Do not work at height alone, when tired or after drinking. Read the tool's own instructions first, and hand the job over if you feel unsure.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Eye protection, gloves, a mask and a written start routine sit in the toolbox, and the ladder has been checked."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write your start routine: power off, eyes covered, floor clear, someone told"
                - "Check the ladder's feet, steps and joints"
                - "Look up which kind of mask suits dust from sanding or drilling"
                - "Check the dates in your first aid kit"
            - name: First small toolkit, borrowed or bought slowly
              description: |-
                ## Purpose
                You do not need a wall of tools. A hammer, screwdrivers, pliers, an adjustable spanner, a tape measure, a level and a utility knife cover most small repairs. Borrow what you will use once, and buy the rest one job at a time, second-hand if you can.

                ## Milestones
                1. A list of seven or eight basic tools compared with what you own.
                2. A tool library, neighbour or friend found for the rarely used ones.
                3. Each new tool bought for a real job, not just in case.
                4. Borrowed tools returned clean and on the day you promised.

                ## Notes
                Check second-hand power tools carefully. Do not use one with a damaged cable, plug or guard.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "You own or can borrow every tool that the first five jobs on your repair list need."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Compare your toolbox with a basic list and mark the gaps"
                - "Search for a tool library or lending group near you"
                - "Ask a neighbour what they would be happy to lend"
                - "Buy or borrow the one tool your next job needs"
            - name: Dripping tap mended
              description: |-
                ## Purpose
                That drip wastes water, marks the sink and is louder at night. In many taps the cause is one small worn part, a washer or a cartridge, and changing it is a classic first repair. If you rent, tell the landlord first, because it is often theirs to fix.

                ## Milestones
                1. The type of tap worked out and its maker's guide found.
                2. The water turned off and the tap run until empty.
                3. The worn part matched at a shop by taking the old one along.
                4. The tap back together, tested, and dry an hour later.

                ## Notes
                Put the plug in before you start, so small parts cannot vanish down the drain. If a fitting will not move with gentle force, stop and call a plumber.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The tap has not dripped for a full week, and you know which part it needed."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find out whether your tap uses washers or a cartridge"
                - "Turn off the water and open the tap to empty it"
                - "Photograph each part as you take it out"
                - "Take the old part to a shop and match it"
            - name: Toilet that keeps running put right
              description: |-
                ## Purpose
                A toilet that never quite stops filling can waste a surprising amount of water without anyone noticing. The cause is usually one of three parts inside the tank: the seal at the bottom, the float or the filling valve. You can see all three by lifting the lid.

                ## Milestones
                1. The lid put somewhere safe and the parts looked at while it flushes.
                2. A few drops of food colouring in the tank used to test the seal.
                3. The faulty part adjusted, cleaned or replaced.
                4. The tank filling and then silent.

                ## Notes
                If colour shows in the bowl before anyone flushes, the seal is leaking. If your toilet has a sealed or hidden tank, follow the maker's guide or call a plumber.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The tank fills, stops, and passes the colour test after fifteen minutes."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Lift the lid and watch what happens during one flush"
                - "Put a few drops of food colouring in the tank and wait"
                - "Adjust the float so the water stops below the overflow"
                - "Turn off the water before you change any part"
            - name: Blocked toilet or sink cleared safely
              description: |-
                ## Purpose
                Blockages always pick a bad moment, so read this before you need it. A plunger, patience and gloves solve most of them. Knowing when to stop matters just as much, because pushing on can flood the room.

                ## Milestones
                1. A plunger that seals well kept in the home.
                2. The method read and tried once in a clear sink.
                3. A stop rule written: no second flush, no mixing of cleaners.
                4. The number to call for a blocked main drain saved.

                ## Notes
                Never use a plunger once a chemical cleaner has gone in, because it can splash into your eyes. If waste comes up in the bath or shower, or more than one drain is blocked, stop using water and call your landlord or a drain professional. Wash your hands and clean the area well afterwards.
              priority: medium
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "There is a plunger in the home, two people know how to use it, and the stop rule is written down."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Check whether you have a plunger that fits the drain"
                - "Read or watch one guide to using it"
                - "Practise in a sink with a little water"
                - "Save a number for blocked drains in your phone"
            - name: Leak under the sink traced and stopped
              description: |-
                ## Purpose
                Damp cupboards under sinks rot quietly for months. The drip is often a loose nut or a tired washer on the waste pipe, which you can tighten by hand. The skill is in finding exactly where it starts, so dry everything first and watch.

                ## Milestones
                1. The cupboard emptied and every joint wiped dry.
                2. Dry tissue held to each joint while the tap runs, to show the drip.
                3. The loose joint tightened by hand, or its washer replaced.
                4. The cupboard still dry a week later.

                ## Notes
                Keep a bucket under the pipe, and turn the water off before you undo anything. Call a plumber if the leak is on a supply pipe, if metal is corroded or if water is near electrics.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The joint that leaked is known and fixed, and the cupboard floor has stayed dry for a week."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Empty the cupboard under the sink and feel for damp"
                - "Dry every joint and run the tap to find the drip"
                - "Tighten the loose nut gently by hand"
                - "Leave a sheet of dry paper underneath and check it tomorrow"
            - name: Worn silicone round a bath or sink renewed
              description: |-
                ## Purpose
                Black, peeling sealant is not just ugly. It lets water run behind the bath or sink, where it can rot walls and floors. Renewing it is slow, tidy work: most of the time goes on removing the old strip and letting everything dry.

                ## Milestones
                1. All the old sealant cut and scraped away.
                2. The gap cleaned and completely dry.
                3. One smooth bead of bathroom sealant applied and shaped.
                4. The bath or sink left unused for as long as the tube says.

                ## Notes
                Many guides suggest filling a plastic bath with water before you seal it, so the gap does not open later. Open a window and follow the label on the tube.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The new seal is smooth and unbroken, and no water gets behind it when the shower or tap runs."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Look for gaps, lifting edges and black spots along the seal"
                - "Remove the old sealant with a plastic scraper"
                - "Mask both sides with tape before you apply the new bead"
                - "Check the seal for gaps and black spots @recurring(yearly)"
            - name: Shower head cleaned of limescale
              description: |-
                ## Purpose
                If your shower sprays sideways or dribbles, hard water has probably blocked the holes. Soaking the head in white vinegar and brushing it out can bring it back without a new part. It is a good first job if you are nervous of tools.

                ## Milestones
                1. The shower head unscrewed, or wrapped in a bag of vinegar where it hangs.
                2. Scale brushed out of every hole.
                3. Head and hose rinsed well and refitted.
                4. An even spray with no leak at the joint.

                ## Notes
                Vinegar can mark some finishes, so check the maker's advice first. Never mix vinegar, or any acid, with bleach, because it gives off a dangerous gas.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The shower sprays evenly from every hole, with no drip where the head joins the hose."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Check the maker's cleaning advice for your shower head"
                - "Soak the head in white vinegar and water for the time advised"
                - "Brush the holes with an old toothbrush and rinse"
                - "Clean the shower head again @recurring(quarterly)"
            - name: Ceiling water stain traced to its source
              description: |-
                ## Purpose
                Painting over a brown ring hides a problem that is still wet. Before you touch the paint, find out where the water comes from: a bath above, a pipe, the roof or a neighbour. A pencil line and a few dates often give the answer.

                ## Milestones
                1. The edge of the stain marked in pencil, with the date.
                2. What sits above it worked out, with neighbours asked if needed.
                3. Its growth compared with rain, baths and washing days.
                4. The cause fixed, and the ceiling dry, before any painting.

                ## Notes
                If the ceiling sags, or water is near a light, keep out from under it and call for help. Turn off that circuit at the fuse box if you can do so safely. Tell your landlord or insurer early.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "The cause of the stain is known and fixed, and the pencil line has not been crossed for a month."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Draw round the stain in pencil and write the date beside it"
                - "Find out what is directly above the mark"
                - "Look at the line after rain and after each bath or shower for two weeks"
                - "Report it to your landlord, neighbour or insurer with photos"
            - name: Sticking door and stubborn latch eased
              description: |-
                ## Purpose
                Doors stick because hinges loosen, houses move and wood swells in damp weather. Most are cured with a screwdriver, a pencil and a little sandpaper, not a new door. Find the exact place it rubs before you take anything off.

                ## Milestones
                1. Hinge screws tightened and the door tried again.
                2. The rubbing spot marked with pencil or chalk.
                3. That spot sanded a little at a time, then sealed or painted.
                4. The latch lined up with its plate so the door clicks shut.

                ## Notes
                Wait for dry weather if the door only sticks in a wet season. In an older home, do not sand a painted door or frame until you know the paint is free of lead. Never cut, plane or change a fire door or the front door of a flat. Ask the building manager.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The door closes with one hand, clicks shut and does not touch the frame."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Tighten every hinge screw and test the door"
                - "Rub chalk on the edge and close the door to see where it touches"
                - "Rule out lead paint on an old door, then sand the marked spot lightly and test again"
                - "Adjust the latch plate if the door still will not click"
            - name: Cupboard doors lined up and closing
              description: |-
                ## Purpose
                Crooked cupboard doors make a kitchen look tired and bang at night. Most modern cupboard hinges have two or three small screws that move the door sideways, up or in. A quarter turn at a time is enough to bring them back into line.

                ## Milestones
                1. The crooked doors found and the screws on their hinges identified.
                2. Each door moved a quarter turn at a time until the gaps are even.
                3. Loose hinge plates tightened back to the cupboard.
                4. Every door closing without a push.

                ## Notes
                Take a photo before you turn anything, so you can go back. Support a heavy door while you loosen its hinges.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "All the cupboard doors sit level, with even gaps, and close without rubbing."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Open one crooked door and photograph its hinges"
                - "Find out what each hinge screw does by turning it a quarter turn"
                - "Work along the row until the gaps match"
                - "Stick a felt pad on any door that bangs"
            - name: Draughty gaps round doors and windows sealed
              description: |-
                ## Purpose
                Cold air round a door or window makes a room uncomfortable however high the heating is. Strips, brushes and a rolled towel are cheap ways to stop it, and many can be removed when you leave. Choose a windy day, because gaps are easy to feel then.

                ## Milestones
                1. The draughtiest doors and windows found by hand or with a strip of tissue.
                2. The gap measured so the right strip is chosen.
                3. Strips fitted so the door or window still closes properly.
                4. Vents and airflow for heaters left completely open.

                ## Notes
                Never block air vents, or the air supply to a gas, oil or solid fuel appliance. That can cause carbon monoxide poisoning. Ask a qualified heating engineer if you are not sure what a vent is for.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The two draughtiest gaps are sealed, every vent is still clear, and the doors and windows still close."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Hold a strip of tissue by each window and door on a windy day"
                - "Measure the two worst gaps"
                - "Lay a rolled towel along the bottom of the worst door tonight"
                - "Check the draught strips before the cold season @recurring(yearly)"
            - name: Nail holes and small cracks filled
              description: |-
                ## Purpose
                Small holes and hairline cracks are the friendliest place to learn wall repairs. The steps are the same for bigger jobs: clean, fill, dry, sand, paint. Start behind a door or a sofa, where your first attempt can stay private.

                ## Milestones
                1. Loose bits brushed out of each hole.
                2. Filler pressed in, left slightly proud, and dry all the way through.
                3. Sanded flat with a mask on and the dust wiped away.
                4. Touched up so it cannot be seen from an arm's length away.

                ## Notes
                Do not sand paint in an older home until you know it is free of lead. In a rented home, ask how the landlord wants marks dealt with.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Five holes are filled, smooth and painted, and a friend cannot find them."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Pick five small holes, starting with one nobody sees"
                - "Brush out loose plaster and press in the filler"
                - "Wait for the time on the packet, then sand flat"
                - "Paint over the patch once the dust is gone"
            - name: Hole in plasterboard patched
              description: |-
                ## Purpose
                Door handles and moved sofas can leave holes that filler alone will not hold. Plasterboard, also called drywall, can be patched with a mesh kit or a cut piece of board and some patience. The trick is thin layers and long drying times.

                ## Milestones
                1. The space behind the hole checked for pipes and cables.
                2. Ragged edges trimmed and a patch fixed over or into the hole.
                3. Two or three thin layers of filler applied, each one dry before the next.
                4. The patch sanded, primed and painted.

                ## Notes
                Walls and ceilings between flats may be fire barriers and need the right materials, so ask the building manager. If you see cables or damp inside the hole, stop and get advice. In an older home, rule out asbestos and lead paint before you cut or sand, and wear a mask for the dust.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The wall is flat to the touch across the patch, and the repair is painted."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Shine a torch into the hole and look for pipes or cables"
                - "Measure the hole and choose a mesh patch or a piece of board"
                - "Put on the first thin layer and leave it to dry"
                - "Sand, prime and paint once the last layer is dry"
            - name: Paint touch-up that does not show
              description: |-
                ## Purpose
                Touch-ups go wrong because the colour has faded or the finish is different. The fix is to match both, use very little paint and know when to repaint the whole wall. A record of every colour in your home will save you the guessing next time.

                ## Milestones
                1. The paint name, finish and room written in one list.
                2. Old tins checked, stirred and tested on a hidden patch.
                3. Marks cleaned first, because many are only dirt.
                4. Touch-ups thin and feathered at the edges.

                ## Notes
                If the patch still shows, repaint that wall from corner to corner. Ask your landlord which paint they used before you guess.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every room's paint name and finish is written in one list, and one wall has a touch-up that cannot be seen in daylight."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Wash the marks with a soft damp cloth before you reach for paint"
                - "Photograph the label on every paint tin you have"
                - "Test a dab behind a door and let it dry overnight"
                - "Write the room, colour and finish in one list"
            - name: Cracked tile taken out and replaced
              description: |-
                ## Purpose
                One cracked tile can let water into the wall behind it. Replacing it is careful work, not heavy work, and one spare tile is enough. If you have no spare, look inside cupboards and under the bath, where leftovers are often stored.

                ## Milestones
                1. A matching tile found, or a contrasting one chosen on purpose.
                2. The grout round the tile removed first.
                3. The broken tile taken out from the middle, with goggles and gloves on.
                4. The new tile level with its neighbours, set and grouted.

                ## Notes
                Old floor tiles, their glue and the boards behind old wall tiles can contain asbestos, so check before you break anything. If the wall behind is soft or wet, stop, because the leak has to be found first.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The new tile sits level with the ones around it, the grout is sealed and the wall behind was dry."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Tap the tiles near the crack and listen for hollow ones"
                - "Search the home for spare tiles"
                - "Clear the grout round the broken tile before you lift it"
                - "Let the adhesive set for the time on the packet before you grout"
            - name: Tired grout cleaned and renewed
              description: |-
                ## Purpose
                Grey, crumbling lines between tiles make a clean bathroom look dirty. Often a mild cleaner and an old toothbrush are enough. Where the grout is loose or missing, scraping it out and refilling keeps water from getting behind the tiles.

                ## Milestones
                1. Grout cleaned first, so you can see what is really damaged.
                2. Loose grout raked out to an even depth.
                3. New grout pressed in, wiped and left to cure.
                4. Tiles that move or sound hollow noted for a proper look.

                ## Notes
                Open a window and use one cleaning product at a time. Movement or damp behind the tiles needs a professional before you regrout.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The grout lines are full and clean in one area, and no tile there moves or sounds hollow."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Scrub one small patch with a mild cleaner and a toothbrush"
                - "Press each tile gently to see whether it moves"
                - "Rake out the loose grout by hand"
                - "Wipe off the haze before the new grout hardens"
            - name: Shelf or mirror hung safely
              description: |-
                ## Purpose
                Things fall off walls because the fixing was wrong for the wall or the weight, not because of bad luck. Finding out what your wall is made of, and what runs inside it, is most of the job. After that it is a level, a pencil and the right plug.

                ## Milestones
                1. The weight of the item and the type of wall known.
                2. Pipes and cables checked for before drilling.
                3. Fixings chosen that are rated for the weight and the wall.
                4. The shelf or mirror level, firm, and tested by hand before anything goes on it.

                ## Notes
                Never drill directly above, below or beside a socket or switch, because cables often run there. Do not hang heavy things over a bed or a cot. If you rent, ask before you drill.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The shelf or mirror is level, does not move when pulled firmly by hand, and is held by fixings rated for its weight."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Weigh the item and knock on the wall to hear if it is solid or hollow"
                - "Borrow a pipe and cable detector and check the area"
                - "Mark the holes with a pencil and a level"
                - "Load the shelf a little at a time and look again after a day"
            - name: Wobbly chair or table made steady
              description: |-
                ## Purpose
                Any chair that rocks is a fall waiting to happen, above all for children and older people. Most wobbles come from a loose bolt or a dried-out glue joint. Both can be mended with simple tools and an evening for the glue to set.

                ## Milestones
                1. The loose joint found by gently rocking each leg.
                2. Bolts tightened, or the old glue scraped off clean wood.
                3. The joint reglued and held tight until it is fully dry.
                4. The chair tested with weight before anyone sits on it.

                ## Notes
                Do not stand on a mended chair. If the wood itself is split near a joint, the piece may need a furniture repairer.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The chair or table stands still on a flat floor and holds a person's weight without creaking."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Turn the piece upside down and test every joint"
                - "Tighten each bolt or screw you can find"
                - "Scrape old glue from the loose joint before adding new"
                - "Hold the joint with a strap or clamp overnight"
            - name: One repair finished every month
              description: |-
                ## Purpose
                Long repair lists can make a home feel like a failure. One finished repair a month, however small, is twelve a year, and it is a pace most busy people can keep. The rule is finished: tools away, dust gone, item crossed off.

                ## Milestones
                1. A fixed day each month for the repair.
                2. The next job chosen, with its parts, before that day comes.
                3. The job done, cleaned up and crossed off.
                4. Six months in a row with something finished.

                ## Notes
                If the month is too full, pick a five-minute job. Keeping the habit matters more than the size of the repair.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "One repair has been finished in each of the last six months, and each is crossed off the list."
                cadence: rolling
              tasks:
                - "Choose the job and buy or borrow what it needs"
                - "Finish one job from the repair list and put the tools away @recurring(monthly:14)"
                - "Tell someone at home what you fixed"
            - name: Monthly look for leaks, damp and slow drains
              description: |-
                ## Purpose
                Water does more damage to homes than almost anything else, and it usually starts small. Ten minutes a month with a torch, under sinks, behind the toilet and in the corners, catches it while it is still a cheap repair. Do it on the same date so it becomes routine.

                ## Milestones
                1. A short route written: sinks, toilet, bath, washing machine, windows, ceilings.
                2. Each place looked at and touched for damp.
                3. Anything new photographed and added to the repair list.
                4. Six monthly checks done, each with a date and a note.

                ## Notes
                Start from the **Operational checklist** template so each check leaves a record. If you rent, report damp in writing as soon as you find it.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Six monthly checks are recorded with dates, and every damp spot found was acted on."
                cadence: rolling
              tasks:
                - "Write your ten-minute route from room to room"
                - "Check under sinks, round the toilet and in corners with a torch @recurring(monthly:4)"
                - "Add anything new to the repair list with a photo"
            - name: Repair log with dates, parts and photos
              description: |-
                ## Purpose
                When the tap drips again in three years, you will want to know which washer fitted. A simple log of what was fixed, when, with what and by whom saves money on the next repair. It is also useful proof for a landlord, a buyer or an insurer.

                ## Milestones
                1. A log with columns for date, room, problem, fix, parts and cost.
                2. Past repairs you remember added.
                3. Photos before and after each job kept with the log.
                4. Receipts and instruction leaflets stored together.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "The log shows every repair from the last six months, with the parts used and a photo."
                cadence: rolling
              tasks:
                - "Create a log with date, room, problem, fix, parts and cost"
                - "Add the last three repairs you can remember"
                - "Record this month's repairs and file the receipts @recurring(monthly:28)"
            - name: Small repairs fund topped up monthly
              description: |-
                ## Purpose
                Something will break this year, and it rarely waits for a good month. Putting a small fixed amount aside, even the price of a snack, means a broken lock is a nuisance and not a crisis. It suits renters too, for bulbs, blinds and moving-out fixes.

                ## Milestones
                1. An amount chosen that you will not miss.
                2. A separate pot, jar or account for it.
                3. Three months of payments made without dipping in.
                4. A rule written for what counts as a repair.

                ## Notes
                Start from the **Savings goal** template. If money is very tight, start with coins, or skip a month without guilt.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The repairs fund has been topped up three months in a row and is used only for repairs."
                cadence: rolling
              tasks:
                - "Choose an amount small enough to keep up"
                - "Set up a separate jar, pot or account"
                - "Put this month's amount into the repairs fund @recurring(monthly:25)"
            - name: Toolkit tidy and refill each quarter
              description: |-
                ## Purpose
                Repairs stall over tiny things: no filler left, a dead drill battery, a blunt blade. Four times a year, empty the box, wipe the tools and replace what ran out. It takes twenty minutes and makes the next job start on time.

                ## Milestones
                1. Tools wiped, dried and back in one place.
                2. Dried-up filler, glue and sealant thrown out.
                3. Batteries charged and blades changed.
                4. Borrowed tools returned to their owners.

                ## Notes
                Keep a slip of paper inside the lid and write down whatever runs out as it happens.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The toolkit has been emptied, cleaned and restocked in each of the last two quarters."
                cadence: rolling
              tasks:
                - "Empty the box and wipe every tool"
                - "Tidy the toolkit and replace what has run out @recurring(quarterly)"
                - "Return anything you borrowed"
            - name: Drilling into different kinds of wall
              description: |-
                ## Purpose
                Brick, concrete, plasterboard, tile and old lath and plaster each need a different approach. Learning to tell them apart, and which plug or anchor suits each, is the skill behind most hanging jobs. Practise on a scrap board or a hidden corner first.

                ## Milestones
                1. Your walls identified room by room by knocking, looking and testing.
                2. The right drill bit and fixing known for each type.
                3. Three practice holes made with eyes protected, a mask on and the dust caught.
                4. A note kept of what worked on each wall.

                ## Notes
                Check for pipes, cables and possible asbestos before every hole. Borrow a detector if you do not own one, and stop if the drill suddenly drops or meets metal.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can name the wall type in each room and the fixing it needs, and you have made three clean practice holes."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Knock on the walls of each room and note solid or hollow"
                - "Read a guide to fixings for the walls you have"
                - "Practise drilling into a scrap of wood or board"
                - "Label a small box with the fixings that suit your walls"
            - name: Choosing the right glue, filler or sealant
              description: |-
                ## Purpose
                Shop shelves hold dozens of tubes that look the same and do very different jobs. Glue holds, filler fills, sealant bends and keeps water out. Knowing four or five basic types stops you filling a moving gap with something that will crack by next month.

                ## Milestones
                1. The difference between glue, filler, caulk and sealant written in your own words.
                2. Four questions ready: wet or dry, moving or still, inside or outside, painted or not.
                3. One product matched to three jobs on your list.
                4. Drying time and airflow checked on each label.

                ## Notes
                Many of these products give off fumes. Open a window, wear gloves and keep them away from children, following the label each time.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Three jobs on your list each have the right type of product written beside them, with a reason."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read the labels on the tubes you already own"
                - "Write one line on what each type is for"
                - "Match a product to three jobs on your repair list"
                - "Ask at a hardware shop whether your choices make sense"
            - name: Judging a repair video before you copy it
              description: |-
                ## Purpose
                Online videos have taught many people to fix things, and led some of them into trouble. The good ones turn off the water or power first, name the parts and say when to stop. A few checks before you pick up a tool save you from someone else's mistake.

                ## Milestones
                1. Two different videos or guides watched for the same job.
                2. Steps they disagree on noted.
                3. The maker's own instructions read, and trusted over both.
                4. A stop point chosen where you would call someone.

                ## Notes
                Rules, plugs, pipes and voltages differ between countries. Advice from somewhere else may be unsafe or not allowed where you live.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One planned repair has two guides compared, the maker's instructions read and a stop point written down."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Pick the next job on your list and find two guides to it"
                - "Note any step where the guides disagree"
                - "Find the maker's instructions for the part or product"
                - "Write down the point at which you would stop and call someone"
            - name: Workshop or repair cafe visit
              description: |-
                ## Purpose
                Hands learn faster next to someone who knows. Many places have repair cafes, community workshops, hardware shop demonstrations or evening classes, and some are free. Bring one broken thing and leave with a skill as well as a fix.

                ## Milestones
                1. Three local options found, with dates and costs.
                2. One visit booked, with something small to mend.
                3. One skill learned well enough to repeat at home.
                4. A person met whom you could ask next time.

                ## Notes
                Ask ahead about access, tools provided and whether children can come.
              priority: low
              deadlineOffsetDays: 90
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "You have been to one workshop, class or repair cafe and have since repeated what you learned at home."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Search for a repair cafe, community workshop or evening class near you"
                - "Ask what to bring and whether you need to book"
                - "Choose one small broken thing to take along"
                - "Repeat the skill at home within a week"
            - name: Repair weekend with a short list
              description: |-
                ## Purpose
                Some jobs need a run of hours, for drying, sanding and painting. One planned weekend, with three jobs at most and everything bought beforehand, gets more done than a month of evenings. Invite help and plan the food, so it feels like an event and not a punishment.

                ## Milestones
                1. Three jobs chosen that suit the time, weather and people you have.
                2. All parts, tools and dust sheets ready the evening before.
                3. Drying and curing times written into the plan.
                4. Everything cleared away by the last evening.

                ## Notes
                Leave at least one thing working at all times. Do not take the only toilet or tap apart late in the day when shops are shut.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Three planned jobs were finished in one weekend, and the home was back to normal by the last evening."
                cadence: one-shot
                effort_hours_estimate: "10"
              tasks:
                - "Pick three jobs and one date"
                - "List every part, tool and dust sheet you will need"
                - "Ask one person to join you for half a day"
                - "Buy or borrow everything two days before"
            - name: Repair swap with friends
              description: |-
                ## Purpose
                Everyone is good at something: one person can hang a shelf, another can sew a cushion or sort out a phone. A swap afternoon at each home in turn gets jobs done for the cost of lunch. It suits people who live alone, or who find a drill more frightening than a sewing machine.

                ## Milestones
                1. Two to five people invited, each with one job and one skill.
                2. A date and a first home agreed.
                3. Jobs kept small and safe, with nobody touching gas or wiring.
                4. A second date set before everyone leaves.

                ## Notes
                Say clearly what happens if something breaks by accident. Friends are worth more than shelves.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "At least two homes have had a swap session, and everyone who came had one job done."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Ask two friends what they are good at and what they need fixed"
                - "Match skills to jobs and choose the first home"
                - "Collect the parts for each job before the day"
                - "Agree the next date over lunch"
            - name: Fixes you can undo before you move out
              description: |-
                ## Purpose
                Renting should not mean living with a room you cannot use. Removable hooks, tension rods, furniture that stands on its own and draught strips change a lot without leaving a mark. Keep the original parts, and you can put everything back in an afternoon.

                ## Milestones
                1. Photos taken of every wall and fitting before you change it.
                2. Only fixes chosen that come off cleanly or have written permission.
                3. Original handles, blinds and shower heads kept in one labelled box.
                4. A short list of what to reverse before you leave.

                ## Notes
                Test sticky hooks on a hidden patch first, because they can lift paint. Smoke alarms, locks and anything wired in are for the landlord.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Everything you have changed can be put back using one labelled box and one written list."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Photograph the walls and fittings as they are today"
                - "Choose one annoyance that a removable fix would solve"
                - "Put original parts in a labelled box as you swap them"
                - "List each change you will need to reverse"
                - "Check that hooks and strips still hold and are not lifting paint @recurring(quarterly)"
            - name: Damage in a rented home put right
              description: |-
                ## Purpose
                Knocked holes, snapped handles and marks on the wall feel worse the longer you hide them. Small damage is often cheap to mend well, and telling the landlord early usually goes better than a surprise on the last day. Agree who fixes what, then do a repair you would be happy to show.

                ## Milestones
                1. The damage photographed, with the date and how it happened.
                2. The landlord or letting agent told in writing, with an offer to fix it.
                3. Their answer on materials, colour or their own contractor saved.
                4. The repair finished, photographed and accepted.

                ## Notes
                Wait for a yes in writing before you fill, paint or replace anything. If you disagree about the cost, a local housing advice service can explain your rights.
              priority: medium
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "The damage is mended to a standard the landlord has accepted in writing, with before and after photos saved."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Photograph the damage today and note how it happened"
                - "Ask the AI agent to draft a short, honest message to your landlord"
                - "Agree in writing who does the repair and which materials to use"
                - "Practise the fix on a hidden spot or a scrap piece first"
            - name: First year repairs in a home you own
              description: |-
                ## Purpose
                The day you get the keys, every drip becomes yours. In the first year, resist the pretty jobs and learn how the building behaves through each season. Put water, safety and heat first, and most of the rest can wait until you know the place.

                ## Milestones
                1. Survey, warranties and manuals read, with every repair they mention listed.
                2. Leaks, loose steps and failing locks dealt with first.
                3. One season's worth of notes on damp, draughts and drains.
                4. A rough three-year order for the bigger jobs.

                ## Notes
                Have someone qualified look at the electrics and heating early if the paperwork is missing or old.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "The urgent faults are fixed, and a three-year list of bigger jobs exists, ordered by water, safety and heat."
                cadence: cyclic
              tasks:
                - "Pull every repair out of your survey and add it to the list"
                - "Mark each job water, safety, heat or looks"
                - "Fix or book one thing that lets water in @recurring(monthly:11)"
                - "Write a note about each season's damp and draughts"
            - name: Repairs when grip, back or sight is limited
              description: |-
                ## Purpose
                Arthritis, pain, low vision or a wheelchair change how you work, not whether you can. Longer handles, padded grips, a stool, bright light and doing half a job at a time make many repairs possible. The rest can go to someone else without any shame.

                ## Milestones
                1. Three jobs chosen that you can reach and do sitting down.
                2. Tools with good grip or extra length borrowed or bought.
                3. A clear, well-lit work spot set up at the right height.
                4. One person or service lined up for lifting, ladders and tight spaces.

                ## Notes
                Ask an occupational therapist which tools and positions suit you. Stop if pain builds, and leave ladders to someone steady on them.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Three repairs have been done safely in a way that suits your body, and there is a named person for the jobs that do not."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Mark the jobs on your list you could do sitting at a table"
                - "Try a tool with a thicker or longer handle before you buy it"
                - "Set up a lamp, a stool and a tray for small parts"
                - "Ask one person to be your ladder and lifting helper"
            - name: Three repairs taught to a teenager
              description: |-
                ## Purpose
                Young people leave home knowing how to reset a password but not a tripped switch. Teaching three small repairs, slowly and with their hands on the tools, gives them something useful for life. It works for a parent, an aunt, a carer or a youth leader.

                ## Milestones
                1. Three safe jobs chosen together from the repair list.
                2. The shut-offs for water and power shown first.
                3. Each job done once by you and once by them, with you watching.
                4. Something in the home that they mended on their own.

                ## Notes
                Match the job to the person, with goggles on and no power tools until you both agree. Leave mains electricity and gas out of it.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "The young person has done three repairs with their own hands and can show someone else where the water turns off."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Ask which broken thing they would most like to fix"
                - "Show them the water shut-off and the fuse box"
                - "Let them hold the tool while you explain"
                - "Do one small repair together @recurring(monthly:18)"
            - name: Small job done for an older neighbour
              description: |-
                ## Purpose
                A stuck window, a dead bulb or a loose step can make a home unsafe for someone who cannot reach it. If you have a free hour and a screwdriver, a small repair is a real kindness. Keep it simple, do it with them there, and stay inside what you know.

                ## Milestones
                1. One neighbour or relative asked what bothers them most.
                2. The job agreed beforehand, including who pays for parts.
                3. The repair done while they are at home, and shown to them.
                4. Anything beyond you passed to a professional or a local handyperson service.

                ## Notes
                Let them stay in charge. Do not take keys or cash, and suggest they tell a friend or relative you are coming.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "One small repair is finished for someone who asked for it, and they have checked it works."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Offer one hour of help to someone nearby"
                - "Agree what the job is and who buys the parts"
                - "Do the repair while they are there and test it together"
                - "Ask whether anything else small needs doing @recurring(quarterly)"
            - name: Calling in a professional with clear notes
              description: |-
                ## Purpose
                When a job is beyond you, good notes make the visit shorter and usually cheaper. Say what happens, when it started and what you have already tried, and send photos before they come. Ask to watch, because you may learn enough to spot it earlier next time.

                ## Milestones
                1. The problem written in a few plain lines, with photos or a video.
                2. Where the shut-offs are, and how to park and get in, sent ahead.
                3. Two or three people asked for a price in writing.
                4. What was done, and what to look out for, added to your log.

                ## Notes
                Ask whether they are registered or licensed for gas, electrical or structural work, and check it with the official register if there is one.
              priority: medium
              frontmatter:
                mode: research
                output_kind: deliverable
                success_criteria: "The job is done by someone whose registration you checked where it applies, and the repair is written in your log."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write what happens, when it began and what you have tried"
                - "Film the fault if it comes and goes"
                - "Ask two people for a written price"
                - "Ask them what would stop it happening again"
            - name: First small tiling job
              description: |-
                ## Purpose
                A strip of tiles behind a sink is a good size for a first try. The planning takes longer than the sticking: where the cuts fall, how the edges finish, how the lines meet the taps. A dry run on the floor shows every problem while it is still free to fix.

                ## Milestones
                1. The wall flat, clean, dry and able to take the weight.
                2. The full layout laid out dry, with the cuts at the least visible edge.
                3. Tiles set level with even gaps, then left to dry.
                4. Grout and sealant finished, with no water getting behind.

                ## Notes
                Wear goggles and a dust mask when you cut. Moving a socket or switch is a job for an electrician, and walls inside a shower need proper waterproofing first.
              priority: low
              frontmatter:
                mode: learning
                output_kind: deliverable
                success_criteria: "One small tiled area is level, grouted and sealed, and stays dry behind after a month of use."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "Measure the area and count the tiles, with a few spare"
                - "Lay the tiles out dry on the floor and plan the cuts"
                - "Practise cutting on two spare tiles"
                - "Seal the bottom edge once the grout has cured"
            - name: Patch of plaster repaired by hand
              description: |-
                ## Purpose
                Crumbling plaster in one spot does not always mean a new wall. A patch the size of a dinner plate is a fair test for a patient beginner. Find out why it failed first, because plaster that falls off is often telling you about damp.

                ## Milestones
                1. The cause found, and the wall dry.
                2. Loose plaster removed back to a firm edge.
                3. The patch built up in thin layers with a suitable product.
                4. The surface smooth, fully dry, primed and painted.

                ## Notes
                Older homes may have lime plaster, which needs a matching material, and some old coatings contain asbestos. Ask before you scrape. Hire a plasterer for a whole wall or ceiling.
              priority: low
              frontmatter:
                mode: learning
                output_kind: deliverable
                success_criteria: "The patch is firm, flat and painted, and shows no damp or cracks after a month."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Tap round the damage to find where the plaster is still firm"
                - "Look for a leak or damp on both sides of the wall"
                - "Read the packet for the product that suits your wall"
                - "Practise smoothing filler on a scrap board"
            - name: Wall crack watched over six months
              description: |-
                ## Purpose
                Most small cracks are only a building drying out or settling. A few are a warning. Marking the ends and taking the same photo each month shows whether a crack is moving, which is the first thing a surveyor or engineer will ask.

                ## Milestones
                1. The ends of the crack marked in pencil, with the date.
                2. A photo taken each month from the same spot with a ruler in it.
                3. Doors, windows and floors nearby checked for changes.
                4. A decision made at six months: fill it, keep watching or get advice.

                ## Notes
                Do not wait if the crack is wide enough to take the edge of a coin, runs right through the wall, or nearby doors and windows start to stick. Ask a structural engineer or surveyor, or tell your landlord.
              priority: medium
              deadlineOffsetDays: 210
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Six dated photos show whether the crack has moved, and the next step is decided."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Mark both ends of the crack in pencil and add the date"
                - "Photograph the crack beside a ruler from the same spot @recurring(monthly:9)"
                - "Check whether nearby doors and windows still close"
                - "Write down what a surveyor or engineer tells you, if you call one"
---

# DIY Home Repairs

This area is for anyone who lives with a dripping tap, a sticking door or a cracked tile and would like to put it right. It begins with free jobs: a repair list, the shut-offs, and what you may and may not touch. Then it works through leaks, doors, walls and tiles, adds steady routines and skills, and ends with plaster, tiling and cracks to watch.

What repeats is one finished repair a month, a short look for leaks, a small repairs fund and a quarterly toolkit tidy. The Operational checklist and Savings goal templates pair with it. Gas, most electrical work and anything structural belong to a qualified person, and tenants should ask the landlord first. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
