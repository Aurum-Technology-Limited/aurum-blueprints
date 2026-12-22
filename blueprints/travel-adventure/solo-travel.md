---
id: travel-adventure.solo-travel
name: Solo Travel
description: "Travel alone with confidence: small practice trips, stays that suit one person, a check-in plan with someone at home, safe arrivals, and easy ways to meet people or enjoy your own company."
category: personal
version: 1.0.0
tags: [travel-adventure, solo-travel, everyone, solo-traveller, travelling-alone, personal-safety, first-solo-trip, meeting-people]
author: Aurum Technology
starter_structure:
  templates:
    - operational-checklist
    - person
    - trip
  pillars:
    - name: Travel & Adventure
      emoji: "✈️"
      description: "Going places: trip planning and bookings, long journeys and short breaks, travel documents and money, expeditions and once-in-a-lifetime trips, and the memories kept afterwards."
      pillarFrontmatter:
        review_cadence: quarterly
      areas:
        - name: Solo Travel
          description: "Travelling alone with confidence, covering destination choice, safety, meeting people, accommodation and check-in plans with someone at home."
          projects:
            - name: What you want from a trip alone
              description: |-
                ## Purpose
                Some people go alone for quiet, some to meet others, and some because nobody else is free that week. Knowing which one is true for you decides the place, the bed and the pace. Write it down in a few lines before you read anyone's list of best places for solo travellers.

                ## Milestones
                1. One sentence written on why you want to go alone.
                2. Three things you want more of on the trip and three you want less of.
                3. Your comfort level marked for crowds, quiet, heat, cold and long days.
                4. One kind of trip named as the best fit, such as a city, a coast or a course.

                ## Notes
                Before you start: this plan is general information to help you organise a trip. Entry rules, visas, health advice and safety advice differ between countries and change often, so check your own government's official advice for the place you are going to, and ask a doctor, nurse or travel clinic about vaccinations and medicines. If you are in danger, call the local emergency number.
              priority: medium
              deadlineOffsetDays: 10
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A half-page note gives your reason for going alone, three wants, three things to avoid and the kind of trip that fits."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write one honest sentence on why you want to go alone"
                - "List three things you want more of and three you want less of"
                - "Think of the last day you enjoyed by yourself and note why"
                - "Name the kind of trip that fits those answers"
            - name: An afternoon out on your own
              description: |-
                ## Purpose
                Nobody starts with a month abroad. Spend an afternoon in your own town as if you were visiting, with no errands and nobody to meet, and notice what you enjoy and what feels odd. Expect the first twenty minutes to feel strange, then easier.

                ## Milestones
                1. Three or more hours spent out alone, with no errands.
                2. One place visited that you had never been inside.
                3. The moment it stopped feeling strange written down.
                4. One thing to do differently next time noted.

                ## Notes
                A library, park, free museum, market or historic building open to visitors all work. Choose somewhere easy to reach with your energy and mobility.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "You have spent at least three hours out alone in one go and written down what you enjoyed and what you would change."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Choose a free place in your town you have never visited"
                - "Leave home with only your phone, keys, water and a snack"
                - "Stay at least half an hour longer than feels natural"
                - "Write three lines about how it felt"
            - name: Packed lunch for one in a public place
              description: |-
                ## Purpose
                Eating alone in public is the thing many new solo travellers dread most, and it fades with practice. Start with food from home on a quiet bench, then try somewhere busy, such as a square or a station garden. Keep the phone in your pocket for part of it and watch the world instead.

                ## Milestones
                1. One packed meal eaten alone in a quiet public spot.
                2. A second one eaten somewhere busy.
                3. Ten minutes of each spent with the phone put away.
                4. Two kinds of place noted where you felt comfortable.

                ## Notes
                When you are ready to eat out alone, lunch is often calmer and cheaper than dinner. Counters, market halls and shared tables are easy places for one.
              priority: low
              frontmatter:
                mode: building
                output_kind: event-completion
                success_criteria: "You have eaten alone in public at least twice and noted two kinds of place where it felt easy."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Eat a packed lunch alone on a bench or in a park this week"
                - "Eat the next one somewhere busier"
                - "Put your phone away for ten minutes of the meal"
                - "Note which kind of place felt easiest"
            - name: Choosing your person at home
              description: |-
                ## Purpose
                When you travel alone, one person should always know where you are sleeping and when to expect news. Pick someone calm, easy to reach and willing to act, not just someone who loves you. Ask them properly and tell them what the job involves.

                ## Milestones
                1. One person asked and a backup named.
                2. The job explained: your plans, your messages, and what to do if you go silent.
                3. Phone numbers and time zones swapped.
                4. A practice message sent on a local outing.

                ## Notes
                Nobody close to ask? A neighbour, a colleague, a community group or the desk at your stay can each hold part of the plan.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "One named person and one backup have agreed to the job and have your plans for the next outing."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List three calm people who answer their phone"
                - "Ask the best one and explain what the job involves"
                - "Swap numbers and agree how you will message"
                - "Test it on your next afternoon out"
            - name: Emergency details on your lock screen
              description: |-
                ## Purpose
                If you are hurt and cannot speak, a helper needs to know who to ring. Most phones can show an emergency contact and medical details while they are still locked. It is free, takes ten minutes, and matters more when nobody is travelling with you.

                ## Milestones
                1. Two emergency contacts showing on the locked phone.
                2. Allergies, conditions and medicines added, if you are happy to share them.
                3. The same facts on a card in your wallet.
                4. The phone's emergency call feature read about, without placing a call.

                ## Notes
                Search your phone maker's help pages for medical ID or emergency information. Write contact numbers with the country code.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A friend can find your emergency contact and medical details on your locked phone in under a minute."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Add two emergency contacts to your phone's medical or emergency page"
                - "Write the same details on a card for your wallet"
                - "Ask a friend to find the details while the phone is locked"
                - "Read through the details and correct anything old @recurring(yearly)"
            - name: Worry list with one answer each
              description: |-
                ## Purpose
                Vague fear grows, but a list shrinks. Write down everything that worries you about going alone, from getting lost to feeling lonely to being followed, and give each one a practical answer. What is left at the end tells you what to learn next.

                ## Milestones
                1. Every worry written down, however silly it looks.
                2. One practical answer beside each.
                3. Worries sorted into likely, unlikely and outside your control.
                4. The top three turned into things to practise.

                ## Notes
                If worry about leaving home affects your daily life, a doctor or counsellor can help. You can still start with very small outings.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Every worry on the list has a written answer, and three have become things to practise."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write every worry down in ten minutes without editing"
                - "Give each worry one practical answer"
                - "Ask a friend who travels alone what they would add"
                - "Pick three worries to practise first"
            - name: Offline map practice on a local walk
              description: |-
                ## Purpose
                Getting lost is less frightening when you have done it on purpose near home. Save a map of your area to your phone, turn off mobile data and walk to somewhere new and back. You will learn how your phone shows your position without internet, and how to find your way when it does not.

                ## Milestones
                1. A map of your area saved for use without internet.
                2. A walk of an hour or so finished with mobile data off.
                3. Part of the way home found without looking at the phone.
                4. Landmarks, street signs or asking used at least twice.

                ## Notes
                Practise in daylight, in a part of town where you feel safe.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You have walked to a new place and back with mobile data off, and found part of the way without the phone."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Save an offline map of your area in a free map app"
                - "Turn off mobile data and walk somewhere new"
                - "Find the way back using landmarks for the last ten minutes"
                - "Ask one person for directions, even if you know the way"
            - name: Copies of your papers you can reach anywhere
              description: |-
                ## Purpose
                Lose a passport on a group trip and someone lends you a phone and a hand. On your own, you need the copies before the problem happens. Photograph the few papers that prove who you are and put them in two places you could reach from a borrowed device.

                ## Milestones
                1. Passport or ID, visas and insurance photographed or scanned.
                2. Copies stored online in a place protected by a password.
                3. Key numbers written on paper and packed apart from the originals.
                4. A set left with your person at home.

                ## Notes
                Do not photograph the front and back of bank cards. Write down the bank's phone number for lost cards instead.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "You can open copies of your passport and insurance, and find your bank's phone number, from a borrowed device."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Photograph your passport or ID and any visas"
                - "Save the copies somewhere protected by a password"
                - "Give one set to your person at home"
                - "Replace copies of any document that has changed @recurring(yearly)"
            - name: One-night trial close to home
              description: |-
                ## Purpose
                A single night away, near enough to come home from, tests everything at once: packing, arriving, sleeping and waking up alone. Stay in a simple room, or swap beds with a friend across town if money is tight. Treat it as practice, not as a holiday that has to be wonderful.

                ## Milestones
                1. A place within two hours of home chosen.
                2. The trip made with the bag and plans you would use further away.
                3. Check-in messages sent to your person at home.
                4. Notes made on sleep, food, worry and joy.
              priority: medium
              deadlineOffsetDays: 45
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One night alone away from home is complete, with check-in messages sent and three lessons written down."
                cadence: one-shot
                effort_hours_estimate: "8"
              tasks:
                - "Look for a simple room within two hours of home"
                - "Pack only the bag you would take on a longer trip"
                - "Message your person when you arrive and when you leave"
                - "Write three lessons the next day"
            - name: First destination shortlist for one person
              description: |-
                ## Purpose
                The right first place is easy, not impressive. Look for good public transport, a language you can get by in, plenty of beds for one and streets that are busy in the evening. Compare three places on those points before you think about sights.

                ## Milestones
                1. Three places compared on transport, language, beds for one and evening streets.
                2. Recent posts by solo travellers like you read for each.
                3. Travel time and arrival hour checked for each.
                4. One place chosen and one kept as a backup.

                ## Notes
                Somewhere in your own country counts. A place where a friend of a friend lives is a head start.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Three places are scored on the same four points, with one chosen and one kept as a backup."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "List three places you could reach without a complicated route"
                - "Score each on transport, language, single beds and evenings"
                - "Read recent posts by solo travellers of your age or background"
                - "Choose one and write down why it won"
            - name: Official travel advice check for your shortlist
              description: |-
                ## Purpose
                Your own government's travel advice covers safety, local laws, entry rules and health, and insurers often look at it too. Read it before you pay for anything, and think about how it applies to someone alone. Laws on alcohol, clothing, medicines, relationships and photographs can differ sharply from home.

                ## Milestones
                1. Your foreign ministry's page read for each place on the shortlist.
                2. Local laws that could catch you out written down.
                3. Areas to avoid marked on your map.
                4. Your embassy's contact details saved.
                5. Trip registration done, if your government offers it.

                ## Notes
                If the advice says not to travel, your insurance may not cover you. Ask the insurer before you book.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Official advice for your destination has been read, with local laws, areas to avoid and embassy details saved."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Read your government's travel page for each place on your list"
                - "Write down three local laws or customs that differ from home"
                - "Save the address and phone number of your embassy"
                - "Read the official advice again for any change @recurring(monthly:9)"
            - name: Solo trip budget with the single supplement
              description: |-
                ## Purpose
                Travelling alone means nobody splits the room, the taxi or the pizza. Many hotels and tours charge a single supplement, which is extra for having a double room to yourself. Build a budget for one from the start, with a reserve you do not touch.

                ## Milestones
                1. A daily budget for bed, food, transport and fun for one person.
                2. Single room prices compared with dorms, guesthouses and home stays.
                3. A reserve set aside for a taxi, a changed ticket or an extra night.
                4. The full cost compared with what you can afford without debt.

                ## Notes
                If the numbers do not work, shorten the trip or stay closer to home before you cut the reserve.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page budget shows the daily cost for one, any single supplement and a reserve, within what you can afford."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look up what one night alone costs in your first-choice place"
                - "Write a daily figure for bed, food, transport and fun"
                - "Keep the reserve in a separate account or envelope"
                - "Compare savings and spending with the budget @recurring(monthly:14)"
            - name: Travel insurance for someone going alone
              description: |-
                ## Purpose
                With nobody beside you to make phone calls or lend money, good cover matters more. Look for medical care, getting you home, cancelled plans and a helpline that answers at any hour. Check the small print on things solo travellers do, such as hiring a scooter, hiking alone or drinking.

                ## Milestones
                1. Two policies compared on medical care, getting home, cancellation and theft.
                2. Health conditions declared in full.
                3. Rules on motorbikes, hiking, water sports and alcohol read.
                4. The helpline saved in your phone and given to your person at home.

                ## Notes
                Ask the insurer in writing if an activity is not listed. A condition you did not declare can undo a claim.
              priority: high
              deadlineOffsetDays: 70
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A policy covering your whole trip and your activities is in force, and two people have the helpline number."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List every activity you might do, including scooters and hikes"
                - "Compare two policies on medical care, getting home and exclusions"
                - "Declare any health conditions"
                - "Send the policy and helpline number to your person at home"
            - name: A first stay that suits one person
              description: |-
                ## Purpose
                Where you sleep shapes a solo trip more than where you sightsee. For the first nights, look for a staffed desk, a short walk from transport, a lock you trust and recent reviews by people who came alone. Book two nights, not ten, so you can move if it feels wrong.

                ## Milestones
                1. Three stays compared on location, staff hours, locks and solo reviews.
                2. The walk from the station or stop checked on a map, by day and by night.
                3. The first two nights booked, with free cancellation if possible.
                4. The address saved offline and written in the local script.

                ## Notes
                Many hostels have private rooms, and some have women-only dorms. A guesthouse with a host on site is a good middle way.
              priority: medium
              deadlineOffsetDays: 80
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Two nights are booked in a place that solo guests rate well, within an easy walk or ride of your arrival point."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Search reviews for the words alone, solo and safe"
                - "Look at the walk from the station on a street view map"
                - "Ask the stay about desk hours and late arrival"
                - "Save the address offline in the local script"
            - name: Daylight arrival plan, door to bed
              description: |-
                ## Purpose
                The first two hours in a new place, tired and carrying everything, are when solo travellers feel most exposed. Plan them in detail: the time you land, how you reach your bed, what it should cost and who to message. Arriving in daylight makes each step easier.

                ## Milestones
                1. An arrival time in daylight chosen, or a pick-up booked for a late one.
                2. Two ways to reach your bed noted, with rough costs.
                3. A working card or some local money ready before you leave the terminal.
                4. Food and water planned for the first evening.
                5. Your person at home told when to expect the message.

                ## Notes
                Use official taxis, a booked car or public transport. Check the driver and number plate before you get in.
              priority: high
              deadlineOffsetDays: 90
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A written plan covers every step from landing to bed, with a backup route and a message time."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look up two ways from the terminal to your bed"
                - "Write the steps on paper as well as on your phone"
                - "List what you need before you leave the terminal"
                - "Agree the arrival message with your person at home"
            - name: Missed check-in plan in writing
              description: |-
                ## Purpose
                A check-in plan only works if the other person knows what silence means. Agree how often you will message, how long they should wait, and exactly who they ring first. Put it in writing, because worry makes people forget.

                ## Milestones
                1. A message time agreed, with allowance for time zones and poor signal.
                2. A waiting time agreed before anyone worries.
                3. A ladder of steps: message you, ring you, ring your stay, then the embassy or police.
                4. Copies of your route and bookings held by your person.
                5. A quiet word or phrase agreed that means you need help.

                ## Notes
                Tell them in advance about days with no signal. A missed message on a mountain or a boat is normal if they know about it.
              priority: high
              deadlineOffsetDays: 75
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "You and your person at home each hold the same one-page plan, and you have tested it once."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Agree how often you will message and when worry starts"
                - "Write the steps your person should take, in order"
                - "Add phone numbers for your stays, insurer and embassy"
                - "Ask your person if the plan still makes sense to them @recurring(quarterly)"
            - name: A bag you can carry by yourself
              description: |-
                ## Purpose
                There is nobody to watch your case while you find the toilet, or to take the other handle on the stairs. Pack what you think you need, then carry it round the block and up two flights of steps. Whatever made you groan comes out.

                ## Milestones
                1. A trial pack done with things you already own.
                2. The bag carried or wheeled for fifteen minutes, stairs included.
                3. At least five things taken out after the test.
                4. Valuables fitting in one small bag that stays on your body.

                ## Notes
                If lifting is hard for you, plan for wheels, luggage delivery or help at stations, and check for lifts on your route.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "You can move everything you are taking for fifteen minutes alone, or have booked help for the parts you cannot manage."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Do a trial pack with clothes and a bag you own"
                - "Carry it round the block and up some stairs"
                - "Take out five things you did not need"
                - "Put passport, phone, money and medicine in one small bag"
            - name: Money and cards split three ways
              description: |-
                ## Purpose
                If one wallet holds everything, one thief or one forgetful moment ends the trip. Split your cards and cash between your body, your bag and your room, and know how you would get money if all three went. It takes ten minutes each time you move on.

                ## Milestones
                1. Two cards on different accounts, kept in different places.
                2. A small amount of cash hidden as a reserve.
                3. Your bank's lost card number written on paper.
                4. A plan agreed for someone at home to send money in an emergency.

                ## Notes
                Ask your bank which cards work where you are going and what they charge. Keep the day's spending money apart, so you never open the main stash in public.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Losing any one bag or wallet would still leave you with a working card, some cash and your bank's phone number."
                cadence: cyclic
              tasks:
                - "Count how many cards and accounts you could use abroad"
                - "Ask your bank about fees, limits and lost card help"
                - "Choose three places for cash and cards"
                - "Agree how someone at home could send money"
            - name: Health kit and sick day plan for one
              description: |-
                ## Purpose
                A bad stomach is miserable with company and harder alone. Pack a small kit, know the nearest pharmacy and doctor, and decide in advance when you will ask for help. If you feel ill, tell the desk, so someone knocks on your door.

                ## Milestones
                1. A small kit packed with your regular medicines and the basics a pharmacist suggests.
                2. The nearest pharmacy, clinic and hospital saved for each stop.
                3. A sick day list written: water, plain food, rest and who to tell.
                4. Clear signs written down for when you will see a doctor.
                5. Vaccines and health advice checked for your destination.

                ## Notes
                Ask a pharmacist or doctor what to pack and whether your medicines are allowed where you are going. Ask about vaccines at least six weeks before you leave, because some need several doses or time to work. Carry prescriptions and keep medicines in their packets.
              priority: high
              deadlineOffsetDays: 75
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A health kit, a saved list of nearby care and a one-page sick day plan are ready for the next trip."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write down your regular medicines and how many days you need"
                - "Ask a pharmacist what belongs in a small kit for your destination"
                - "Save the nearest clinic for each place you will sleep"
                - "Check the dates on everything in the kit @recurring(quarterly)"
            - name: A solo outing every month
              description: |-
                ## Purpose
                Confidence fades between trips if you never go anywhere alone. One outing a month keeps it alive: a film, a walk, a class, a town at the end of the line. Raise the difficulty a little each time, or just enjoy it.

                ## Milestones
                1. A list of twelve outings, from easy to brave.
                2. One outing done each month for three months.
                3. A line written after each on what you learned.
                4. One outing in the evening and one somewhere new.

                ## Notes
                Free counts. A bench with a view, a library talk and a walk along a river are all real outings.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three monthly solo outings are done, including one in the evening, each with a one-line note."
                cadence: rolling
              tasks:
                - "List twelve outings you could do alone, cheapest first"
                - "Go on this month's solo outing @recurring(monthly:17)"
                - "Write one line about what was easier this time"
                - "Swap one easy outing for a braver one"
            - name: Daily check-in habit while away
              description: |-
                ## Purpose
                One short message at the same time each day is a gift to the people who care about you, and it leaves a record of where you have been. Make it quick: where you are sleeping tonight, what you are doing tomorrow, and a photo if you feel like it. Practise on day trips so it becomes automatic.

                ## Milestones
                1. A fixed time and a fixed format chosen.
                2. The habit tested on two outings at home.
                3. A message sent every day of the last trip, or a warning sent about no signal.
                4. Location sharing set up with one trusted person, if you both want it.

                ## Notes
                Post photos in public after you have left a place, not while you are still there.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "On the last trip, your person at home got a message every day or knew in advance why not."
                cadence: cyclic
              tasks:
                - "Choose the message time and three things it always says"
                - "Practise it on your next two outings"
                - "Set up location sharing with one person, if you both agree"
                - "Turn off public posts that show where you are right now"
            - name: Evening ten minutes in a new place
              description: |-
                ## Purpose
                Ten quiet minutes each evening save an hour of dithering the next day. Charge everything, check tomorrow's route and weather, put out some cash, and look at how you will get back after dark. With nobody to share the jobs, a routine does the remembering.

                ## Milestones
                1. A written list of five or six evening jobs.
                2. The list used on every night of one trip.
                3. Phone, power bank and torch charged by morning.
                4. Tomorrow's first step decided before sleep.

                ## Notes
                Start from the **Operational checklist** template.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "On your last trip, the evening list was finished on at least four nights out of five."
                cadence: cyclic
              tasks:
                - "Write your five or six evening jobs on one card"
                - "Try the list for a week at home"
                - "Look up the last bus or train back for tomorrow"
                - "Put the card with your phone charger"
            - name: Phone, power and backup routine
              description: |-
                ## Purpose
                When you are alone, your phone is your map, ticket, translator, bank and lifeline, and there is no friend's phone to borrow. Protect it with a lock, a finder service and a backup, and plan for the day it dies or disappears. One sheet of paper with key numbers covers the gap.

                ## Milestones
                1. Screen lock, finder service and remote wipe turned on.
                2. Photos and documents backed up.
                3. Key numbers and addresses written on paper.
                4. A data plan or roaming option chosen for your destination.
                5. A way to charge the phone through a full day out.

                ## Notes
                Power banks belong in your hand luggage when you fly. Check your airline's rules on size and use, and your bank's rules for logging in from a new phone.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "If your phone vanished today, you could lock it, reach your papers and ring your person at home within an hour."
                cadence: rolling
              tasks:
                - "Turn on your phone's finder and remote wipe"
                - "Write ten key numbers and addresses on one sheet"
                - "Back up photos and documents @recurring(monthly:26)"
                - "Compare roaming with a local or travel data plan"
            - name: Debrief after every solo trip
              description: |-
                ## Purpose
                You are the only witness to a solo trip, so the lessons vanish unless you write them down. Half an hour in the week you get home is enough: what you loved, what scared you, what you never used, what you would do again. Read the last one before you plan the next.

                ## Milestones
                1. One page written within a week of getting home.
                2. Best moment, worst moment and biggest surprise recorded.
                3. Packing list and budget corrected.
                4. Your person at home asked how the plan felt from their side.
              priority: low
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "The last solo trip has a one-page debrief written within a week of coming home."
                cadence: cyclic
              tasks:
                - "Write your best, worst and most surprising moments"
                - "Compare what you spent with what you planned"
                - "Ask your person at home how the messages worked for them"
                - "Read all your debriefs and choose one habit to change @recurring(yearly)"
            - name: Keeping in touch with people you meet
              description: |-
                ## Purpose
                Some of the best parts of going alone are the people you would never have spoken to in company. Most of those contacts fade unless you send one message soon after. Choose the few who matter and write to them like a friend, not a follower.

                ## Milestones
                1. Names, where you met and one detail noted for each person.
                2. A message sent within two weeks of getting home.
                3. Two people kept in touch with for six months.
                4. One visit, call or meeting arranged.

                ## Notes
                Start from the **Person** template for anyone you want to keep. Share your home address only when you know someone well.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "You are still in touch with at least two people six months after meeting them."
                cadence: rolling
              tasks:
                - "Write down the people you met and one detail about each"
                - "Send a short message with a photo or a thank you"
                - "Write to one person you met while travelling @recurring(monthly:8)"
            - name: Weekly phrases for asking for help
              description: |-
                ## Purpose
                Nobody beside you will do the talking, so learn the words you would need on a bad day as well as a good one. Hello, please, how much, where is, I am lost, I need a doctor, no thank you. Fifteen phrases said out loud twice a week will carry you a long way.

                ## Milestones
                1. Fifteen phrases chosen, half polite and half practical.
                2. Each phrase said out loud without reading it.
                3. The same phrases on a card in the local script.
                4. One short chat held with a speaker, online or in person.

                ## Notes
                Libraries and community centres often have free language resources. An offline translation app is a backup, not a replacement.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can say fifteen phrases from memory, including how to ask for help and for a doctor."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Choose fifteen phrases for your next destination"
                - "Practise the phrases out loud for ten minutes @recurring(weekly:tue,thu)"
                - "Copy them onto a card in the local script"
                - "Try them with a speaker before you go"
            - name: Clear ways to say no
              description: |-
                ## Purpose
                People on their own get plenty of offers: a lift, a drink, a tour, a story that ends in a shop. Most are kind and some are not, and you do not owe anyone an explanation. Practise a few short answers until they come out calm and firm.

                ## Milestones
                1. Three short refusals you can say without apologising.
                2. A firm version and a loud version practised out loud.
                3. An exit line ready, such as a friend waiting or a bus to catch.
                4. One real no said in everyday life each week for a month.

                ## Notes
                If someone follows or touches you, make noise, go into a shop, hotel or station, and ask the staff to ring the police.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can give a short, firm refusal out loud in two ways and have used one in real life."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Write three refusals that fit how you talk"
                - "Say them out loud in front of a mirror or a friend"
                - "Say one clear no in everyday life @recurring(weekly:fri)"
                - "Learn the words for no and leave me alone in the local language"
            - name: Noticing trouble and leaving early
              description: |-
                ## Purpose
                Good judgement alone is mostly about leaving sooner than you would with friends. Learn to look up when you enter a place, spot the way out, and take an uneasy feeling as reason enough. You will sometimes leave a perfectly nice bar, and that is fine.

                ## Milestones
                1. A habit of noting exits and staff when you enter a place.
                2. A list of your own early warning signs.
                3. A rule agreed with yourself: if it feels wrong, go, and work out why later.
                4. A small taxi reserve that is never spent on anything else.

                ## Notes
                Look for a personal safety course run by a recognised charity, police service or community centre near you.
              priority: high
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can list your warning signs and your leaving rule, and a taxi reserve is set aside for every trip."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Practise spotting two exits each time you sit down somewhere"
                - "Write down three situations you stayed in too long"
                - "Set aside a small taxi reserve for each trip"
                - "Look up a free or low-cost personal safety class"
            - name: Scams aimed at people on their own
              description: |-
                ## Purpose
                Someone alone, reading a map and carrying a bag, is an easy person to talk to, for good and bad reasons. Most tricks come from a short list: a broken meter, a closed hotel, a free gift, a spilled drink, a friendly guide with a cousin's shop. Read the local versions before you go and they are much easier to spot.

                ## Milestones
                1. The five most reported tricks for your destination written down.
                2. One sentence ready for each, so you can walk away.
                3. Rules set for taxis, cash machines and people who approach you.
                4. The local tourist police or help number saved.

                ## Notes
                If you are caught out, ring your bank first, then report it to the police. Insurers usually want a copy of the report.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A short list of five local tricks, each with your response, is on your phone and was read before you arrived."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Search official travel advice for common tricks in your destination"
                - "Write one calm response to each"
                - "Set your rules for taxis and cash machines"
                - "Save the local police or tourist help number"
            - name: Getting back safely after dark
              description: |-
                ## Purpose
                Evenings are half the fun of a trip, and going home is the part to plan. Decide how you will get back before you go out, keep enough money and battery for a taxi, and tell someone roughly when. Then you can relax and stay for the music.

                ## Milestones
                1. The last bus or train time checked before each evening out.
                2. A trusted taxi or ride option saved, with your address in the local script.
                3. A battery and cash level below which you head back.
                4. A well-lit route chosen for the last stretch.
                5. A message sent when you are in.

                ## Notes
                Sit near the driver or other passengers at night. Wait indoors for a ride, and match the plate and the driver's name before you get in.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "On your last trip, every evening out had a planned way back and a message when you were in."
                cadence: cyclic
              tasks:
                - "Practise the whole routine on a night out near home"
                - "Save one trusted taxi number and your stay's address"
                - "Decide your battery and cash limits"
                - "Ask staff at your stay which streets to avoid at night"
            - name: Three ways to meet people on each trip
              description: |-
                ## Purpose
                Company rarely arrives by itself, but it is easy to set up. Plan three chances for each trip, such as a walking tour, a cooking class, a club run, a volunteer morning or a hostel dinner. You can always skip one if you would rather be alone.

                ## Milestones
                1. Three group activities found for your next destination.
                2. One booked for the first two days.
                3. Two opening lines that feel natural to you.
                4. The same habit tried at home at a local class or group.

                ## Notes
                Meet new people in public places first, tell someone where you are, and keep your own way home.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Your last trip included at least three planned chances to meet people, and you turned up to two."
                cadence: rolling
              tasks:
                - "Search for tours, classes and clubs in your destination"
                - "Book one for your first or second day"
                - "Think of two opening lines you would be happy to use"
                - "Go to one local group or class where you know nobody @recurring(monthly:5)"
            - name: Good evenings on your own
              description: |-
                ## Purpose
                Evenings can be the lonely part, because everyone else seems to be in pairs. Having a few good ways to spend them, indoors and out, takes the edge off. Learn which ones work for you at home first.

                ## Milestones
                1. Five evening ideas you enjoy alone, at least two of them free.
                2. One screen-free evening a week for a month.
                3. A plan for the low hour: a walk, a call, a hot shower, a book.
                4. A list of people who would welcome a call when you are away.

                ## Notes
                If loneliness or low mood lasts after you get home, or feels heavy, talk to your doctor or someone you trust.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "You have spent four screen-free evenings alone and can name five evening ideas you would use on a trip."
                cadence: rolling
              tasks:
                - "List five evenings you have enjoyed by yourself"
                - "Spend one evening alone without a screen @recurring(weekly:wed)"
                - "Choose a book, craft or puzzle that fits in your bag"
                - "Ask two friends if you can ring them from the road"
            - name: Photos of yourself without a companion
              description: |-
                ## Purpose
                Many people come home from solo trips with hundreds of views and no proof they were there. A timer, a wall to lean the phone on, or a quick swap with another visitor solves it. Practise near home so you are not learning in front of a famous building.

                ## Milestones
                1. The timer and burst settings on your phone learned.
                2. Ten photos of yourself taken without anyone's help.
                3. A polite way to ask someone, and to offer the same in return.
                4. Your best ten from each trip saved or printed.

                ## Notes
                Hand your phone over only if you feel comfortable, perhaps to a family or a member of staff. Never step back near a drop or a road for a picture.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You have five photos of yourself that you like, taken with a timer or by swapping with a stranger."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find the timer on your phone camera"
                - "Take ten practice shots in a park"
                - "Swap photos with another visitor once"
                - "Choose the ones you would frame"
            - name: First aid when there is only you
              description: |-
                ## Purpose
                Alone, first aid has three aims: stop things getting worse, stay warm and calm, and get help fast. Learn how to press on a wound, cool a burn, support a sprained ankle and describe where you are. A basic course from a recognised first aid body makes all of it stick.

                ## Milestones
                1. A basic first aid course booked or finished.
                2. Cuts, burns, sprains and stomach upsets covered for a person alone.
                3. The emergency number and the words to say saved for your destination.
                4. A small kit you know how to use.

                ## Notes
                Follow the course and your health service, not videos from strangers. If you are unsure, ring the emergency number early.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You have finished a basic first aid course within the last two years and can describe your location clearly on the phone."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Find a basic first aid course near you or online"
                - "Practise describing your location as if on an emergency call"
                - "Learn the emergency number for your next destination"
                - "Refresh your first aid skills @recurring(yearly)"
            - name: Own rules for nights out and dating
              description: |-
                ## Purpose
                Rules made at home, sober and rested, are better than ones made at midnight. Decide in advance how much you will drink, where you will meet people, who you will tell and what ends the evening. They are yours, so make them fit how you like to live.

                ## Milestones
                1. A limit on drinks, and a rule that yours never leaves your sight.
                2. First meetings kept to public places, with your own way home.
                3. The name, place and time of any date sent to someone you trust.
                4. A code word that brings a phone call from a friend.
                5. What you will do if you suddenly feel unwell written down.

                ## Notes
                If you feel far more drunk than you should, tell staff and someone you trust at once and get medical help. If someone hurts you, a hospital, the police, your embassy or a local support line can help.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Your rules for drinking, meeting people and getting home are written down, and one trusted person knows them."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write your rules in five short lines"
                - "Share them with someone who will hold you to them"
                - "Agree a code word that means ring me now"
                - "Look up local laws on alcohol and relationships before you go"
            - name: One base or several stops
              description: |-
                ## Purpose
                Moving on every second day is tiring when you do all the booking, packing and finding by yourself. One base with day trips gives you a familiar cafe and faces who say hello. Compare the two for your next trip before you fill the map with pins.

                ## Milestones
                1. Two versions of the same trip drawn up: one base, and several stops.
                2. Travel hours, costs and packing days counted for each.
                3. One version chosen for a clear reason.
                4. At least one day with no plans in the final version.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Two versions of the trip are compared on hours, cost and effort, and one is chosen."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Draw your trip as one base with day trips"
                - "Draw it again with several stops"
                - "Count travel hours and moving days in each"
                - "Choose the one you would still enjoy when tired"
            - name: Going alone or joining a small group
              description: |-
                ## Purpose
                Solo travel does not have to mean doing everything by yourself. A small group tour, a course or a guided week lets you arrive alone and share the hard parts. It can suit a first trip, a remote place or a time when you need company.

                ## Milestones
                1. Two group options and one independent plan compared for the same place.
                2. Group size, ages, pace, free time and room sharing checked.
                3. What happens to your money if the company cancels or closes checked.
                4. A choice made for this trip, with the reason written down.

                ## Notes
                Ask whether you pay extra for your own room. Look for clear terms and some form of protection for your money.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Two group trips and one independent plan have been compared on cost, pace and company, with one chosen."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find two small group trips to a place you like"
                - "Ask about group size, typical ages and free time"
                - "Price the same days on your own"
                - "Write down which one you would look forward to more"
            - name: Ways round the single supplement
              description: |-
                ## Purpose
                Paying for two when you are one is annoying, and often avoidable. Smaller guesthouses, hostels with private rooms, weekday stays, quieter months and tours that match room-mates can all cut the charge. Try three of them before you accept it.

                ## Milestones
                1. Five stays found with rooms priced for one.
                2. Prices compared for weekdays and quieter months.
                3. Tours without a supplement, or with room sharing, listed.
                4. One direct request for a better single rate made.

                ## Notes
                If you share a room on a tour, ask how the company matches people and what happens if you do not feel comfortable.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "You have found at least one way to cut or avoid the single supplement on your next trip."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Search for guesthouses that list single rooms"
                - "Compare the same room on a weekday and at the weekend"
                - "Write to one small hotel and ask for its single rate"
                - "List tour companies that offer room sharing"
            - name: First weekend alone in a new city
              description: |-
                ## Purpose
                Two nights in a city you do not know, in a country you do, is a good middle step. You practise arriving, eating, finding your way and filling an evening, without visas or a new language. Pick somewhere with a direct train, bus or flight.

                ## Milestones
                1. Travel and two nights booked, arriving in daylight.
                2. One thing booked for each day, with the rest left open.
                3. An evening spent out, with a planned way back.
                4. Check-in messages sent and a debrief written.

                ## Notes
                If two nights cost too much, spend a long day there with an evening out and a late ride home. It still counts as practice.
              priority: medium
              deadlineOffsetDays: 120
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Two nights alone in an unfamiliar city are complete, with one evening out and a written debrief."
                cadence: one-shot
                effort_hours_estimate: "20"
              tasks:
                - "Choose a city with a direct route from home"
                - "Book one activity for each day"
                - "Plan a first evening near your stay"
                - "Write down what you would do differently abroad"
            - name: First solo trip to another country
              description: |-
                ## Purpose
                Crossing a border alone feels like a big line, and most of the work is done before you leave. Bring together your papers, insurance, first bed, arrival plan and check-in plan, and keep the route simple. Three to seven days in one place is plenty.

                ## Milestones
                1. Passport, entry rules and insurance checked against official sources.
                2. The first two nights and the way in from the airport or station booked.
                3. The check-in plan shared and tested.
                4. The trip finished, with notes on what you would change.

                ## Notes
                Start from the **Trip** template. Check entry rules on the destination's official site, because forum posts go out of date.
              priority: medium
              deadlineOffsetDays: 240
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "You have been abroad alone and home again, with every item in the plan checked against an official source before you left."
                cadence: phased
                effort_hours_estimate: "30"
              tasks:
                - "Check your passport's expiry date and the entry rules"
                - "Create a trip page from the template"
                - "Put the first two nights and the arrival plan in place"
                - "Send the whole plan to your person at home"
            - name: First solo trip of two weeks or longer
              description: |-
                ## Purpose
                Somewhere in the second week, a solo trip changes. The novelty wears off, washing piles up and you start to need a rhythm: slow mornings, a regular cafe, a day in bed. Plan a longer trip around your energy, not around sights.

                ## Milestones
                1. A route with no more than one move every three or four days.
                2. A rest day, a washing day and a call home placed in each week.
                3. A midpoint check on money, mood and health.
                4. An easy way to shorten the trip, with the cost known.

                ## Notes
                Going home early is a decision, not a failure.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "A trip of two weeks or more is complete, with a rest day in each week and a midpoint check written down."
                cadence: phased
                effort_hours_estimate: "40"
              tasks:
                - "Sketch a route with three or four nights in each place"
                - "Mark rest and washing days before adding sights"
                - "Find out what changing your ticket home would cost"
                - "Put the midpoint check in your calendar"
            - name: A birthday or festival spent away alone
              description: |-
                ## Purpose
                Big days can feel heavy when you are far from home, or when home has changed. Planning the day yourself turns it into something chosen. Set up one good thing, arrange one conversation and leave room to feel however you feel.

                ## Milestones
                1. The day chosen and one treat planned.
                2. Opening days checked, since much may be closed.
                3. A call or message time agreed with someone you love.
                4. One small tradition of your own decided.

                ## Notes
                If the date has a hard memory attached, tell someone at home so they can check on you.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The day was spent with one planned treat and one conversation, and you have written how it went."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Decide what you want the day to feel like"
                - "Find out what will be open in that place on the day"
                - "Arrange a call with someone you care about"
                - "Choose one small treat and book it if you need to"
            - name: Local know-how from women who travel alone
              description: |-
                ## Purpose
                Women often get two kinds of advice: do not go, or do not worry. Better information comes from women who have just been there and women who live there. Gather what they say about dress, transport, evenings and places to stay, then make up your own mind.

                ## Milestones
                1. Recent accounts by women read for each place on your list.
                2. One women's travel or local group found and asked two questions.
                3. Notes made on dress, transport, evenings and harassment for your destination.
                4. Women-only rooms, carriages or taxis noted where they exist.
                5. The local support line for women saved.

                ## Notes
                Your government's travel site may have its own page for women. What you wear or where you go never makes harm your fault.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "One page of advice from at least three women who know the place is in your trip notes."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Find two recent accounts by women who went alone"
                - "Ask one question in a women's travel group"
                - "Note which transport and areas local women use at night"
                - "Save a local women's support number"
            - name: Welcoming places for LGBTQ+ travellers
              description: |-
                ## Purpose
                Laws and attitudes towards LGBTQ+ people vary widely, and what is ordinary at home may be a crime somewhere else. Check the legal position and the everyday reality before you choose, then find the people and places that will make you welcome. You decide how open to be and where.

                ## Milestones
                1. The law and official travel advice read for each place on your list.
                2. Recent accounts from LGBTQ+ travellers found.
                3. Stays, venues or groups that welcome you saved.
                4. A decision made about apps, social media and documents while there.
                5. A local or international support contact saved.

                ## Notes
                Dating apps can be risky where the law is hostile. If your documents do not match how you live, ask your passport office or a support organisation before you travel.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "The law, everyday attitudes and at least two welcoming places are noted for your destination, with a support contact saved."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Read your government's advice for LGBTQ+ travellers"
                - "Find two recent first-hand accounts"
                - "List welcoming stays, venues or groups"
                - "Decide what to keep private on your phone while you are there"
            - name: Solo trips in later life
              description: |-
                ## Purpose
                Retirement, an empty house or a partner who hates flying can all lead to a first trip alone at sixty, seventy or later. You have good judgement on your side, and you may be free to travel in quieter months. Plan for comfort, health cover and a pace that leaves you wanting more.

                ## Milestones
                1. Health, medicines and fitness to travel discussed with your doctor.
                2. Insurance found that covers your age, your conditions and the whole trip.
                3. A stay chosen with a lift, a staffed desk and food nearby.
                4. Assistance booked at airports or stations, if it would help.
                5. One trip of three nights or more finished.

                ## Notes
                Walking tours, courses and rail trips aimed at older travellers are good places to find company. Ask about walking distances and steps before you pay.
              priority: medium
              frontmatter:
                mode: building
                output_kind: event-completion
                success_criteria: "A solo trip of at least three nights is complete, with health, insurance and assistance arranged in advance."
                cadence: phased
                effort_hours_estimate: "12"
              tasks:
                - "Write down what you want from a trip at this stage of life"
                - "Ask your doctor about travel, medicines and vaccines"
                - "Get insurance quotes that include every condition"
                - "Ask the stay about lifts, steps and walking distances"
            - name: Solo trips with a disability or health condition
              description: |-
                ## Purpose
                Travelling alone with a disability or long-term condition means knowing which parts you do yourself and which parts you arrange. List what you need from door to door, ask direct questions, and get answers in writing. Plan what happens if equipment breaks or a flare-up arrives.

                ## Milestones
                1. A door-to-door list of needs, from pavements to bathrooms to charging.
                2. Photos or measurements received from the stay.
                3. Assistance booked and confirmed with each transport company.
                4. A backup for each key piece of equipment or medicine.
                5. A local repair shop, clinic or support service saved.

                ## Notes
                Ask your clinician about fitness to travel, and carry a letter for medicines and devices. Disability organisations often keep lists of tested places.
              priority: high
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every leg of the trip has written confirmation of the access or help you need, and each key item has a backup."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "List what you need at each stage from your door to the bed"
                - "Ask the stay for photos and door widths"
                - "Book assistance with the airline, train or coach"
                - "Find a repair shop or clinic near your stay"
            - name: A short solo break for a parent or carer
              description: |-
                ## Purpose
                Looking after others can leave you with no idea what you would do with two free days. A short trip alone is allowed, and it is easier when the cover is planned as carefully as the travel. Start with one night if two feels impossible.

                ## Milestones
                1. A date agreed with whoever will step in.
                2. A one-page handover written with routines, medicines and phone numbers.
                3. A place within easy reach of home booked or borrowed.
                4. Contact limited to agreed times.
                5. The next break pencilled in before you get home.

                ## Notes
                A local carers' organisation, social services or community group may know about respite help near you.
              priority: medium
              frontmatter:
                mode: building
                output_kind: event-completion
                success_criteria: "You have spent at least one night away alone, with written cover in place and contact kept to agreed times."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Ask two people if they could cover one night"
                - "Write the handover page"
                - "Choose somewhere you could get home from in two hours"
                - "Put your next break in the calendar @recurring(quarterly)"
            - name: Travelling alone after a loss or break-up
              description: |-
                ## Purpose
                The first trip without the partner, parent or friend you used to travel with can be both sad and freeing. Go somewhere that suits you now, not the place you always went together, unless that is what you want. Keep it short, and near people who would come if you rang.

                ## Milestones
                1. A place chosen because it suits you now.
                2. A trip of one to three nights planned, with an easy way home.
                3. Two people who know the dates and will pick up the phone.
                4. Time left empty for rest and tears as well as plans.
                5. A few lines written afterwards about what helped.

                ## Notes
                Grief has no timetable. If you feel unable to cope, talk to your doctor, a counsellor or a crisis line, and put the trip off if you need to.
              priority: low
              frontmatter:
                mode: building
                output_kind: event-completion
                success_criteria: "A short trip alone is complete, two people knew the dates, and you have written what helped and what did not."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Write down places that feel like yours, not shared ones"
                - "Tell two people the dates and ask them to be reachable"
                - "Book something you can cancel without losing much"
                - "Plan one gentle thing for the first evening"
            - name: A remote solo trip with extra safeguards
              description: |-
                ## Purpose
                Going alone where there is little signal or help is for people with experience and a strong plan. Extra layers replace the missing companion: training, a satellite messenger, a strict route, and someone who will raise the alarm. If any layer is missing, take a guide or a group.

                ## Milestones
                1. Skills and recent experience listed honestly against what the place demands.
                2. Local guides, rangers or rescue services asked about going alone.
                3. A satellite messenger or beacon registered and checked as its maker describes.
                4. A written route with turn-back points and an alarm time.
                5. Insurance confirmed in writing for remote travel and rescue.

                ## Notes
                Some parks and regions do not allow solo visitors, or need permits. Ask the local authority first, and treat a no as final.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A local expert has reviewed your plan, your beacon is registered, and someone at home holds the route and alarm time."
                cadence: phased
                effort_hours_estimate: "20"
              tasks:
                - "Write down your training and your last three similar trips"
                - "Ask the local ranger or rescue service about solo visitors"
                - "Compare satellite messengers and what a rescue call does"
                - "Set the exact time when your person should raise the alarm"
            - name: Helping a friend take their first solo trip
              description: |-
                ## Purpose
                Once you have done this a few times, you know what someone needs to hear before their first trip. Offer to be their person at home, lend them kit and go through the arrival plan together. Let them choose the place, even if you would not.

                ## Milestones
                1. One person who wants to try asked what worries them most.
                2. Your own checklists and lessons shared on one or two pages.
                3. Their arrival and check-in plan read through together.
                4. The job of person at home done for the whole of their trip.
                5. A debrief over a meal when they are back.
              priority: low
              frontmatter:
                mode: service
                output_kind: event-completion
                success_criteria: "A friend has taken a first solo trip with you as their person at home, and you have talked it through afterwards."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Ask who in your life would love to try this"
                - "Ask the agent to draft a one-page guide from your own lessons"
                - "Read through their arrival plan with them"
                - "Answer every check-in message while they are away"
---

# Solo Travel

Solo Travel is for anyone who wants to go somewhere without waiting for company, from an afternoon across town to a month abroad. It opens with free practice: a few hours out alone, a person at home who knows your plans, and answers to your worries. Then come money, insurance, arrival and check-in plans, skills for staying safe and meeting people, bigger trips, and projects for women, LGBTQ+ travellers, older and disabled people, carers and anyone travelling after a loss.

What repeats is light: a solo outing each month, phrase practice twice a week, a phone backup, a health kit check and a message to someone you met. The Operational checklist, Person and Trip templates suit the evening routine, the people you want to keep and the first trip abroad. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
