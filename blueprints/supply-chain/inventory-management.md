---
id: supply-chain.inventory-management
name: Inventory Management
description: "Know what stock you have, where it is and what it is worth, so you can sell or make things without running out or leaving cash asleep on the shelf."
category: business
version: 1.0.0
tags: [supply-chain, inventory-management, small-business, enterprise, stock-control, stock-records, stock-value, spreadsheet, team-plan]
author: Aurum Technology
starter_structure:
  templates:
    - month-end-close
    - meeting-notes
    - metrics-log
    - purchase-decision
  pillars:
    - name: Supply Chain & Procurement
      emoji: "📦"
      description: "Getting the right things in at the right cost: sourcing and suppliers, purchasing, inventory, logistics and fulfilment, manufacturing partners, contracts and supply risk."
      pillarFrontmatter:
        review_cadence: monthly
      areas:
        - name: Inventory Management
          description: "Tracking stock levels, locations and values accurately so the business can sell or produce without running out or tying up cash."
          projects:
            - name: One shelf counted and written down
              description: |-
                ## Purpose
                Counting everything sounds like a lost weekend, but counting one shelf takes about ten minutes. Write down what is there, how many and where, and compare it with what you thought you had. The gap tells you how much the rest needs doing.

                ## Milestones
                1. One shelf, drawer or box counted.
                2. Each item written with a name, a number and a place.
                3. The count compared with your guess or your old list.
                4. Anything broken, out of date or forgotten put to one side.

                ## Notes
                Choose the shelf with your best sellers. It will teach you the most.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One shelf has a written count with names, numbers and places, and the gap from your guess is noted."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Guess how many of each item are on one shelf"
                - "Count them and write the real numbers beside your guess"
                - "Put anything broken or out of date to one side"
                - "Write the date and your name on the count"
            - name: Simple stock list in a notebook or spreadsheet
              description: |-
                ## Purpose
                Six columns are enough for a useful stock list: item, code, where it lives, the unit, how many and what each one cost you. A notebook or a free spreadsheet will do to begin with. A short list that is right beats a long one that is not.

                ## Milestones
                1. Six columns set up.
                2. Your thirty most important items entered.
                3. The unit stated for each: single, pack, metre or kilo.
                4. The list kept in one place that the right people can open.

                ## Notes
                In a spreadsheet, keep each item on one line and never mix words and numbers in the same cell.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A list of about thirty items shows name, code, place, unit, quantity and cost for each."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write the column headings: item, code, place, unit, quantity, cost"
                - "Enter the thirty items that matter most"
                - "Look up what each one cost you on the last bill"
                - "Share the list with anyone who handles stock"
            - name: One name and code for each item
              description: |-
                ## Purpose
                If one person writes 'blue mug' and another writes 'mug, large, navy', you may buy it twice and still not find it. One agreed name and a short code for each item, used on the shelf, on the list and on the order, removes a whole family of mistakes.

                ## Milestones
                1. A naming pattern written, such as type, size, colour.
                2. Items listed twice joined into one line.
                3. A short code for each item that is never used again for something else.
                4. The same name on the shelf, the list and the order form.

                ## Notes
                Avoid letters that look like numbers, such as O and I. Keep the maker's own code in a separate column.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every item on the list has one agreed name and a unique short code, and no item appears twice."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write your pattern, such as type, then size, then colour"
                - "Find items that appear under two names"
                - "Give every item a short code"
                - "Use the same names on your next order"
            - name: A place for everything, with a label
              description: |-
                ## Purpose
                Stock you cannot find is stock you will buy again. Giving each shelf, box or drawer a simple address, such as A1 or B3, and writing it on paper labels, means anyone can fetch an item without asking you.

                ## Milestones
                1. Every shelf, box or drawer given an address.
                2. Labels written clearly and fixed where they are easy to read.
                3. The address added to each item on the list.
                4. Someone else able to find five items without help.

                ## Notes
                Store heavy things low and keep walkways and exits clear. Check the maker's load limit before you fill a shelf.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every storage place has a labelled address, and another person found five items using the list alone."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Give each shelf, box or drawer a letter and a number"
                - "Write the labels by hand and tape them up"
                - "Add the address to each item on your list"
                - "Ask someone to find five items using only the list"
            - name: In and out sheet beside the stock
              description: |-
                ## Purpose
                Stock numbers go wrong the moment something moves and nobody writes it down. A sheet of paper by the shelf, with date, item, in or out, how many and your initials, catches most of it while you decide whether you need anything cleverer.

                ## Milestones
                1. A sheet with five columns pinned beside the stock.
                2. Everyone who touches stock shown how to use it.
                3. The sheet used for two full weeks.
                4. The list updated from the sheet at the end of each week.

                ## Notes
                Include things you take for yourself, for samples or as gifts. They leave the shelf too.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "For two weeks every item in or out was written on the sheet, and the list matched the shelf for five items checked."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Draw five columns: date, item, in or out, how many, initials"
                - "Pin the sheet and a pen beside the stock"
                - "Show everyone who touches stock how to fill it in"
                - "Update your list from the sheet after a week"
            - name: Twenty items that earn the most
              description: |-
                ## Purpose
                Often a small part of what you stock brings in most of the money. Finding your top twenty from last month's sales tells you which shelves deserve the most care, the best place and the most frequent checks.

                ## Milestones
                1. Last month's or last season's sales listed by item.
                2. The top twenty marked on the stock list.
                3. Any top item that has run out lately noted.
                4. The top twenty moved somewhere easy to see.

                ## Notes
                If you make things or provide a service, list the materials that would stop work soonest if they ran out.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "The twenty items that earn the most, or would stop work soonest, are marked on the list and easy to see in the store."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Add up last month's sales for each item"
                - "Mark the top twenty on your stock list"
                - "Note which of them ran out in the last three months"
                - "Put them where you pass every day"
            - name: Cash sitting on your shelves
              description: |-
                ## Purpose
                Every box in the store is money you have already spent. Multiplying the quantity by what you paid, even roughly, shows how much cash is asleep on the shelves and which few items hold most of it.

                ## Milestones
                1. A cost beside each of your main items.
                2. Quantity times cost worked out for each.
                3. A rough total written with the date.
                4. The five items holding the most money named.

                ## Notes
                This is a rough figure for your own use. Ask your accountant how stock must be valued for your official accounts.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A dated, rough total of stock at cost exists, with the five items that hold the most money named."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find what you last paid for your main items"
                - "Multiply quantity by cost for each one"
                - "Add it up and write the date beside the total"
                - "Circle the five items that hold the most money"
            - name: Damaged and unsellable stock set apart
              description: |-
                ## Purpose
                Cracked, faded, expired or half-used things make your numbers look better than they are. Moving them to one marked box, and deciding what happens to each, clears space and stops someone sending a bad item to a customer.

                ## Milestones
                1. One box or shelf clearly marked 'do not sell'.
                2. Every damaged or expired item moved there.
                3. A decision for each: repair, reduce, give away, recycle or throw away.
                4. The stock list corrected.

                ## Notes
                Check the rules before you give away or throw out food, medicine, batteries, chemicals or electrical goods. Your local authority or the maker can tell you how.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "All unsellable stock sits in one marked place, each item has a decision, and the list no longer counts it as good stock."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Mark a box or shelf as not for sale"
                - "Walk round and move damaged or expired items into it"
                - "Decide what happens to each one"
                - "Take them off the list of good stock"
            - name: One person in charge of the stock numbers
              description: |-
                ## Purpose
                When everybody can change the numbers, nobody can explain them. Naming one person who owns the list, and agreeing who may record a movement and who may correct a total, keeps the story behind each figure clear.

                ## Milestones
                1. One owner of the stock list named.
                2. A stand-in named for holidays.
                3. Rules written for who records and who corrects.
                4. A short reason written beside every correction.

                ## Notes
                In a one-person business it is you. The useful part is the habit of writing a reason each time you correct a number.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "One named person owns the stock list, a stand-in is agreed, and every correction has a reason beside it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Name the owner of the list and a stand-in"
                - "Write who may record movements and who may correct totals"
                - "Add a column for the reason behind each correction"
                - "Tell everyone who handles stock about the rule"
            - name: Full starting count of everything
              description: |-
                ## Purpose
                Every later number rests on one honest count. Choosing a quiet day, stopping movements while you count and having two people check the valuable items gives you a starting point you can trust.

                ## Milestones
                1. A date chosen when little is moving.
                2. The store tidied and labelled beforehand.
                3. Everything counted, with valuable items counted twice.
                4. The list corrected to match the count.
                5. The date and names of the counters recorded.

                ## Notes
                Count first and look at the old numbers afterwards, so you are not tempted to agree with them. Reach high shelves from a proper step or ladder, never from a chair or the shelves, and lift heavy boxes with a second person.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "All stock has been counted on one occasion, valuable items were counted twice, and the list now matches the count."
                cadence: one-shot
                effort_hours_estimate: "8"
              tasks:
                - "Pick a quiet day and tell everyone stock will not move"
                - "Tidy and label before you count"
                - "Count each area and tick it off on a plan"
                - "Have a second person recount the valuable items"
                - "Correct the list the same day"
            - name: Movements recorded every day
              description: |-
                ## Purpose
                Five minutes a day keeps a stock list true, and a month of catching up rarely does. Entering what came in, went out, broke or came back before you close means tomorrow starts with numbers you can trust.

                ## Milestones
                1. A fixed time chosen, such as before closing.
                2. Deliveries, sales, returns, breakages and samples all covered.
                3. Two weeks kept without a gap.
                4. Someone able to do it when you are away.

                ## Notes
                If sales already update the list by themselves, spend the time on what they miss: samples, breakages and returns.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For two weeks, every movement was entered the same day, including breakages, samples and returns."
                cadence: rolling
              tasks:
                - "Choose a fixed time before you finish work"
                - "Enter the day's stock movements @recurring(daily)"
                - "Look for anything that left without being written down"
                - "Teach a second person to do it"
            - name: Stock list copied somewhere safe
              description: |-
                ## Purpose
                Spilled coffee, a stolen laptop or one wrong click can wipe out months of careful counting. A copy made every week, kept somewhere other than the first one, turns a disaster into an annoyance.

                ## Milestones
                1. A safe second place chosen.
                2. A weekly copy made with the date in its name.
                3. One old copy opened to prove that it works.
                4. Anyone who needs it told where it is.

                ## Notes
                If your list is on paper, take clear photographs of each page.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Four weekly dated copies exist in a second place, and one has been opened to prove it works."
                cadence: rolling
              tasks:
                - "Choose a second place, such as online storage or another building"
                - "Copy the stock list with today's date in the name @recurring(weekly:fri)"
                - "Open an old copy to check that it works"
                - "Tell one other person where the copies are"
            - name: Weekly look at low and empty shelves
              description: |-
                ## Purpose
                An empty hook tells you about a lost sale only after it has happened. Walking past your top items once a week, with the list in hand, shows what is running low while there is still time to order.

                ## Milestones
                1. A simple low mark set for each top item.
                2. A weekly walk at the same time.
                3. Low items passed to whoever orders.
                4. A note kept of anything that ran out.

                ## Notes
                This is a look, not a formula. Once it is a habit, you can work out proper reorder points for your main items.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For eight weeks, top items were checked weekly, and anything that ran out was written down with the reason."
                cadence: rolling
              tasks:
                - "Set a low mark for each of your top items"
                - "Walk the shelves and list what is running low @recurring(weekly:mon)"
                - "Pass the list to whoever places orders"
                - "Write down anything that ran out and for how long"
            - name: Five-item accuracy check
              description: |-
                ## Purpose
                You do not need to count everything to know whether the list is honest. Checking five items a week against the shelf, three that sell fast and two chosen at random, gives an early warning when something is going wrong.

                ## Milestones
                1. Five items checked each week.
                2. The number that matched written down.
                3. A reason looked for behind every mismatch.
                4. Eight weeks of results in one place.

                ## Notes
                If several of the five are wrong for a few weeks running, plan a wider count.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Eight weekly checks are recorded, each showing how many of five items matched and the reason for any that did not."
                cadence: rolling
              tasks:
                - "Choose three fast sellers and two random items"
                - "Compare five items on the list with the shelf @recurring(weekly:wed)"
                - "Look for the reason behind any difference"
                - "Write the score where the team can see it"
            - name: Deliveries checked before they go on the shelf
              description: |-
                ## Purpose
                The easiest moment to catch a short or damaged delivery is while the box is still open. Checking what arrived against the order, writing down any difference and only then putting it away stops a supplier's mistake from becoming yours.

                ## Milestones
                1. A place chosen where new deliveries wait until checked.
                2. Quantity and condition compared with the order.
                3. Differences noted, photographed and reported the same day.
                4. The list updated only after the check.

                ## Notes
                If you cannot open the boxes at once, write 'not yet checked' when you sign. Ask your supplier how long you have to report a problem. For food, cosmetics, toys, medicines and electrical goods, write down the batch number too, so you can find the right ones if the maker calls them back.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For a month, every delivery was checked before being put away, and each difference was reported the same day."
                cadence: rolling
              tasks:
                - "Mark a waiting place for unchecked deliveries"
                - "Keep open orders where the person receiving can see them"
                - "Photograph any damage before you move the box"
                - "Go through the month's delivery differences with the supplier @recurring(monthly:13)"
            - name: Monthly stock value for the accounts
              description: |-
                ## Purpose
                Your accounts cannot show a true profit if the stock figure is a guess. A monthly value, worked out the same way each time and sent to whoever keeps the books, shows whether money is building up on the shelves.

                ## Milestones
                1. The method for valuing stock agreed with your accountant.
                2. A list of quantities and costs saved on the same day each month.
                3. The total sent to whoever keeps the books.
                4. Any large change explained in a line.

                ## Notes
                Start from the **Month-end close** template. Methods and tax rules differ, so let your accountant choose how stock is valued.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "Three month-end stock values were worked out by the method your accountant agreed, each with large changes explained."
                cadence: rolling
              tasks:
                - "Agree the valuing method and the monthly deadline with your accountant"
                - "Save the stock list as it stands at the end of each month"
                - "Work out the stock value and send it to the bookkeeper @recurring(monthly:2)"
                - "Explain any big rise or fall in one line"
            - name: Slow-moving stock list
              description: |-
                ## Purpose
                Things that do not sell rarely shout about it. Listing anything that has not moved for a few months, on the same day each month, lets you act while it still has value instead of finding it under dust in two years.

                ## Milestones
                1. A cut-off chosen that suits your trade.
                2. A monthly list of items with no movement.
                3. An action beside each: keep, move, reduce, return or stop.
                4. The list compared with last month's.

                ## Notes
                Seasonal goods and spare parts can be slow for good reasons. Mark those as kept on purpose.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: decision
                success_criteria: "For three months, items with no movement were listed, and each one has a written action or a reason to keep it."
                cadence: rolling
              tasks:
                - "Choose how many days without a sale counts as slow"
                - "List everything that has not moved since the cut-off @recurring(monthly:16)"
                - "Write one action beside each item"
                - "Check whether last month's actions were done"
            - name: Breakages and waste log
              description: |-
                ## Purpose
                Small losses hide well: a dropped jar, a torn label, a cake left at closing time. Writing each one down with its cost and cause, without blame, shows after a month which loss is worth fixing first.

                ## Milestones
                1. A simple log with item, number, cost and cause.
                2. Everyone invited to use it without fear.
                3. Losses added up each month.
                4. The biggest cause tackled.

                ## Notes
                Ask your accountant how waste and losses should be recorded, and keep the log with your accounts.
              priority: low
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "Three months of losses are logged with cost and cause, and the biggest cause has been tackled."
                cadence: rolling
              tasks:
                - "Hang a log where breakages happen"
                - "Tell everyone it is for fixing causes, not for blame"
                - "Add up the month's losses by cause @recurring(monthly:24)"
                - "Choose one change that would prevent the largest"
            - name: Cost prices kept up to date
              description: |-
                ## Purpose
                Suppliers change prices quietly, and a list with last year's costs makes every margin wrong. Taking the cost from the latest bills once a month, including delivery where it matters, keeps your stock value and your selling prices honest.

                ## Milestones
                1. The cost of each top item checked against the latest bill.
                2. Delivery and other charges noted separately.
                3. Items whose cost rose sharply marked.
                4. Selling prices looked at for those items.

                ## Notes
                Keep the old cost and its date. Your accountant may need it to value stock bought earlier.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For three months, costs of the top items were updated from the latest bills, and sharp rises led to a pricing decision."
                cadence: rolling
              tasks:
                - "Gather the latest bills from your main suppliers"
                - "Update the cost of items bought this month @recurring(monthly:11)"
                - "Highlight any cost that has risen sharply"
                - "Look again at the selling price of those items"
            - name: Stock promised to customers set aside
              description: |-
                ## Purpose
                Selling the last one twice means an awkward phone call. Marking items as soon as they are promised, on the shelf and on the list, separates what you have from what you can still sell.

                ## Milestones
                1. A marked place or tag for promised items.
                2. The list showing both what you have and what is free to sell.
                3. Old promises checked each week.
                4. A month without selling the same item twice.

                ## Notes
                Write the order number on the tag and leave out the customer's personal details.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For a month, every promised item was tagged and counted as not free to sell, and nothing was sold twice."
                cadence: rolling
              tasks:
                - "Choose a shelf or a coloured tag for promised items"
                - "Add a column for quantity already promised"
                - "Release or chase promises that have gone quiet @recurring(weekly:thu)"
                - "Tell everyone who sells which number to trust"
            - name: Fifteen-minute stock meeting
              description: |-
                ## Purpose
                The person who buys, the person who sells and the person who stores things often hold different pieces of the same puzzle. Fifteen minutes together each month, with one list in front of them, prevents surprises that any one of them could have seen coming.

                ## Milestones
                1. A monthly time agreed with the right two or three people.
                2. The same four topics each time: ran out, too much, coming up, problems.
                3. Decisions and names written down.
                4. Three meetings held.

                ## Notes
                Start from the **Meeting notes** template. If you work alone, hold the meeting with yourself and a cup of tea.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three monthly stock meetings were held, each ending with written decisions and a name beside each."
                cadence: rolling
              tasks:
                - "Invite whoever buys, sells and stores"
                - "Put four topics on a page: ran out, too much, coming up, problems"
                - "Hold the fifteen-minute stock meeting @recurring(monthly:20)"
                - "Write down each decision and who will do it"
            - name: Small set of stock numbers to watch
              description: |-
                ## Purpose
                Four figures say most of what an owner needs to know: the value of the stock, how many top items ran out, how much has not moved and how often the list matched the shelf. On one line a month, they show a trend early.

                ## Milestones
                1. Four figures chosen and explained in plain words.
                2. A starting line written.
                3. A line added every month.
                4. One decision made from the trend.

                ## Notes
                Start from the **Metrics log** template. Compare yourself with last month and last year before you compare with anyone else.
              priority: low
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "At least three months of four stock figures are on one page, and one decision was made from the trend."
                cadence: rolling
              tasks:
                - "Choose four figures you can work out in ten minutes"
                - "Write today's figures as the starting line"
                - "Add this month's line to the stock figures @recurring(monthly:5)"
                - "Write one sentence on what has changed"
            - name: Stock turn and days of stock in plain numbers
              description: |-
                ## Purpose
                Two simple sums tell you how hard your stock is working. Stock turn shows how many times a year you sell and replace it. Days of stock shows how long what you have would last. Learn them once and you can compare one group of items with another.

                ## Milestones
                1. Both sums written in your own words.
                2. Each worked out for the whole business.
                3. Each worked out for your best and worst group of items.
                4. One thing you would buy less of named.

                ## Notes
                Use cost figures, not selling prices, in both parts of the sum. Ask your accountant or a local business adviser to check your first try.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Stock turn and days of stock were worked out for the business and two groups of items, and checked by someone who knows the sums."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look up the two sums and write them in your own words"
                - "Find last year's cost of sales and average stock"
                - "Work both out for your best and worst groups"
                - "Ask your accountant to check your working"
            - name: Ways to value stock, explained by your accountant
              description: |-
                ## Purpose
                The same box can have two values if you bought it at two prices. First in first out and average cost are two common ways of dealing with that, and accounting and tax rules decide which you may use. An hour with your accountant makes your reports make sense.

                ## Milestones
                1. Both methods explained in your own words.
                2. A small example worked through by hand.
                3. The method your accounts use confirmed.
                4. What happens when stock is worth less than it cost understood.

                ## Notes
                The choice affects your accounts and may affect your tax. Do not change method without your accountant.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can explain the method your accounts use with a worked example, and your accountant has confirmed it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask your accountant why your accounts use the method they do"
                - "Work through an example with two purchase prices"
                - "Ask what happens when stock is worth less than it cost"
                - "Write the answer in five lines for next year"
            - name: Sorting items into A, B and C
              description: |-
                ## Purpose
                Treating a paper clip like a gold ring wastes time, and the other way round costs money. Sort items by how much value passes through them in a year and split them in three. The few A items get close care, and the many C items get a light touch.

                ## Milestones
                1. Yearly value worked out for each item.
                2. Items sorted from highest to lowest and split in three.
                3. A level of care written for each group.
                4. Exceptions moved by hand, such as a cheap part that stops all work.

                ## Notes
                There is no perfect cut-off. Start with roughly the top fifth as A and adjust.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Every item is marked A, B or C, with a written level of care for each group and exceptions noted."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Fill in a yearly value column: quantity used times cost"
                - "Sort the list from highest to lowest"
                - "Split the items into groups A, B and C"
                - "Move any cheap but vital item up a group"
            - name: Units, packs and cases without confusion
              description: |-
                ## Purpose
                Ordering twelve and receiving twelve cases is a mistake nobody wants to make twice. Writing the unit beside every number, and how many singles are in each pack and case, protects your orders, your counts and your costs.

                ## Milestones
                1. A counting unit chosen for each item.
                2. Pack and case sizes added to the list.
                3. Costs shown for the same unit as the count.
                4. Items sold by weight or length given a clear rule.

                ## Notes
                Check pack sizes again whenever you change supplier. The same product can come in a different case.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every item shows its counting unit, pack size and case size, and cost is given for the same unit."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Choose the unit you will count each item in"
                - "Add pack and case sizes from supplier bills"
                - "Check that costs match the counting unit"
                - "Write the unit on the shelf label too"
            - name: Reading a stock report
              description: |-
                ## Purpose
                On hand, available, allocated, in transit: stock reports use words that sound alike and mean different things. Learning the five that matter, using one item you know well, stops you promising goods that are still on a ship.

                ## Milestones
                1. Five terms explained in plain words.
                2. One item traced through each of them.
                3. The report's date and time checked before using it.
                4. A list of questions for anything unclear.

                ## Notes
                Different systems can use the same word in different ways. Check the maker's help pages for yours.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Five stock terms are explained in your own words, each with a real example from one item."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Print one stock report and circle words you are unsure of"
                - "Look each one up in your system's help pages"
                - "Follow one item from order to sale through the report"
                - "Explain the five terms to someone else"
            - name: Spreadsheet skills for stock
              description: |-
                ## Purpose
                A handful of spreadsheet skills will carry a small business a long way: adding up, sorting, filtering, looking things up and colouring low numbers. Practising them on your own stock list makes them stick, and free lessons are easy to find online or at many libraries.

                ## Milestones
                1. The list sorted and filtered without breaking it.
                2. A formula in place that multiplies quantity by cost.
                3. Low numbers that change colour by themselves.
                4. A lookup that brings in a cost from another sheet.

                ## Notes
                Save a copy before you try anything new, and lock the cells with formulas once they work.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Your stock list adds up its own value, highlights low items and looks up costs, and a saved copy exists."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Save a practice copy of your stock list"
                - "Add a column that multiplies quantity by cost"
                - "Make low quantities change colour"
                - "Find a free lesson on lookups and try one"
            - name: Finding the reason behind a wrong number
              description: |-
                ## Purpose
                Correcting a number fixes today, and finding out why it was wrong fixes next month. The usual causes make a short list: a missed delivery, a wrong unit, a return never entered, a sample, a theft or a typing slip. Each one leaves its own clues.

                ## Milestones
                1. A list of likely causes written for your business.
                2. Three recent differences followed back to their cause.
                3. The most common cause named.
                4. One change made so that it happens less.

                ## Notes
                Start with the last count you trust and work forward. Keep the talk about causes, not culprits.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Three stock differences were traced to a cause, and one change was made to prevent the most common."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Choose one item whose number was wrong"
                - "List every movement since the last count you trust"
                - "Match each movement to a bill, a sale or a note"
                - "Write the cause and one way to prevent it"
            - name: Spreadsheet or stock software decision
              description: |-
                ## Purpose
                Software earns its price when several people change stock at once, when you sell in more than one place or when the spreadsheet keeps going wrong. Write down which of these is true for you before you watch a single demo.

                ## Milestones
                1. The problems you need to solve written in order.
                2. Two or three options tried with your own items.
                3. The full yearly cost worked out, including add-ons and training.
                4. A way to get your data out confirmed.
                5. A decision recorded, even if it is to wait.

                ## Notes
                Start from the **Purchase decision** template. Ask how it connects to your till, shop or accounts before you sign anything.
              priority: medium
              deadlineOffsetDays: 90
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A written decision names the chosen system or the reason to wait, with yearly cost and how data can be exported."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Write down what goes wrong with your present list"
                - "Try two systems with twenty of your own items"
                - "Total the yearly cost with users and add-ons"
                - "Ask each supplier how you would get your data out"
            - name: Barcode labels on trial
              description: |-
                ## Purpose
                Scanning cuts typing mistakes, and many phones can read a barcode. A trial on one shelf, using the maker's codes where they exist and printed labels where they do not, tells you whether it saves time before you buy a scanner.

                ## Milestones
                1. One shelf or product group chosen.
                2. A code on every item in it.
                3. Two weeks of scanning compared with writing by hand.
                4. A decision made on the rest.

                ## Notes
                If you plan to sell through other shops or marketplaces, ask them which official barcodes they accept before you print your own.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One shelf was scanned for two weeks, time and mistakes were compared with the old way, and a decision is written."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Test whether your phone and list can read a barcode"
                - "Label one shelf that has no codes"
                - "Scan that shelf's movements for two weeks"
                - "Compare the time and the mistakes with writing by hand"
            - name: Dead stock turned back into cash
              description: |-
                ## Purpose
                Stock that has not sold in a year is unlikely to wake up on its own. Work down a short ladder: better display, bundle, lower price, return, trade buyer, donation. It frees space and brings back some of the money for things people do want.

                ## Milestones
                1. The ten worst items listed with what they cost.
                2. An action and an end date for each.
                3. Money and space recovered written down.
                4. The reason each was bought noted, to avoid a repeat.

                ## Notes
                Ask your accountant how to record price cuts, gifts and write-offs before you start.
              priority: medium
              deadlineOffsetDays: 75
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Ten dead items each had an action and an end date, and the money and space recovered are written down."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "List the ten oldest items and what they cost you"
                - "Choose a first action for each, such as a bundle or a lower price"
                - "Set a date when the next action starts"
                - "Write why each was bought, so it is not repeated"
            - name: One stock figure for every place you sell
              description: |-
                ## Purpose
                Selling in a shop, on a website and at a weekend market from the same boxes makes it easy to sell something that has already gone. One shared figure, or a clear share kept for each place, saves apologies and refunds.

                ## Milestones
                1. Every place you sell listed.
                2. One list chosen as the true figure.
                3. A way to update the others decided: linked, or by hand at set times.
                4. A small number of fast sellers held back.
                5. A month without selling something you did not have.

                ## Notes
                If you update by hand, do it straight after each market or busy day, before anything else sells online.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "For a month, every place you sell drew on one agreed stock figure, and nothing was sold that was not there."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Write down every place where you sell"
                - "Choose which list is the true one"
                - "Decide how and when the others are updated"
                - "Hold back a few fast sellers from the place you update least"
            - name: Theft and loss made harder
              description: |-
                ## Purpose
                Missing stock is unpleasant to think about and easy to ignore. Good light, a clear view, fewer keys, small valuable items behind the counter and a regular count of the tempting ones reduce loss without treating everyone as a suspect.

                ## Milestones
                1. The items most likely to go missing listed.
                2. Keys and access cut down to those who need them.
                3. Valuable items moved or locked.
                4. A monthly count of the most tempting items started.

                ## Notes
                If you suspect someone, do not accuse or search them. Take advice from HR, the police or a legal adviser, and check the rules before you use cameras.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "The most tempting items are listed, stored securely and counted monthly, and access is limited to named people."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "List the small, valuable items that could vanish"
                - "Check who has keys and ask for spares back"
                - "Move the most tempting items behind the counter or under lock"
                - "Count the most tempting items @recurring(monthly:27)"
            - name: Right storage for damp, heat, light and pests
              description: |-
                ## Purpose
                Paper curls, chocolate melts, fabric fades and mice enjoy all of it. An hour spent looking for damp, hot, sunny and dirty spots, and moving what is in the wrong place, can save goods you have already paid for.

                ## Milestones
                1. Maker's storage instructions read for the sensitive items.
                2. Damp, hot, sunny and dirty spots found.
                3. Sensitive items moved and raised off the floor.
                4. A simple check of temperature or damp in place where it matters.

                ## Notes
                Chemicals, batteries, gas and anything that can burn have their own storage rules. Follow the maker's safety sheet and ask your fire service or safety regulator.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every sensitive item is stored as its maker advises, off the floor and away from damp, heat and direct sun."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Read the storage advice on your most delicate items"
                - "Raise boxes off the floor and away from damp walls"
                - "Move anything that is in the wrong spot"
                - "Look round the store for damp, pests and damage @recurring(quarterly)"
            - name: Stock list for your insurance
              description: |-
                ## Purpose
                After a fire, a flood or a burglary, it is hard to list from memory what was on the shelves. A dated list with photographs and bills, kept away from the building, makes a claim much easier to prove. So does asking your insurer now what is covered.

                ## Milestones
                1. A dated stock list with values saved off site.
                2. Photographs taken of each storage area.
                3. The highest value you hold in a year worked out.
                4. The insurer asked what is covered, where and for how much.

                ## Notes
                Ask in writing about stock at home, in a vehicle, at markets and with other companies. Cover can differ from place to place.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A dated stock list with photographs is stored off site, and the insurer has confirmed in writing what is covered and where."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Photograph every storage area"
                - "Save the list and photographs away from the building"
                - "Work out the highest stock value you hold in a year"
                - "Ask your insurer in writing what is covered and where"
                - "Tell your insurer about changes in stock value @recurring(yearly)"
            - name: Year-end stock figure ready for the accountant
              description: |-
                ## Purpose
                Year-end accounts need a stock figure you can explain, and a rushed one brings questions later. Booking the date, agreeing the method and keeping the count sheets makes it a calm job instead of a frantic one.

                ## Milestones
                1. The date and method agreed with your accountant.
                2. Deliveries and orders around the date marked as before or after.
                3. The count done and signed.
                4. Damaged and slow items listed separately.
                5. The sheets stored with your accounts.

                ## Notes
                Your accountant or auditor decides how stock is valued and what proof is needed. Ask them well before the date.
              priority: high
              deadlineOffsetDays: 120
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "A signed year-end count and value, worked out by the method your accountant agreed, was sent to them on time."
                cadence: one-shot
                effort_hours_estimate: "8"
              tasks:
                - "Ask your accountant for the date, the method and the proof needed"
                - "Mark deliveries as before or after the cut-off"
                - "Count, sign and photograph the sheets"
                - "List damaged and slow items separately"
                - "Send everything in one folder"
            - name: Stock ready for the busy season
              description: |-
                ## Purpose
                Busy weeks punish a wrong number harder than quiet ones. About a month before your peak, count the items you expect to sell most, clear space and agree who records movements. The rush then brings sales and not confusion.

                ## Milestones
                1. Last year's best sellers in the season listed.
                2. Those items counted and the list corrected.
                3. Space cleared and labelled for extra stock.
                4. Extra helpers shown how to record movements.
                5. A plan for leftovers written before the season starts.

                ## Notes
                Decide in advance what you will do with unsold seasonal goods. It is easier to think clearly beforehand.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Before the season, top items were counted, helpers were shown how to record movements, and a plan for leftovers is written."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "List last year's best sellers for the season"
                - "Recount those items and put the list right"
                - "Clear and label space for the extra stock"
                - "Show extra helpers how to record what moves"
                - "Write what will happen to leftovers"
            - name: Switch-over weekend to new stock software
              description: |-
                ## Purpose
                Moving to a new system is a good chance to clean the list, and an easy time to copy old mistakes. A quiet weekend, a fresh count and a written way back make the change far less frightening.

                ## Milestones
                1. Old data cleaned: doubles joined, dead items closed, units fixed.
                2. A small test load checked line by line.
                3. A fresh count used for opening quantities.
                4. Everyone trained on the things they do most.
                5. The old list kept unchanged until the first month closes.

                ## Notes
                Avoid your busiest season and your month end. Keep paper sheets ready for the first days.
              priority: low
              deadlineOffsetDays: 150
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The new system opened with counted quantities, and after one month it matched the shelf for at least nine in ten items checked."
                cadence: one-shot
                effort_hours_estimate: "16"
              tasks:
                - "Clean the old list before moving anything"
                - "Load twenty items first and check every line"
                - "Count the stock and enter fresh opening numbers"
                - "Train each person on what they do most"
                - "Keep the old list untouched until the first month closes"
            - name: Materials and finished pieces for a craft maker
              description: |-
                ## Purpose
                Makers hold two kinds of stock: what they will make things from and what they have made. Tracking yarn, clay, beads or timber separately from finished pieces shows what each piece costs you. It also stops you buying more of a colour you already have.

                ## Milestones
                1. Materials and finished pieces on separate lists.
                2. What goes into three typical pieces written down.
                3. Material cost worked out for each.
                4. Leftovers and offcuts given a place.

                ## Notes
                Estimate small things such as thread or glue. A fair guess written down beats no figure.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Materials and finished pieces have separate lists, and the material cost of three typical pieces is written down."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Split your list into materials and finished pieces"
                - "Weigh or measure what goes into one typical piece"
                - "Work out the material cost for three pieces"
                - "Sort leftovers into a labelled box"
            - name: Food and drink with use-by dates
              description: |-
                ## Purpose
                With food, the date matters as much as the number. Putting the oldest at the front, writing the date on anything you open or repack and checking what is close to its limit protects your customers first and your money second.

                ## Milestones
                1. Oldest items always at the front.
                2. Dates easy to read on every pack and box.
                3. A list of items close to their date, with a plan for each.
                4. Anything past a safety date removed at once.

                ## Notes
                Follow your local food safety authority on dates, temperatures and records. Fresh food may need checking every day. When in doubt, do not sell it. If food leaves its packet, keep the label with it, because the allergens matter as much as the date.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For a month, date checks were done on schedule, nothing past its safety date was found on the shelf, and waste was recorded."
                cadence: rolling
              tasks:
                - "Ask your local food safety authority which records you must keep"
                - "Put the oldest stock at the front of every shelf"
                - "Check dates and plan for anything close to its limit @recurring(weekly:tue)"
                - "Write the opening date on anything you open or repack"
            - name: Home business with stock in every corner
              description: |-
                ## Purpose
                When stock lives under the bed and behind the sofa, it is hard to count and hard to live with. Giving it one clear area, however small, with boxes that stack and a limit on how much may come in, protects both the business and the home.

                ## Milestones
                1. All stock brought together and counted once.
                2. One area chosen, with a firm limit on space.
                3. Boxes labelled on the side you can see.
                4. Household things kept out of the stock area.

                ## Notes
                Check with your landlord, insurer and local authority about storing goods at home, and keep exits and heaters clear.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "All home-stored stock is in one area within a set limit, labelled and on the list, and the insurer has been asked about it."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Bring everything into one place and count it"
                - "Choose one area and decide how much it may hold"
                - "Label each box on the side that faces you"
                - "Ask your landlord and insurer about storing goods at home"
            - name: Parts and tools carried to jobs
              description: |-
                ## Purpose
                Plumbers, cleaners, nurses, hairdressers and repairers all carry a small store with them. A fixed list for the bag, box or van, checked once a week, means fewer wasted trips and no second drill bought because the first one is lost.

                ## Milestones
                1. A fixed list of what travels with you.
                2. Items used on each job written down.
                3. The kit refilled from the main stock each week.
                4. Tools marked with your name.

                ## Notes
                Before you leave valuable tools or chemicals in a vehicle or a shared place, check your insurance and the maker's safety advice.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For a month, the travelling kit was checked weekly against a fixed list, and no job stopped for a missing part."
                cadence: rolling
              tasks:
                - "Empty the bag, box or van and list what you really use"
                - "Tape the fixed list inside the lid"
                - "Refill the travelling kit against its list @recurring(weekly:fri)"
                - "Note parts used on each job so they can be charged or replaced"
            - name: Store cupboard for a school, club or charity
              description: |-
                ## Purpose
                Shared cupboards fill up with things nobody remembers buying. One list on the door, a sign-out sheet and a named helper who looks in once a month saves a small group money it does not have to spare.

                ## Milestones
                1. The cupboard emptied, sorted and listed.
                2. A sign-out sheet on the door.
                3. Donated and borrowed items marked.
                4. A named helper in place, with a stand-in.

                ## Notes
                Keep medicines, chemicals and anything dangerous locked away from children, and follow your group's safety policy.
              priority: low
              frontmatter:
                mode: service
                output_kind: habit
                success_criteria: "The shared cupboard has a list on the door, a sign-out sheet and a named helper who checked it for three months running."
                cadence: rolling
              tasks:
                - "Empty the cupboard and list what is worth keeping"
                - "Hang the list and a sign-out sheet on the door"
                - "Ask for one helper and a stand-in"
                - "Check the shared cupboard against its list @recurring(monthly:18)"
            - name: Things lent or hired out and brought back
              description: |-
                ## Purpose
                Tents, costumes, tools, sound gear and toys that go out and come back need a different kind of list. Four facts settle most arguments: who has it, since when, due back when and in what condition.

                ## Milestones
                1. Each item numbered and photographed.
                2. A form for who, when, due back and condition.
                3. Items checked on return before going out again.
                4. Overdue items followed up each week.

                ## Notes
                Ladders, electrical goods and safety equipment may need a check by a qualified person between users. Ask the maker or your safety regulator.
              priority: low
              frontmatter:
                mode: service
                output_kind: habit
                success_criteria: "Every item on loan shows who has it and when it is due, and overdue items were followed up weekly for two months."
                cadence: rolling
              tasks:
                - "Number and photograph each item you lend or hire"
                - "Write a form for who, when, due back and condition"
                - "Check each item on return before it goes out again"
                - "Follow up anything that is overdue @recurring(weekly:mon)"
            - name: Stock moved between two or more places
              description: |-
                ## Purpose
                Once stock sits in two places, goods can disappear between them. One side has sent them and the other has not seen them. Treating each transfer like a small delivery, with a number, a sender, a receiver and a date, keeps both lists true.

                ## Milestones
                1. A numbered transfer note in use.
                2. Goods on the way shown as a place of their own.
                3. Goods counted by the receiver before signing.
                4. Open transfers looked at regularly.

                ## Notes
                If the places are in different countries or tax areas, ask your accountant what records you need.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "For a month, every transfer had a numbered note, was counted on arrival, and none stayed open without a reason."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Design a transfer note with number, sender, receiver and date"
                - "Add on the way as a place of its own in the list"
                - "Ask the receiver to count before signing"
                - "Chase transfers that have not been closed"
            - name: Half-made goods counted fairly
              description: |-
                ## Purpose
                Bakers with dough resting, printers with pages drying and factories with parts on the line all own stock that is neither raw nor finished. Choose two or three stages, and a simple way to count and value each. Then money does not vanish on paper between the store and the shop.

                ## Milestones
                1. Two or three stages of work named.
                2. A rule for when goods move from one stage to the next.
                3. One product counted and valued at each stage.
                4. The method agreed with your accountant.

                ## Notes
                How labour and other costs are added is an accounting question. Let your accountant or finance team decide.
              priority: low
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "One product is counted at two or three named stages, with a value for each agreed with your accountant."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Name the stages one product passes through"
                - "Write what has to happen before it moves to the next stage"
                - "Count one product at every stage on the same day"
                - "Ask your accountant how each stage should be valued"
            - name: True cost of items that come from far away
              description: |-
                ## Purpose
                Imported items cost more than the price on the bill. Freight, duty, insurance, bank charges and breakages all add up, and sharing them out between the items shows which bargains were never bargains.

                ## Milestones
                1. All charges on one shipment gathered.
                2. The charges shared out between the items.
                3. The true cost written beside the bill price.
                4. One buying or pricing decision made.

                ## Notes
                Ask your accountant or customs broker how duty and exchange rates should be recorded.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "One shipment's full costs were shared across its items, and a buying or pricing decision was made from the result."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Gather every charge linked to one shipment"
                - "Choose a fair way to share them, such as by value or weight"
                - "Work out the true cost of each item"
                - "Decide whether to keep buying it or change the price"
            - name: Ageing stock report for a larger company
              description: |-
                ## Purpose
                In a bigger company, old stock hides inside big totals. A report that splits value by age, owner and reason, read each quarter by finance, sales and operations together, brings hard decisions forward while there is still something to recover.

                ## Milestones
                1. Age bands agreed with finance.
                2. Value shown by age, product group and owner.
                3. A reason and an action for each of the largest items.
                4. Any fall in value recorded the way finance decides.
                5. Last quarter's actions checked.

                ## Notes
                Finance and your auditors decide how and when value is written down. This report gives them the facts.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A quarterly report shows stock value by age and owner, each large old item has an action, and last quarter's actions were checked."
                cadence: cyclic
              tasks:
                - "Agree the age bands with finance"
                - "Pull stock value by age, group and owner"
                - "Review the ageing report with finance, sales and operations @recurring(quarterly)"
                - "Give each of the largest old items an owner and a date"
            - name: Yearly review of how you keep stock
              description: |-
                ## Purpose
                Small fixes add up, and once a year it helps to look at the whole picture. How often did you run out, how much did you throw away, which items never moved and what did the list get wrong? The answers give you three aims for the next twelve months.

                ## Milestones
                1. The year's figures on one page.
                2. The biggest cost and the biggest surprise named.
                3. What to stop stocking decided.
                4. Three aims for next year written.

                ## Notes
                Do it soon after your year-end count, while the numbers are fresh.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A one-page review of the year names the biggest cost, what will be dropped and three aims for next year."
                cadence: cyclic
              tasks:
                - "Ask the agent to put the year's stock figures on one page"
                - "Look back over the year with whoever buys and sells @recurring(yearly)"
                - "Decide which items to stop stocking"
                - "Write three aims for the next twelve months"
---

# Inventory Management

Good stock control starts with a pencil and one shelf. This area begins with small jobs that need nothing bought, then builds the daily and monthly habits that keep a stock list true, the sums worth learning and the decisions about software, storage and old stock. Later projects are for craft makers, food sellers, home businesses, clubs, people who carry parts to jobs and larger companies with several sites.

What repeats is a few minutes of recording each day, short weekly looks at low shelves, accuracy, promises and copies, and a handful of monthly checks on value, costs and slow stock. The Month-end close, Meeting notes, Metrics log and Purchase decision templates each go with one project here. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
