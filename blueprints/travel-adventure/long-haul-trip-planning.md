---
id: travel-adventure.long-haul-trip-planning
name: Long-Haul Trip Planning
description: "Plan far-away trips with fewer nasty surprises: dates and time zones, flights and stopovers, entry papers, vaccines, insurance, jet lag, comfort on board and multi-stop routes you can keep up with."
category: personal
version: 1.0.0
tags: [travel-adventure, long-haul-trip-planning, everyone, long-flights, jet-lag, stopovers, multi-stop, travel-documents]
author: Aurum Technology
starter_structure:
  templates:
    - savings-goal
    - operational-checklist
    - trip
  pillars:
    - name: Travel & Adventure
      emoji: "✈️"
      description: "Going places: trip planning and bookings, long journeys and short breaks, travel documents and money, expeditions and once-in-a-lifetime trips, and the memories kept afterwards."
      pillarFrontmatter:
        review_cadence: quarterly
      areas:
        - name: Long-Haul Trip Planning
          description: "Planning long-distance trips, covering flights, stopovers, jet lag, vaccinations, insurance and multi-stop itineraries."
          projects:
            - name: The main reason for going this far
              description: |-
                ## Purpose
                A trip across the world costs a lot of money, time and energy, so give it one clear reason. It might be a person, a place, a festival, a walk or just being far away. When choices get hard later, the reason tells you what to protect and what to drop.

                ## Milestones
                1. One main reason written in a single sentence.
                2. Three other hopes listed below it, in order.
                3. One thing named that you are happy to miss.
                4. The sentence shared with everyone who is coming.

                ## Notes
                Travelling with others? Write your own answer first, then compare. Two different reasons can share one trip if you know about them early.

                Before you start: this plan is general information to help you organise a trip. Entry rules, visas, health advice and safety advice differ between countries and change often, so check your own government's official advice for the place you are going to, and ask a doctor, nurse or travel clinic about vaccinations and medicines. If you are in danger, call the local emergency number.
              priority: medium
              deadlineOffsetDays: 10
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A short note gives one main reason, three hopes in order and one thing you will not chase."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write one sentence that says why this trip and why so far"
                - "List three other hopes in order"
                - "Ask anyone who is coming to do the same"
                - "Name one thing you are happy to miss"
            - name: Usable days after travel and tiredness
              description: |-
                ## Purpose
                Two weeks off can shrink to nine good days once you take away the flights, the time difference and the fog of the first mornings. Count your real days before you choose a route. Many people then pick one region instead of three.

                ## Milestones
                1. Total days away counted from door to door.
                2. Travel days and a recovery allowance taken off at both ends.
                3. The number of usable days written at the top of your plan.
                4. A decision made on whether the trip is long enough to be worth the distance.

                ## Notes
                As a rough guide, the body clock moves about an hour a day after flying east and a little faster after flying west.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "The number of usable days, after travel and recovery, is written at the top of your plan."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Count the days from leaving home to walking back in"
                - "Take off travel days and a few slow mornings"
                - "Write the number of usable days on your plan"
                - "Decide how many places fit in those days"
            - name: Time difference worked out on paper
              description: |-
                ## Purpose
                Flight times are shown in local time, so a route can look as if it lands before it takes off. Draw a strip of hours for home and another for your destination, and mark where your normal bedtime falls. It shows how hard the time change will be and which arrival times are kind.

                ## Milestones
                1. Hour strips drawn for home and destination.
                2. Hours ahead or behind written down, with clock changes checked for your dates.
                3. Your usual sleep marked on the destination strip.
                4. Good hours for calls home marked.
                5. The arrival date checked, if you cross the International Date Line.

                ## Notes
                Some countries change their clocks during the year and others never do, so check the difference for your own dates.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can say what time and which day it will be at home when you land, without looking it up."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look up the time difference for your travel dates"
                - "Draw two strips of 24 hours, one under the other"
                - "Shade your normal sleep on both"
                - "Mark two hours of the day that suit calls home"
            - name: Passport dates and blank pages check
              description: |-
                ## Purpose
                Some countries want several months left on your passport when you arrive or leave, and some want empty pages for stamps and visas. Airlines check too, and can refuse to let you board. Look at the passport of everyone who is going now, because a renewal can take weeks.

                ## Milestones
                1. Expiry date and blank pages checked for each traveller.
                2. The passport rule noted for every country you enter or change planes in.
                3. Renewals started for any passport that falls short.
                4. The name on each passport written down exactly, for booking.

                ## Notes
                Use the official site of each country and your own passport office. A damaged passport can be refused, so look at the cover and the photo page too.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every traveller's passport meets the rule for each country on the route, or a renewal is under way."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Find every passport and read the expiry date"
                - "Count the blank pages in each one"
                - "Look up the validity rule for each country on the route"
                - "Read the dates again, even with no trip planned @recurring(yearly)"
            - name: Weather and holiday seasons at both ends
              description: |-
                ## Purpose
                The season that suits your leave may be storm season, extreme heat or the busiest week of the year over there. An hour with a climate table and a list of public holidays can save you from all three. Check home as well, since leaving in snow or storms needs spare time.

                ## Milestones
                1. Typical heat, rain and storms noted for each stop in your month.
                2. Local holidays, school breaks and festivals checked.
                3. Two better months named, if you have a choice.
                4. A decision made to go, move the dates or pack for it.

                ## Notes
                Use the national weather service of each country. In a hurricane, cyclone or monsoon season, ask what airlines and hotels do when storms hit.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Weather, holidays and storm risk are noted for each stop, and the travel month is confirmed or changed."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look up monthly temperature and rain for each stop"
                - "List public holidays and school breaks during your dates"
                - "Ask someone who has lived there which month they would choose"
                - "Confirm the month or pick a better one"
            - name: Three possible routes drawn on one page
              description: |-
                ## Purpose
                Search engines show hundreds of flights and hide the simple picture. Before you look at fares, sketch three ways to get there: the most direct, one with a change, and one with a stop of a day or more. Note hours, borders and how you would feel at the end of each.

                ## Milestones
                1. Three routes sketched with cities and total hours.
                2. Countries where you would change planes listed for each.
                3. The worst moment of each route named, such as a change at 3 am.
                4. One favourite and one fallback marked.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: research
                output_kind: artifact
                success_criteria: "A one-page sketch shows three routes with hours and countries, and one favourite is marked."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look at the route maps of airlines that fly from near you"
                - "Sketch the direct, one-change and stopover versions"
                - "Add total hours from door to door"
                - "Circle the route you would choose on a bad day"
            - name: One week sleep note before you plan
              description: |-
                ## Purpose
                Are you an early bird, a night owl, or someone who needs nine hours to be human? A week of plain notes on when you sleep and wake tells you which flights will hurt and how to plan for the time change. It needs nothing but a pen.

                ## Milestones
                1. Bedtime, wake time and how you felt noted for seven days.
                2. Your natural sleep window written down.
                3. Notes on naps, coffee and screens added.
                4. Two flight times that fit your sleep and two that do not listed.

                ## Notes
                If you sleep badly most nights, talk to your doctor before a long trip.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Seven days of sleep notes are complete, with your natural sleep window and two suitable flight times written down."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down last night's bedtime and this morning's wake time"
                - "Keep the note going for seven days"
                - "Circle the hours when you sleep best"
                - "List flight times that fit those hours"
            - name: Health questions written down for the clinic
              description: |-
                ## Purpose
                Clinic appointments are short and easy to waste. Make one page with your route, dates, activities, health conditions, medicines, allergies and past vaccines, then add your questions. Whoever you see can give better advice in less time.

                ## Milestones
                1. Route, dates and kinds of stay written down.
                2. Conditions, medicines, allergies and past vaccines listed.
                3. Questions added on vaccines, malaria, stomach bugs and flying itself.
                4. One page made for each traveller.

                ## Notes
                This page prepares you for the appointment. It does not replace one.
              priority: medium
              deadlineOffsetDays: 28
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Each traveller has one page with route, health history and questions, ready for a clinic or doctor."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write your route, dates and plans on one page"
                - "List conditions, medicines, allergies and past vaccines"
                - "Add every question, including the awkward ones"
                - "Do the same for anyone travelling with you"
            - name: Whole trip cost beyond the fare
              description: |-
                ## Purpose
                The fare is the number everyone compares, but visas, vaccines, insurance, seats, bags, transfers and unpaid leave add up quietly. List them all before you book, so a cheap ticket does not lead to an expensive trip. A realistic total also tells you when you can afford to go.

                ## Milestones
                1. Every cost outside the fare listed with a rough figure.
                2. Daily spending estimated for each country.
                3. A cushion added for delays, illness and a changed flight.
                4. A savings target and a date set.

                ## Notes
                Start from the **Savings goal** template. Ask your bank about charges abroad, and avoid borrowing for the trip if you can.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A full trip cost with a cushion is written down, and a savings target and date are set."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "List every cost that is not the fare"
                - "Estimate a daily figure for each country"
                - "Set a savings target from the template"
                - "Compare what you have saved with the target @recurring(monthly:13)"
            - name: Entry and transit rules for every stop
              description: |-
                ## Purpose
                You may need permission to enter a country, to change planes in one, or to fill in an online arrival form a few days before you land. Rules depend mostly on the passport you hold, and they change. Read the official page for every stop, including the ones where you only change planes.

                ## Milestones
                1. Each country on the route listed, including changes of plane.
                2. Visa, online permission and arrival form noted for each.
                3. Rules on onward tickets, funds and vaccination proof checked.
                4. The official link and the date you checked saved beside each.
                5. Applications made only through official sites.

                ## Notes
                Copycat sites charge extra for forms that may be free. If your case is unusual, ask the embassy or an immigration adviser.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A table shows the entry and transit rule for every stop and every traveller, each with an official link and the date you checked."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "List every country you land in, even for an hour"
                - "Read the official entry page for your passport"
                - "Note forms, proofs and when each can be filled in"
                - "Reread the rules for every stop until you leave @recurring(monthly:6)"
            - name: Visa appointments counted back from departure
              description: |-
                ## Purpose
                For many passports, the visa is the longest part of a long-haul trip. Appointments fill up, papers need stamping, and your passport may be kept while they decide. Count back from your travel date, and get the appointment before you pay for anything you cannot cancel.

                ## Milestones
                1. Processing times read on the official visa site.
                2. A timeline drawn from departure back to today.
                3. Every paper listed with who must supply it.
                4. The appointment booked and proof of it saved.
                5. Only refundable bookings made until the visa is granted.

                ## Notes
                Never send false papers or bookings. A refusal can affect later applications, so ask the embassy or a licensed adviser if your case is complicated.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "A complete application was sent through the official channel in time, with a copy of everything saved."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Find the current processing time on the official site"
                - "Count back from your travel date and mark the latest start"
                - "List papers from your bank, employer and host"
                - "Book the first appointment you can use"
            - name: Travel clinic visit and vaccine record
              description: |-
                ## Purpose
                Some vaccines take weeks to protect you, some need several doses, and some countries ask for proof before they let you in. Aim to see a travel clinic, nurse or doctor about six to eight weeks before you leave. Bring your page of questions and your old vaccine record.

                ## Milestones
                1. Old vaccine records found or requested.
                2. The clinic visit done, with advice for every stop.
                3. Any vaccines and malaria advice written in your plan with dates.
                4. Certificates that a border may ask for packed with your passport.

                ## Notes
                Left it late? Go anyway, because some protection may still be possible. The clinic decides what you need, not a website or this plan.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every traveller has clinic advice for each stop, and vaccine records and certificates are packed with the passports."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Find your old vaccine record or ask your doctor for it"
                - "Book a travel clinic visit six to eight weeks before you leave"
                - "Write doses and dates into your plan"
                - "Look through your vaccine record for anything out of date @recurring(yearly)"
            - name: Medicines across borders and time zones
              description: |-
                ## Purpose
                A tablet that is ordinary at home may be restricted somewhere else, and that can include a country where you only change planes. Timing matters too, because a dose taken at eight each morning can land in the middle of the night after a big time change. Sort both with a pharmacist or doctor well before you fly.

                ## Milestones
                1. Each medicine checked with the embassy or health ministry of every stop.
                2. A signed letter and copies of prescriptions in your hand luggage.
                3. A dose timetable for travel days agreed with your doctor or pharmacist.
                4. Enough medicine for the trip and a delay, in its own packaging.

                ## Notes
                Never change a dose by yourself to fit the flight. Ask how to keep medicines cool if yours need it.
              priority: high
              deadlineOffsetDays: 50
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every medicine is confirmed as allowed at each stop, with a letter, a supply for delays and a written dose timetable."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "List each medicine by its generic name"
                - "Ask each embassy whether your medicines need a permit"
                - "Ask your doctor or pharmacist to plan doses for travel days"
                - "Count your supply and read the dates on the packets @recurring(quarterly)"
            - name: Insurance that fits a far-away trip
              description: |-
                ## Purpose
                A hospital stay on the other side of the world, and the flight home after it, can cost more than most people save in years. Check that the policy covers every country you touch, the whole length of the trip and the things you plan to do. Sort it as soon as you book, so cancelling is covered too.

                ## Milestones
                1. Every stop covered, including countries where you only change planes.
                2. Trip length, age limits and health conditions confirmed.
                3. Cover for missed connections checked, if you have separate tickets.
                4. Medical care abroad and getting you home confirmed in writing.
                5. Policy and helpline number saved offline.

                ## Notes
                Some policies leave out whole regions or cap the number of days. Ask the insurer, not the seller, if the wording is unclear.
              priority: high
              deadlineOffsetDays: 65
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A policy is in force that covers every country, every day and every planned activity, with the helpline saved offline."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Check what cover you already have through work or a bank"
                - "List every country, date and activity for the insurer"
                - "Compare two policies on medical care and getting home"
                - "Save the policy number and helpline offline"
            - name: Direct flight or stopover decision
              description: |-
                ## Purpose
                One long flight is over sooner, while a stop lets you stretch, sleep flat and sometimes pay less. The right answer depends on your back, your budget, who is with you and how you sleep. Compare door-to-door hours and total cost, not just the fare.

                ## Milestones
                1. A direct and a stopover option compared on total hours and total cost.
                2. The cost of food, a bed and any transit visa added to the stop.
                3. The effect on your first two days noted.
                4. One option chosen for a reason you can explain.

                ## Notes
                A direct flight usually burns less fuel per person than two shorter ones on the same route.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Direct and stopover options are compared on hours, full cost and comfort, and one is chosen."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Price one direct and one stopover route for the same dates"
                - "Add food, beds, bags and visas to each"
                - "Compare arrival times with the hours you sleep best"
                - "Write down your choice and the reason"
            - name: One ticket or separate tickets
              description: |-
                ## Purpose
                Two cheap tickets can beat one through ticket, until the first plane is late. On separate bookings you usually collect your bags, check in again and carry the risk of missing the second flight yourself. Work out what that risk is worth before you click.

                ## Milestones
                1. Price difference between one booking and separate ones worked out.
                2. Baggage and check-in rules at the connecting airport read.
                3. The cost of a missed second flight estimated.
                4. A minimum gap chosen for any separate tickets, overnight if needed.

                ## Notes
                If you book separately, check that you may enter the country where you collect your bags. Ask your insurer whether a missed second flight is covered.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "You have chosen one booking or separate ones, with the risk, the gap and the insurance position written down."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Price the same route as one booking and as two"
                - "Look up what a last-minute second flight costs"
                - "Read the baggage rules at the connecting airport"
                - "Ask your insurer about missed connections"
            - name: Connection times with room for delay
              description: |-
                ## Purpose
                Connections can be legal to sell and still be a sprint. Changing terminals, queues for security, a bus to the plane and a slow aisle all eat minutes. Choose a gap you could make with a late arrival, tired legs, and a child or a walking stick.

                ## Milestones
                1. The airport's own guide to changing planes read.
                2. Terminals, security and passport checks on the way noted.
                3. A comfortable minimum gap chosen for you and anyone with you.
                4. The next flight after yours written down.

                ## Notes
                If you need help with distance or steps, ask for assistance when you book and check how much extra time to allow.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Every connection on the route meets a minimum gap you chose, with the next flight noted as a fallback."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read how the connecting airport tells people to change planes"
                - "List every queue between the two gates"
                - "Set your own minimum gap"
                - "Note the next flight that would get you there"
            - name: Fare watch with a stop rule
              description: |-
                ## Purpose
                Long-haul fares swing a lot, and nobody can tell you the best day to book. What you can do is learn the normal price for your route, decide what a good one looks like, and book when you see it. After that, stop looking, because checking a fare you have already paid only hurts.

                ## Milestones
                1. The usual price range for your dates noted over four weeks.
                2. A target price and a latest booking date set.
                3. An alert set up for two date ranges.
                4. The ticket booked at the target or on the deadline.
                5. No more fare checks after booking.
              priority: low
              frontmatter:
                mode: operating
                output_kind: decision
                success_criteria: "The flight was booked at or below your target, or on your deadline, after at least four weekly checks."
                cadence: rolling
              tasks:
                - "Note today's price for your route and dates"
                - "Set a target price and a latest date to book"
                - "Look at the fare once and write it down @recurring(weekly:tue)"
                - "Compare nearby airports and days of the week"
            - name: Booking day checks before you pay
              description: |-
                ## Purpose
                Mistakes made at the booking screen are the expensive kind: a middle name left off, a wrong month, a bag that is not included. Slow down for ten minutes with a list. A second pair of eyes helps, even over the phone.

                ## Milestones
                1. Names matched to passports letter by letter.
                2. Dates, airports and local times read out loud.
                3. Bags, seats, meals and change rules checked for every leg.
                4. The airline that really flies each leg noted.
                5. Confirmation, receipt and booking code saved offline.

                ## Notes
                Start from the **Operational checklist** template. If you spot a mistake, ring the airline at once, because some will fix an error free of charge if you are quick.
              priority: medium
              deadlineOffsetDays: 75
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A completed checklist and a saved confirmation exist for every flight on the trip."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write your booking checklist before the day itself"
                - "Ask someone to read names and dates back to you"
                - "Check baggage rules on every leg, not just the first"
                - "Save the booking code where you can reach it offline"
            - name: Master trip sheet with local times
              description: |-
                ## Purpose
                On a long route you can lose track of the day, the time and which terminal you need. One sheet with every leg in local time, every address and every booking code keeps you steady at four in the morning. It also tells someone at home where you are.

                ## Milestones
                1. Every flight, transfer and bed on one page in local time.
                2. Booking codes, addresses and phone numbers beside each.
                3. Home time added for anything your family will track.
                4. A paper copy and an offline copy made.
                5. A copy given to someone at home.

                ## Notes
                Start from the **Trip** template.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "One up-to-date page shows every leg in local time, and someone at home has the same version."
                cadence: rolling
              tasks:
                - "Create the sheet from the template"
                - "Ask the agent to lay out each leg in local time, then check it against your bookings"
                - "Print one copy and save one offline"
                - "Update the sheet and send the new version home @recurring(monthly:22)"
            - name: Monthly planning check until departure
              description: |-
                ## Purpose
                Long-haul trips are often planned nine months ahead and then forgotten for eight. A short check each month keeps visas, vaccines, savings and leave moving in the right order. Keep it to one page, with one next step for each job.

                ## Milestones
                1. A month-by-month list from now to departure.
                2. Jobs with long waiting times placed first.
                3. A check held each month without a gap.
                4. Nothing urgent left for the final fortnight.

                ## Notes
                Write the date you asked for something beside it, so you can see what is waiting on someone else.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "A check has been held every month since you started planning, and no job with a waiting time is overdue."
                cadence: rolling
              tasks:
                - "Write one line for each month between now and departure"
                - "Put passports, visas and vaccines first"
                - "Review the list and pick this month's three jobs @recurring(monthly:3)"
                - "Share out the jobs if others are coming with you"
            - name: Schedule change watch after booking
              description: |-
                ## Purpose
                Airlines move flights after you book, sometimes by ten minutes and sometimes by a day. An email can land in spam while your connection quietly stops working. Look at your booking once a month and you will have time to ask for a better option.

                ## Milestones
                1. Your phone number and email checked in the booking.
                2. The airline's app or alerts turned on.
                3. Flight times compared with your trip sheet each month.
                4. Any broken connection raised with the airline at once.

                ## Notes
                Do not click to accept a change until you have checked your other bookings. Passenger rights differ by country and airline, so read the official rules for your route.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Flight times have been checked each month since booking, and every change was accepted or challenged on purpose."
                cadence: rolling
              tasks:
                - "Open your booking and confirm your contact details"
                - "Turn on flight alerts"
                - "Compare booked times with your trip sheet @recurring(monthly:18)"
                - "Note how long the airline gives you to refuse a change"
            - name: Walking habit before a long flight
              description: |-
                ## Purpose
                Airports mean long corridors, queues and stairs, and arrival days mean hours on your feet. Regular walking in the two months before you go makes all of that easier. Start from where you are, even if that is ten minutes.

                ## Milestones
                1. Your starting distance noted honestly.
                2. Three walks a week kept up for a month.
                3. One walk done with your loaded hand luggage.
                4. The shoes you will travel in worn on at least five walks.

                ## Notes
                Check with your doctor first if you have a heart, lung or joint condition, are pregnant or have been unwell. If you use a wheelchair or other aid, plan the same build-up in whatever form suits you.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three walks a week were done for four weeks, including one carrying your travel bag."
                cadence: rolling
              tasks:
                - "Time a comfortable walk from your front door"
                - "Go for a walk at your own pace @recurring(weekly:mon,wed,sat)"
                - "Do one walk with your loaded hand luggage"
                - "Wear your travel shoes until they feel ordinary"
            - name: Seat choice for your body and budget
              description: |-
                ## Purpose
                Twelve hours in the wrong seat can cost you the first two days. Decide what matters most to you, such as leg room, a wall to lean on, quick access to the toilet or sitting with a companion. Then check the seat map for your exact plane, because one airline can fly several layouts.

                ## Milestones
                1. Your top two seat needs written down.
                2. The seat map for your flight and aircraft checked.
                3. The price of a better seat weighed against other comforts.
                4. Seats chosen, or a reminder set for when free selection opens.

                ## Notes
                Exit row seats have rules about who may sit there. If you have a medical need, tell the airline before you pay for a seat.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Seats are confirmed for every long flight, chosen against two written needs."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down the two things that matter most in a seat"
                - "Look up the aircraft and seat map for your flight"
                - "Compare the cost of a better seat with a night's hotel"
                - "Set a reminder for when check-in opens"
            - name: Hand luggage that covers two days
              description: |-
                ## Purpose
                Bags that change planes can arrive a day or two after you do. Pack your hand luggage so that you could manage for two days without the case: medicines, chargers, papers, a change of clothes and something for the weather where you land. Then a late bag is a nuisance, not a crisis.

                ## Milestones
                1. A two-day list written for each traveller.
                2. The size and weight limit of the strictest airline on the route met.
                3. Liquids, batteries and sharp things packed by the airport's rules.
                4. A photo of your checked bag and its label saved.

                ## Notes
                Spare batteries and power banks go in the cabin, not the hold. Airlines limit their size and number, so read the rules for each one you fly with.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Each traveller could manage for two days from hand luggage alone, within the strictest airline's limits."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List what you would need for two days without your case"
                - "Find the strictest cabin bag rule on your route"
                - "Do a trial pack and weigh it"
                - "Photograph your checked bag before you hand it over"
            - name: Phone and data plan for every stop
              description: |-
                ## Purpose
                Landing with no data, no map and no way to message is a poor start. Check what your phone will cost in each country, including the ones where you only change planes, and set up a cheaper option before you leave. Save what you need offline in case none of it works.

                ## Milestones
                1. Roaming cost and any daily cap checked for every stop.
                2. One option chosen for each: roaming, a local card, a travel data plan or Wi-Fi only.
                3. Your phone checked to see that it accepts another network's card.
                4. Maps, tickets and translations saved offline.
                5. Plug types and voltage looked up.

                ## Notes
                Some apps and websites are blocked in some countries. Check that your bank's security codes will reach you abroad.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Each stop has a chosen way to get online, and maps, tickets and addresses open with the phone in flight mode."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Check your phone company's charges for each stop"
                - "Ask whether your phone accepts other networks' cards"
                - "Download maps and tickets for offline use"
                - "Test everything with the phone in flight mode"
            - name: Home and duties covered while you are away
              description: |-
                ## Purpose
                Far away, in another time zone, you cannot pop back to let the plumber in. Give someone a key and a short list covering post, plants, pets, bills and what to do in an emergency. Decide which work or family matters can wait, and who handles the ones that cannot.

                ## Milestones
                1. A trusted person with a key and a one-page list.
                2. Bills due while you are away paid or set up.
                3. Care for pets, plants or relatives confirmed in writing.
                4. Work handed over, with a return date that includes a recovery day.
                5. Your home insurer or landlord asked about rules for empty homes.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One person holds a key and a list, and every bill, duty and pet is covered for the whole trip."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "List what needs doing at home while you are away"
                - "Ask a neighbour, friend or relative to hold a key"
                - "Set up payments for bills due during the trip"
                - "Ask your home insurer or landlord about leaving the home empty"
            - name: How jet lag works and what shifts it
              description: |-
                ## Purpose
                Jet lag is your body clock still running on home time, and light is the strongest signal that resets it. Most people find flying east harder than flying west, because it is easier to stay up late than to fall asleep early. Knowing that much helps you choose flights, plan the first days and ignore most miracle cures.

                ## Milestones
                1. The basics of body clocks and light read from a health service or travel clinic.
                2. The direction and number of hours of your own trip noted.
                3. Three things that help and three that make it worse listed.
                4. A question about sleep aids put to a pharmacist or doctor.

                ## Notes
                Sleep medicines and melatonin do not suit everyone, and the rules on buying them differ by country. Ask a pharmacist or doctor first, above all if you take other medicines, are pregnant or want something for a child.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can explain in three sentences why your trip will feel hard or easy, and what you will do about light and sleep."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your health service's page on jet lag"
                - "Count the time zones you cross and the direction"
                - "Write down what has helped you before"
                - "Ask a pharmacist about anything you plan to take"
            - name: Light and sleep plan for the way out
              description: |-
                ## Purpose
                The three days before you fly and the first three after you land are worth a loose plan. Shift your bedtime a little towards the new time, decide when to sleep on the plane, and know when to look for daylight and when to avoid it. A plan on paper beats willpower at three in the morning.

                ## Milestones
                1. Bedtime moved by up to an hour a day for two or three days before the flight.
                2. Sleep and awake hours on the plane chosen to match the destination.
                3. Daylight and rest times set for the first three days.
                4. Coffee, naps and alcohol given simple limits.

                ## Notes
                As a rule, morning light helps after flying east and later light helps after flying west. Across more than about eight time zones it gets less simple, so use a jet lag calculator or ask a travel clinic.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page plan gives bedtimes, plane sleep, daylight times and nap limits from three days before to three days after the flight."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write your flight times on a strip of hours"
                - "Choose when you will sleep on the plane"
                - "Mark daylight and nap times for the first three days"
                - "Move tonight's bedtime by half an hour as a test"
            - name: Soft landing plan for arrival day
              description: |-
                ## Purpose
                Arrival day is not a holiday day. You will be slow, thirsty and a little foolish, so make it easy: a booked way to your bed, a simple meal, a walk in daylight and an early night. Save the big sight for day two or three.

                ## Milestones
                1. The way from the airport to your bed booked or written out.
                2. Early check-in or a place to leave bags arranged.
                3. One gentle outdoor thing planned, and nothing with a fixed time.
                4. No driving planned for the first day after a night flight.
                5. Food and water sorted for the first evening.

                ## Notes
                Tiredness makes driving dangerous. If you will drive later in the trip, sleep first, and check local rules on licences and which side of the road to use.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Arrival day has a planned transfer, a simple meal, one outdoor plan and no driving or timed tickets."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask your stay about early check-in and bag storage"
                - "Book or write out the way from the airport"
                - "Choose a short daylight walk near your bed"
                - "Move any timed ticket to day two or later"
            - name: Moving and drinking on a long flight
              description: |-
                ## Purpose
                Sitting still for more than about four hours raises the risk of a blood clot a little, and for some people it matters more. Getting up, moving your ankles and drinking water are easy habits that also leave you less stiff. Ask a doctor before you fly if you have had a clot, recent surgery or an injury, are pregnant, or have a health condition.

                ## Milestones
                1. Your own risk discussed with a doctor or pharmacist, if any of those apply.
                2. A reminder set to move every hour or two while awake.
                3. Loose clothes and shoes chosen, as feet can swell.
                4. The warning signs of a clot read and shared with anyone travelling with you.

                ## Notes
                Use compression stockings only if a health professional says they suit you and they fit properly. Leg swelling or pain, chest pain or breathlessness after a flight needs urgent medical help.
              priority: high
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You know your own risk, have a plan to move every hour or two, and can name the warning signs that need urgent help."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your health service's page on flying and blood clots"
                - "Ask a doctor or pharmacist if you have any risk factor"
                - "Practise ankle and calf exercises in a chair"
                - "Pack an empty bottle to fill after security"
            - name: Sleep set-up for an economy seat
              description: |-
                ## Purpose
                Sleeping upright is a skill, and the kit matters less than you think. Something to block light, something to block noise, a layer for the cold and a way to stop your head falling will do. Try your set-up in a chair at home before you trust it on a night flight.

                ## Milestones
                1. Light, noise, warmth and head support each covered, mostly from things you own.
                2. The set-up tested for half an hour in an upright chair.
                3. A short wind-down order chosen, such as wash, socks, music, mask.
                4. A realistic aim set, such as four hours of rest rather than eight of sleep.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A small sleep kit, tested at home in a chair, is packed where you can reach it from your seat."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Gather a scarf, socks, earplugs and something to cover your eyes"
                - "Sit upright for half an hour and see what hurts"
                - "Swap what did not work"
                - "Pack the kit in the pocket you can reach from your seat"
            - name: Finding your way through a hub airport
              description: |-
                ## Purpose
                Big hub airports are small towns with their own trains. Learn the order of things before you land: follow signs for connections, not the exit, then security, then the gate screens. Ten minutes with the airport map at home replaces a lot of guessing when you are half asleep.

                ## Milestones
                1. The airport map studied, with your likely gates marked.
                2. The signs for connections, arrivals and baggage learned.
                3. Rest areas, showers, prayer rooms, quiet rooms or play areas noted.
                4. Assistance booked if distance, sight, hearing or crowds are a problem.

                ## Notes
                At some airports you must collect your bags and check them in again, even on one ticket. Ask when you drop your bags at the start.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can describe the steps from one gate to the next at your connecting airport without looking at the map."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Download the map of your connecting airport"
                - "Trace the route between your likely gates"
                - "Ask the airline where you will next see your bags"
                - "Mark one quiet place to wait"
            - name: Missed connection plan on one card
              description: |-
                ## Purpose
                When a connection goes wrong, hundreds of people join the same queue. Someone with a card in their pocket, listing who to call, what to ask for and the next flight, often gets sorted sooner. Write it while you are calm.

                ## Milestones
                1. Airline phone numbers and app logins saved for each leg.
                2. The next two flights on each route noted.
                3. A list of what to keep: boarding passes, receipts and messages.
                4. Overnight things packed in your hand luggage.
                5. The official passenger rights page for your route saved.

                ## Notes
                Queue and phone at the same time. Rights to meals, rooms or refunds depend on the country, the airline and the reason, so check the official rules.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One card lists contacts, fallback flights, papers to keep and the rights page for every connection."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write the airline's phone number for each leg"
                - "Look up the next two flights on each route"
                - "Save the official passenger rights page"
                - "Put the card with your boarding passes"
            - name: Fear of flying on a long route
              description: |-
                ## Purpose
                Long flights give a nervous flyer many hours to think. Learning what the noises and bumps mean, practising slow breathing and telling the crew can all help. Begin weeks before, not at the gate.

                ## Milestones
                1. The worst moments named, such as take-off, turbulence or being shut in.
                2. A clear explanation of how planes handle bumps read or watched.
                3. One calming method practised until it feels natural.
                4. A plan written for each hour of the flight.
                5. A course, helpline or counsellor found, if fear is stopping you.

                ## Notes
                Talk to your doctor before you use any medicine to calm nerves, and never mix it with alcohol. Some airlines and charities run courses for nervous flyers.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: habit
                success_criteria: "You have practised one calming method for a month and have an hour-by-hour plan for the flight."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Write down which part of flying worries you most"
                - "Watch a pilot explain turbulence and normal noises"
                - "Practise slow breathing for five minutes @recurring(weekly:thu)"
                - "Plan films, food, walks and rest for each hour"
            - name: Coming home without a lost week
              description: |-
                ## Purpose
                Nobody plans the flight home, and then Monday arrives. Leave at least one free day before work or school, sort food and clean clothes in advance, and use daylight the same way you did on the way out. The trip deserves a better ending than a case left in the hall.

                ## Milestones
                1. A free day kept between landing and your first duty.
                2. Easy food in the cupboard or freezer before you left.
                3. Daylight, sleep and nap times planned for the first three days at home.
                4. Photos, receipts and lessons sorted within a fortnight.

                ## Notes
                See a doctor if you have a fever, a rash or a bad stomach after a trip, and say where you have been. If any stop had malaria, a fever needs medical help the same day, even up to a year later.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "You had at least one free day after landing, and a written light and sleep plan for the first three days at home."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Block a free day after your return in the calendar"
                - "Put one easy meal in the freezer or cupboard"
                - "Write the homeward light and sleep plan"
                - "Sort receipts and photos within two weeks"
            - name: Weekly call slot across time zones
              description: |-
                ## Purpose
                On a long trip, or with family on the other side of the world, good intentions get lost between breakfast there and bedtime here. One fixed weekly slot that is fair to both ends works better than random missed calls. Use it before you go as well, to plan with the people you will visit.

                ## Milestones
                1. The overlap hours between the two places found.
                2. A weekly slot agreed, with a swap if it is always late for one side.
                3. Calls held for four weeks in a row.
                4. The slot moved when clocks change in either country.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "A weekly call has been held for four weeks in a row at a time agreed by both sides."
                cadence: rolling
              tasks:
                - "Draw both days side by side and shade the overlap"
                - "Offer two possible times to the other side"
                - "Hold the weekly call @recurring(weekly:sun)"
                - "Find out when the clocks change in each country"
            - name: Long-haul kit box restocked after each trip
              description: |-
                ## Purpose
                Adapters, eye masks, copies of papers and that one good pen vanish between trips. Keep them in one box or pouch at home, restock it when you unpack, and the next long flight is half packed already. It saves paying for the same cable at an airport again.

                ## Milestones
                1. One box or pouch chosen for long-haul things only.
                2. A contents card kept inside the lid.
                3. Anything used up replaced within two weeks of a trip.
                4. Batteries, medicines and adapters checked each season.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The box matches its contents card today, and everything in it works and is in date."
                cadence: rolling
              tasks:
                - "Collect travel things from around the house into one box"
                - "Write the contents card"
                - "Charge, test and restock the box @recurring(quarterly)"
                - "Take out anything you did not use on two trips"
            - name: First long-haul flight
              description: |-
                ## Purpose
                If the longest flight you have taken is two or three hours, the next step up is mostly about patience. Walk through the day in your head: arriving early, the meal, the dark cabin, the second meal, the long queue at the border. Set small aims, be kind to the people beside you and expect to feel odd for a day or two.

                ## Milestones
                1. The whole day written out in order, from front door to bed.
                2. Papers, medicines, snacks and layers packed in hand luggage.
                3. A plan for food, films, walking and rest on board.
                4. The flight done and three lessons written down.
              priority: medium
              deadlineOffsetDays: 180
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Your first long-haul flight is complete, and three lessons for the next one are written down."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Write out the travel day hour by hour"
                - "Ask someone who flies far what surprised them"
                - "Choose films, books or music and save them offline"
                - "Write three lessons on the first evening"
            - name: A stopover worth leaving the airport for
              description: |-
                ## Purpose
                Gaps of a day or more can be a small extra holiday instead of a wait. Some airlines let you pause in their hub city for little or no extra fare. Check that you may enter the country, that your bags are sorted and that the city is open when you are there.

                ## Milestones
                1. Entry rules for the stopover country checked for your passport.
                2. Time in the city worked out after queues and transport.
                3. Bags checked through or stored.
                4. One neighbourhood, one meal and one rest planned.
                5. A firm time set to head back to the airport.

                ## Notes
                Ask whether your travel insurance covers the stopover country too.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The stopover was taken with entry rules checked, bags sorted and a return to the airport at the time you set."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Ask the airline whether it offers a stopover on your route"
                - "Check whether your passport lets you into that city"
                - "Subtract queues and transport from your free hours"
                - "Plan one area, one meal and a place to rest"
            - name: Multi-stop route that flows one way
              description: |-
                ## Purpose
                Zigzag routes waste days and money. Put your stops on a map, draw a line that moves in one direction, and drop the places that pull you back. A route that moves west in several steps is often easier on sleep, too.

                ## Milestones
                1. Every possible stop marked on one map.
                2. A one-way line drawn that misses out the awkward ones.
                3. Seasons checked for each stop in the order you will reach it.
                4. Each move between stops given its real door-to-door time.
                5. A final list no longer than your usable days allow.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The final route moves in one direction, with real travel times between stops and no more stops than your usable days allow."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Put every place you want to see on one map"
                - "Draw a line that never doubles back"
                - "Remove the stop that costs the most travel time"
                - "Check the season for each stop in order"
            - name: Open-jaw and multi-city tickets compared
              description: |-
                ## Purpose
                You do not have to fly home from the place you landed. An open-jaw ticket goes into one city and out of another, and a multi-city ticket joins several legs in one booking. Either can save you a day of backtracking, sometimes for the same money.

                ## Milestones
                1. A simple return, an open-jaw and a multi-city version priced.
                2. The cost and time of getting back to the start added to the simple return.
                3. Change and cancellation rules compared.
                4. One ticket type chosen.

                ## Notes
                On one booking, missing or skipping a leg can cancel the rest. Ask the airline before you leave out any flight.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Three ticket types are compared on full cost, time and rules for the same trip, and one is chosen."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Search your route with the multi-city option"
                - "Price a simple return, plus the trip back to your first stop"
                - "Read the change rules for each"
                - "Choose one and note why"
            - name: Rest days between far-apart stops
              description: |-
                ## Purpose
                Moving every two days across a continent looks fine on paper and feels dreadful by the second week. Put an empty day after each long move, and a slower stop in the middle. Washing, sleep and a second visit to a good cafe are part of the trip.

                ## Milestones
                1. Every long move followed by a day with no bookings.
                2. One slower stop of four nights or more in the middle.
                3. Laundry, banking and phone calls given a place in the plan.
                4. A cut list ready if anyone gets ill or worn out.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The plan shows an empty day after every long move and one stop of at least four nights."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Mark every travel day longer than six hours"
                - "Put an empty day after each one"
                - "Pick the stop that deserves four nights"
                - "List what you would cut first"
            - name: Two climates in one bag
              description: |-
                ## Purpose
                Leaving winter for the tropics, or a hot city for cold mountains, makes packing hard. Thin layers, one warm piece and one waterproof cover more weather than a case full of separate outfits. Plan what you will wear at each airport, because that is where people freeze or melt.

                ## Milestones
                1. The coldest and hottest hours of the trip written down.
                2. A layer list that covers both, mostly from clothes you own.
                3. Arrival clothes reachable without opening the big case.
                4. A plan made for the bulky coat, such as wearing it or borrowing one at the other end.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One bag covers the coldest and hottest parts of the trip, tested with a full trial pack."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look up the coldest and hottest hour you will meet"
                - "Lay out thin layers you already own"
                - "Ask your host whether you can borrow a coat or boots"
                - "Do a full trial pack and remove three things"
            - name: Long flights with babies and children
              description: |-
                ## Purpose
                Children cope with long flights better when the adults expect less. Break the flight into small blocks of food, play, film, walk and sleep, and ask the airline early about cots, meals and seats. Pack for one more spill than you think you will have.

                ## Milestones
                1. Cot, meal and seat requests made and confirmed with the airline.
                2. A plan in one-hour blocks written for each child.
                3. Nappies, snacks and spare clothes packed for much longer than the flight.
                4. Sleep times planned for the first three nights in the new time zone.

                ## Notes
                Ask your doctor or nurse about flying with a newborn or an unwell child. Never give a child medicine to make them sleep without medical advice.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every request is confirmed by the airline, and each child has a block plan and supplies that would cover a long delay."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Ring the airline about cots, meals and seats"
                - "Split the flight into one-hour blocks"
                - "Save films, stories and games offline"
                - "Plan when each adult will get some rest"
            - name: Long flights in later life or poor health
              description: |-
                ## Purpose
                Age or illness need not stop a long flight, but the planning starts with your doctor. Ask whether you are fit to fly, what the cabin air and long sitting mean for you, and what to do if you feel unwell on board. Then tell the airline what help you need, from a wheelchair to oxygen.

                ## Milestones
                1. Fitness to fly discussed with your doctor for this route.
                2. Any airline medical form completed in time.
                3. Assistance booked from the airport entrance to the seat, at every airport.
                4. Medicines, devices and letters in hand luggage, with spares.
                5. A stop or an extra rest day added, if it would help.

                ## Notes
                Airlines have their own rules on oxygen, batteries for devices and medical forms. Ask early and keep the answers in writing.
              priority: high
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Your doctor has agreed you can fly this route, and the airline has confirmed in writing the help you need at every airport."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Write questions about flying for your next appointment"
                - "Ask the airline whether it needs a medical form"
                - "Book assistance for every airport on the route"
                - "Ask your doctor if long flights still suit you @recurring(yearly)"
            - name: Long flights during pregnancy
              description: |-
                ## Purpose
                Many people fly while pregnant, but timing, health and the airline's rules all matter. Airlines set their own cut-off dates and often want a letter later in pregnancy. Talk to your midwife or doctor before you book, and think about the care available where you are going.

                ## Milestones
                1. The trip discussed with your midwife or doctor.
                2. Airline rules read for both directions, with dates worked out for the way home.
                3. Insurance confirmed for pregnancy, birth and a newborn abroad.
                4. Vaccine, malaria and food safety advice given for your stage.
                5. The nearest maternity care to each stop saved.

                ## Notes
                Pregnancy raises the risk of blood clots, so ask what you should do on a long flight. Some places are not advised in pregnancy because of infections.
              priority: high
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A midwife or doctor has reviewed the trip, and airline and insurance rules are confirmed in writing for your dates both ways."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Work out how many weeks pregnant you will be on each flight date"
                - "Ask your midwife or doctor about this trip"
                - "Read the airline's pregnancy rules for both directions"
                - "Ask the insurer what is covered for you and a newborn"
            - name: Ready folder for an urgent trip to family
              description: |-
                ## Purpose
                If someone you love lives far away, the call may come one night. A small folder, with passports in date, visa facts, a rough fare, a little money and a list of who to tell, lets you leave quickly and think about them instead of paperwork. Hope never to need it.

                ## Milestones
                1. Passports and entry permissions kept valid for everyone who might go.
                2. Visa rules for urgent family visits read.
                3. An emergency travel fund started, however small.
                4. Names and numbers listed for work, school and home cover.
                5. Proof of relationship ready, if a border may ask for it.

                ## Notes
                Some embassies and airlines help with family emergencies or funerals, but you often have to phone and ask.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "You could book and leave within a day, with valid papers, a starting fund and cover for home and work."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List who might need to travel and look at their papers"
                - "Read the rules for urgent visas to that country"
                - "Open a small pot for emergency travel"
                - "Go through the folder and add to the fund @recurring(quarterly)"
            - name: Arriving fit for a race, wedding or big meeting
              description: |-
                ## Purpose
                When the event matters, the flight has to serve it. Count the time zones, give yourself roughly a day for each one if you can, and get good sleep in the week before you fly. If you only have two days, plan light, naps and the event hour itself with care.

                ## Milestones
                1. The event time written in home time, to show how it will feel.
                2. An arrival date chosen that allows recovery.
                3. Event clothes, kit and medicines in hand luggage.
                4. A light and sleep plan that ends at the event hour.
                5. A fallback ready if the flight is a day late.

                ## Notes
                Athletes should check any sleep aid or medicine with a doctor and against their sport's anti-doping rules.
              priority: medium
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "You arrived with enough days to adjust, and everything needed for the event was with you rather than in the hold."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Convert the event time into your home time"
                - "Count back to find the best arrival date"
                - "Pack the event outfit or kit in hand luggage"
                - "Plan daylight and sleep for each day before the event"
            - name: Fewer and longer far-away trips
              description: |-
                ## Purpose
                Flying far uses a lot of fuel, money and energy each time. Staying longer and going less often gives you more of the place for every hour in the air. Look at the next five years and decide which far trips really matter.

                ## Milestones
                1. All the far trips you want in the next five years listed.
                2. Trips in the same region joined into one longer visit.
                3. Closer places found for the trips that are really about rest or sun.
                4. Leave and savings matched to one long trip instead of several short ones.

                ## Notes
                Economy seats and direct flights usually mean a smaller share of emissions per person.
              priority: low
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A five-year list shows which far trips you will take, which are joined together and which are swapped for somewhere closer."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List every far trip you hope to take in five years"
                - "Group the ones in the same part of the world"
                - "Ask your employer how much leave can be taken at once"
                - "Choose next year's one far trip, or none @recurring(yearly)"
---

# Long-Haul Trip Planning

Long-Haul Trip Planning is for anyone facing a flight that crosses several time zones, whether it is a first big trip, a visit to family or a wedding on the other side of the world. It begins with paper and pencil: why you are going, how many days you really get, the seasons and your passport. Next come entry rules, health, insurance and flights, then jet lag, comfort on board, multi-stop routes, and plans for children, later life, pregnancy and urgent trips.

The steady habits are a monthly planning check, a weekly look at fares with a stop rule, a monthly reread of entry rules and regular walking before you fly. The Savings goal, Operational checklist and Trip templates pair with the full cost, booking day and the master trip sheet. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
