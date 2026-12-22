---
id: lifelong-learning.yearly-reading-challenge
name: Yearly Reading Challenge
description: "A year of reading you enjoy: a goal that fits your life, a mixed list with free ways to get the books, a simple log, monthly pace checks and an honest look at which ones were worth the time."
category: personal
version: 1.0.0
tags: [lifelong-learning, yearly-reading-challenge, everyone, reading, books, library, reading-goal, book-log]
author: Aurum Technology
starter_structure:
  templates:
    - reading-queue
    - habit-tracker
    - metrics-log
  pillars:
    - name: Lifelong Learning
      emoji: "📚"
      description: "Learning as a habit for life: degrees and courses, self-directed study, reading with intent, memory and note-taking systems, exams and certifications, and turning curiosity into understanding."
      pillarFrontmatter:
        review_cadence: quarterly
      areas:
        - name: Yearly Reading Challenge
          description: "Setting and tracking a reading goal for the year, choosing a balanced list, logging finished books and reflecting on which ones were worth the time."
          projects:
            - name: Ten pages today from a book at home
              description: |-
                ## Purpose
                Your reading year can start in the next half hour. Ten pages, or ten minutes of listening, from any book you already have gives reading a place in your week. Ten pages a day comes to about twelve books of three hundred pages in a year, so this small act is the whole challenge in miniature.

                ## Milestones
                1. One book picked without fuss: a half-read one, a borrowed one, an old favourite.
                2. Ten pages read or ten minutes heard today.
                3. The place marked and the book left where you will see it tomorrow.
                4. A second ten pages done the next day.

                ## Notes
                No book at home? Ask a neighbour, or find a free one at a library or on a site of out-of-copyright books such as Project Gutenberg.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: event-completion
                success_criteria: "Ten pages or ten minutes have been read or heard on two days in a row, and the book is waiting in plain sight."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Pick any book you already have, without searching for the perfect one"
                - "Read ten pages or listen for ten minutes today"
                - "Mark your place and leave the book in sight"
                - "Do the same again tomorrow"
            - name: Look back at what you read last year
              description: |-
                ## Purpose
                Before setting a number, find out what is normal for you. It is easy to guess too high or to forget half of it. Go through your shelves, library account, phone and memory, and write down everything you finished. Two books or none is a perfectly good place to begin.

                ## Milestones
                1. Every book finished in the past twelve months listed, as far as you can remember.
                2. The unfinished ones listed too, with a word on why you stopped.
                3. The one you enjoyed most marked.
                4. When and where you did most of your reading noted.
              priority: medium
              deadlineOffsetDays: 7
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A list shows what you finished and gave up in the past year, with your favourite and your best reading times marked."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look through your shelves, library account and phone for books you finished"
                - "List the ones you gave up on and why"
                - "Star the one you enjoyed most"
                - "Note when and where you read most"
            - name: Reading goal that fits your life
              description: |-
                ## Purpose
                Fifty-two books sounds fine in the first week and unkind by the tenth. A goal that fits is last year's total plus a little, or a number of minutes a day, or one book a month. Choose something you could still reach after a bad month, because there will probably be one.

                ## Milestones
                1. The kind of goal chosen: books, pages, minutes or a theme.
                2. A number set from what you did last year, with only a small stretch.
                3. The sums done: how many pages or minutes a week that means.
                4. The goal written where you keep your log.

                ## Notes
                Comparing totals with strangers online can turn reading into homework. The only useful comparison is with your own last year.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A reading goal for the year is written down, with the weekly pages or minutes it needs worked out."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose whether to count books, pages or minutes"
                - "Take last year's total and add a little"
                - "Work out what the goal means for an ordinary week"
                - "Write the goal at the top of your log"
            - name: What counts towards your total
              description: |-
                ## Purpose
                Do audiobooks count? Comics, poetry, a book you read to your children, a reread, a book in your other language? They count if you say so, and it is easier to say so now than to argue with yourself later. A generous rule usually means more reading and more fun.

                ## Milestones
                1. A yes or no beside each kind: audio, comics, poetry, rereads, children's books, work or study reading.
                2. A rule for very long and very short books.
                3. A rule for books you did not finish.
                4. The rules written in three lines beside the goal.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Three or four written lines say what counts towards the year's total, including audio, rereads and unfinished books."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write yes or no beside audio, comics, poetry, rereads and children's books"
                - "Decide how a very long book counts"
                - "Decide whether half-read books go on the list"
                - "Put your rules in three lines beside the goal"
            - name: Unread books already at home
              description: |-
                ## Purpose
                Many homes hold months of reading that nobody has opened: gifts, bargains, books lent by friends, samples on a phone. Gathering them in one place costs nothing and fills the first part of your list. You also find the ones you will never read, which can go to someone who will.

                ## Milestones
                1. Every unread book you own, have borrowed or keep on a phone gathered or listed.
                2. The first two pages of each tried.
                3. Three piles made: soon, someday, never.
                4. Borrowed books given a return date.
                5. The never pile passed on.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: research
                output_kind: artifact
                success_criteria: "Every unread book is listed as soon, someday or never, and the never pile has left the shelf or the phone."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Gather every unread book you own or have borrowed"
                - "Read the first two pages of each"
                - "Sort them into soon, someday and never"
                - "Give away the never pile and return anything overdue"
            - name: Library card and everything it opens
              description: |-
                ## Purpose
                In many places a library card is free, and it covers far more than the shelves: ebooks and audiobooks on your phone, reservations, large print, quiet tables. One visit or an online form sets you up for the year. With no public library near you, look for a school, community, workplace or mobile one, or a swap shelf.

                ## Milestones
                1. The nearest library, its hours and what you need to join found.
                2. A card in your hand or a number in your email.
                3. The library's app for ebooks and audiobooks set up, if it has one.
                4. The first loan or reservation made.
                5. The rules on renewals, limits and late returns read.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "You have a working library membership or another free source of books, and the first loan is in your hands or on your phone."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look up your nearest library, its hours and how to join"
                - "Join online or in person"
                - "Ask which app it uses for ebooks and audiobooks"
                - "Borrow one book and reserve another"
                - "Read the rules on renewals, limits and late returns"
            - name: Fixed reading moment in the day
              description: |-
                ## Purpose
                Reading that waits for a free evening waits a long time. Fix it to a moment that already happens, such as the bus, the first cup of tea, the wait outside school or the last ten minutes before the light goes out. The same moment each day does the remembering for you.

                ## Milestones
                1. Three possible moments tried for two days each.
                2. The best one chosen.
                3. The book or headphones left ready at that spot.
                4. The moment kept on at least four days a week for three weeks.

                ## Notes
                If a page in bed sends you to sleep, that is good for your sleep and poor for your total. Keep it, and add a second moment earlier in the day.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "One daily moment has been used for reading on at least four days a week for three weeks."
                cadence: phased
                effort_hours_estimate: "1"
              tasks:
                - "List three moments in your day that could hold ten minutes of reading"
                - "Try each for two days"
                - "Choose one and leave your book or headphones there"
                - "Keep it on four days a week for three weeks"
            - name: Book log on one page
              description: |-
                ## Purpose
                Six months from now you will struggle to remember what you read this month. A log has one line for each book: title, author, dates, format and a few words. It takes a minute to fill in and becomes the best souvenir of the year. Paper is fine; so is a note on your phone.

                ## Milestones
                1. A page or note with columns for title, author, start, finish, format and a few words.
                2. The book you are reading now entered as the first line.
                3. Last year's finished books added at the back, if you have them.
                4. The log kept where you usually read.

                ## Notes
                If you prefer a reading app, look at who can see your list before you add to it, and keep a copy of your own.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A reading log exists with the current book entered, and it is kept where you usually read."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Make a page with columns for title, author, start, finish, format and a few words"
                - "Enter the book you are reading now"
                - "Put the log where you usually read"
                - "Copy in last year's books at the back"
            - name: First list of books for the year
              description: |-
                ## Purpose
                A list saves you from wandering round a library or an app with nothing in mind. Aim for about half of your goal and leave the rest open, so there is space for gifts, moods and sudden finds. Mix easy and demanding, long and short, old and new.

                ## Milestones
                1. Suggestions gathered from friends, a librarian, last year's favourites and your own shelves.
                2. A list covering about half of the goal, with a few short books among the longer ones.
                3. Each marked with where it will come from: own, borrow, library, free online.
                4. The first three put in order.

                ## Notes
                Start from the **Reading queue** template.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A list covering about half the year's goal shows where each book will come from, with the first three in order."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask three people for one book they loved"
                - "Add books from your own shelves and by last year's favourite authors"
                - "Cut the list to about half of your goal"
                - "Mark where each will come from and order the first three"
            - name: Rule for giving up on a book
              description: |-
                ## Purpose
                One dull book can stop a whole reading year, because you feel you must finish it before starting another. A rule settles it in advance: fifty pages, or a tenth of the book, or two weeks without wanting to pick it up. Giving up is how readers make room for books they love.

                ## Milestones
                1. A rule chosen in pages, time or feeling.
                2. The rule written inside your log.
                3. One book given up without guilt.
                4. A maybe-later list for books that came at the wrong time.

                ## Notes
                Books you need for a course or have promised to a group are the exception.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A written rule says when you stop, and it has been used on at least one book."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose your rule, such as fifty pages or two weeks"
                - "Write it inside your log"
                - "Apply it to the book that is boring you now"
                - "Start a maybe-later list for books that came at the wrong time"
            - name: Fifteen minutes of reading a day
              description: |-
                ## Purpose
                Big reading totals are made of ordinary days. Fifteen minutes is short enough to fit round work, children or a bad back, and over a year it comes to about ninety hours. On days when the book is hard, count the minutes and forget the pages.

                ## Milestones
                1. A start date and a daily moment.
                2. Fifteen minutes read on at least twenty days in the first month.
                3. A five-minute version for rough days.
                4. Three months kept up, gaps included.

                ## Notes
                Start from the **Habit tracker** template.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Fifteen minutes of reading or listening happened on at least twenty days in each of three months."
                cadence: rolling
              tasks:
                - "Set up a tracker with one row for reading"
                - "Read or listen for fifteen minutes and tick it off @recurring(daily)"
                - "Do five minutes on rough days and count it"
                - "Look at the month and move the time if it keeps slipping"
            - name: Weekly choice of what to read and when
              description: |-
                ## Purpose
                Reading loses to scrolling when there is no plan for Tuesday night. Five minutes once a week to look ahead, pick the book and name two or three longer slots gives it a fair chance. It is also when you notice that a loan is due.

                ## Milestones
                1. A five-minute slot for choosing each week.
                2. The week's book named, with a lighter one as a spare.
                3. Two or three longer reading slots in the calendar.
                4. Due dates checked.
                5. Eight weeks planned this way.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Eight weekly plans name a book and at least two reading slots, and no loan has gone overdue."
                cadence: rolling
              tasks:
                - "Find a five-minute slot for planning your reading"
                - "Look up the due dates of anything borrowed"
                - "Choose the week's book and two or three longer slots for it @recurring(weekly:sun)"
                - "Keep a lighter book as a spare for tired evenings"
            - name: Monthly log and pace check
              description: |-
                ## Purpose
                Once a month, see where you stand: books finished, pages or minutes, and how far ahead or behind the goal you are. Being behind only tells you to choose shorter books, change the time or lower the number. Ten minutes a month keeps the last weeks of the year calm.

                ## Milestones
                1. The log brought up to date each month.
                2. The running total set beside where the goal says you should be.
                3. One small change chosen when you are well behind or bored.
                4. Six monthly checks done.

                ## Notes
                Start from the **Metrics log** template.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Six monthly checks show the running total against the goal, with any change written beside it."
                cadence: rolling
              tasks:
                - "Work out where your total should be at the end of each month"
                - "Bring the log up to date and compare the total with the goal @recurring(monthly:28)"
                - "Switch to shorter books or a new reading time if you are well behind"
                - "Note the best thing you read this month"
            - name: Next book always waiting
              description: |-
                ## Purpose
                The risky moment is the evening you finish a good book and have nothing to follow it. Keep two or three ready, one light, one longer, one borrowed, and you never have to start from nothing. Library reservations can take weeks, so fill the queue early.

                ## Milestones
                1. Two or three books ready at any time.
                2. Reservations placed about a month ahead.
                3. Titles that people mention kept on one list.
                4. Three months without a gap of more than two days between books.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For three months there has been a next book ready within two days of finishing the last."
                cadence: rolling
              tasks:
                - "Choose two books to follow the one you are reading"
                - "Start one list for titles people mention"
                - "Reserve or borrow next month's books @recurring(monthly:12)"
                - "Put the next book in your bag when you reach the last fifty pages"
            - name: Regular library run
              description: |-
                ## Purpose
                A visit every few weeks keeps fresh books coming and old ones from running late. Pair it with something you do anyway, such as shopping, a class or a walk. If getting there is hard, ask about home delivery, a mobile library or someone who can collect for you.

                ## Milestones
                1. A visit paired with an errand you already run.
                2. Returns and renewals done in one go.
                3. One book chosen on a whim each time.
                4. Another way to borrow found for months when you cannot get there.
                5. Four visits or online sessions done.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Four library visits or online borrowing sessions have happened in four months, with nothing overdue."
                cadence: rolling
              tasks:
                - "Pair the library with an errand you already run"
                - "Return, renew and borrow for the month ahead @recurring(monthly:7)"
                - "Bring back one book you chose only for its cover"
                - "Ask about home delivery or collection by a friend, if you need it"
            - name: Three lines after every finished book
              description: |-
                ## Purpose
                Finished books fade within weeks unless you do something small with them. Three lines straight after the last page, what it was, what stayed with you, who would like it, help to fix it in your memory. They also answer the question of which books were worth your time.

                ## Milestones
                1. Three questions written at the front of the log.
                2. Three lines written within two days of finishing each book.
                3. A simple mark for worth it, fair or not for me.
                4. Ten books recorded this way.

                ## Notes
                If writing is hard, a thirty-second voice note does the same job.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "Ten finished books each have three written lines and a mark for whether they were worth the time."
                cadence: rolling
              tasks:
                - "Write the three questions at the front of your log"
                - "Answer them for the last book you finished"
                - "Choose three simple marks for worth it, fair and not for me"
                - "Do the same within two days of finishing each book"
            - name: Quarterly balance check on the list
              description: |-
                ## Purpose
                Left alone, a reading list slides towards more of the same. Every three months, look at what you have read by type, length, age and where the writers come from, and at how much you enjoyed it. Then choose two books that fill a gap and one that is pure pleasure.

                ## Milestones
                1. The quarter's books sorted by type, length and where the writer comes from.
                2. The most and least enjoyed noted.
                3. Two gaps chosen to fill.
                4. One book picked purely for fun.
                5. The list rewritten for the next three months.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: decision
                success_criteria: "Each quarter has a short note on the mix so far, with two gap-filling books and one treat chosen for the next."
                cadence: cyclic
              tasks:
                - "Sort what you have read so far by type, length and writer"
                - "Mark which books you enjoyed most"
                - "Choose two books that fill a gap and one for pure fun @recurring(quarterly)"
                - "Ask the agent to suggest titles for the gaps you found"
            - name: Long reading hour once a week
              description: |-
                ## Purpose
                Some books need more than ten minutes at a time; you have to sink into them. One longer stretch a week, with the phone elsewhere and a drink beside you, gives demanding books a chance and feels like a small holiday. If an hour alone is impossible, read beside someone else who is reading too.

                ## Milestones
                1. An hour found that is usually free.
                2. The phone out of reach and anyone at home told.
                3. The most demanding book kept for this hour.
                4. Six long sessions held in two months.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Six reading sessions of about an hour have been held in two months."
                cadence: rolling
              tasks:
                - "Choose an hour in the week that is usually quiet"
                - "Tell anyone at home and put the phone away"
                - "Read for one long, unbroken hour @recurring(weekly:sat)"
                - "Save your most demanding book for this time"
            - name: Book for each part of the day
              description: |-
                ## Purpose
                Gripping novels keep you awake and heavy histories send you to sleep, so match the book to the moment. Many people read happily with two or three on the go: something light at bedtime, something in short pieces for queues, something to hear while cooking. When one stalls, the others carry you.

                ## Milestones
                1. Your reading moments listed with the kind of attention each allows.
                2. One book matched to each of two or three moments.
                3. No more than three books open at once.
                4. After a month, the pairings that worked kept.
              priority: low
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Two or three books are matched to different times of day, and a month's trial shows which pairings to keep."
                cadence: phased
                effort_hours_estimate: "1"
              tasks:
                - "List when you read and how tired you usually are"
                - "Match a light book to your most tired time"
                - "Keep a book of short pieces for queues and waiting rooms"
                - "Stop at three open books"
            - name: Choosing books you will finish
              description: |-
                ## Purpose
                Prize lists and other people's favourites are only rough guides to your own taste. A better test takes five minutes: read the first page, one page from the middle, and a cool review as well as a warm one. Your mood this week matters as much as whether the book is good.

                ## Milestones
                1. Five books you loved and three you gave up on listed, with one reason each.
                2. Your own likes written in a line, such as short chapters or a strong sense of place.
                3. The five-minute test used on five books.
                4. More than half of those finished.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "The five-minute test has been used on five books, and one line describes what you tend to enjoy."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "List five books you loved and three you gave up, with a reason for each"
                - "Write one line on what the loved ones share"
                - "Test your next five books on the first page and a middle page"
                - "Check after two months how many you finished"
            - name: Reading in the small gaps of a day
              description: |-
                ## Purpose
                Five minutes here and there sounds useless, and it adds up: queues, kettles, waiting rooms, the wait for a late bus. The skill is having the book within reach and being happy to stop in the middle of a page. Short chapters, poems, essays and audiobooks suit gaps best.

                ## Milestones
                1. The gaps of five minutes or more in one day counted.
                2. A slim book, a reading app or headphones always with you.
                3. Two gaps a day given to reading for a week.
                4. The pages or minutes from gaps added up once.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "For one week, at least two gaps a day went to reading, and the pages or minutes gained were counted."
                cadence: phased
                effort_hours_estimate: "1"
              tasks:
                - "Count the five-minute gaps in an ordinary day"
                - "Put a slim book or a reading app where your hand goes first"
                - "Use two gaps a day for a week"
                - "Add up the pages or minutes you gained"
            - name: Concentration rebuilt a few minutes at a time
              description: |-
                ## Purpose
                If you used to read for hours and now drift after a page, you are in good company, and it often comes back with practice. Start with the length you can manage, even three minutes, with the phone in another room. Add a little every few days, and choose an easy, gripping book to begin.

                ## Milestones
                1. Your present limit measured kindly with a timer.
                2. The phone out of the room for every session.
                3. Two or three minutes added every few days.
                4. Twenty minutes reached on three days in one week, or whatever length suits you.

                ## Notes
                If your concentration has changed suddenly, or the change comes with low mood, poor sleep or a new medicine, mention it to a doctor.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: habit
                success_criteria: "A month of timed sessions shows your unbroken reading time at the start and at the end."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Time how long you can read before your mind wanders"
                - "Put the phone in another room and read for that long"
                - "Add two or three minutes every few days"
                - "Use an easy, gripping book while you practise"
            - name: Long book finished in pieces
              description: |-
                ## Purpose
                That eight-hundred-page novel or big biography is only frightening as a lump. Divided by weeks, it becomes twenty pages a night or a chapter each Sunday, with a lighter book alongside. Finishing one can be the thing you remember about the whole year.

                ## Milestones
                1. One long book chosen because you want it, whatever its reputation.
                2. Its length divided into weekly portions with a finish date.
                3. A list of characters or key people kept on a bookmark.
                4. A lighter book read alongside.
                5. The last page reached, or a decision made at the halfway mark.

                ## Notes
                A film version, a guide or a chat with someone who has read it is fair help, before or after.
              priority: low
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "One book of more than five hundred pages has been finished in weekly portions, or ended on purpose at the halfway mark."
                cadence: phased
                effort_hours_estimate: "25"
              tasks:
                - "Choose one long book you want to read"
                - "Divide it into weekly portions and write a finish date"
                - "Keep names and places on a bookmark as you go"
                - "Decide at halfway whether it is still worth your time"
            - name: Remembering what you read
              description: |-
                ## Purpose
                It is normal to forget most of a book, and a few small acts help more than reading slowly. Close the book at the end of a chapter and say what happened. Mark one line worth keeping, and tell somebody about it within a day. Pulling it from memory is what helps it stick.

                ## Milestones
                1. One chapter a week recalled out loud or on paper before checking.
                2. One line worth keeping copied into the log from each book.
                3. Each book described to someone in two minutes.
                4. An older book from the log recalled after a month, to see what stayed.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Three books have been retold from memory, each with one copied line, and one was recalled again a month later."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Close the book after a chapter and say what happened"
                - "Copy one line worth keeping into your log"
                - "Tell someone about the book in two minutes"
                - "Try to recall it again a month later"
            - name: One genre you usually avoid
              description: |-
                ## Purpose
                Saying I don't read science fiction, or poetry, or history, often rests on one bad book from school. Trying a short, well-loved example of a kind you avoid is a cheap adventure, and once in a while it gives you a new shelf for life. If you still dislike it after one honest try, you know for certain.

                ## Milestones
                1. Two kinds of book you avoid named, with the reason.
                2. A fan or a librarian asked for the best way in.
                3. One short example read or heard.
                4. A verdict written: more, maybe, never.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One book from a kind you usually avoid has been tried for at least fifty pages, with a written verdict."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Name two kinds of book you never read and why"
                - "Ask a fan of one of them for the best short book to begin with"
                - "Read at least fifty pages"
                - "Write your verdict: more, maybe or never"
            - name: Asking a librarian or bookseller for a match
              description: |-
                ## Purpose
                People who work with books enjoy this question, and they can answer it far better with a little help. Tell them two books you enjoyed, one you did not, and what you are in the mood for. There is a good chance you will leave with something you like. It works by email, on chat and at a market stall too.

                ## Milestones
                1. Two loved books, one disliked and a mood written on a card.
                2. One librarian, bookseller or well-read friend asked.
                3. Their suggestion read for at least fifty pages.
                4. The result passed back to them with thanks.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One suggestion from a librarian, bookseller or well-read friend has been tried, and you have told them what you thought."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write down two books you loved, one you did not and your mood"
                - "Ask a librarian, a bookseller or a friend who reads a lot"
                - "Give their suggestion a fair try"
                - "Go back and tell them what you thought"
            - name: Wider mix of voices and places
              description: |-
                ## Purpose
                Look at a year of reading and you may find that the authors come from one or two countries, one language and one age group. A few translated books, older books and writers whose lives differ from yours make the year richer without making it a duty. Three or four out of twelve is enough to notice.

                ## Milestones
                1. The last ten books listed by the writer's country, era and language.
                2. Two gaps that interest you named.
                3. One well-loved book found for each, from someone who knows that kind of writing.
                4. Both read, with a line on what they added.

                ## Notes
                Translation prizes, independent bookshops and libraries in other countries publish good lists to look through.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "The last ten books have been sorted by country, era and language, and two books from a gap have been read."
                cadence: phased
                effort_hours_estimate: "15"
              tasks:
                - "Sort your last ten books by the writer's country, era and language"
                - "Name two gaps you are curious about"
                - "Find one well-loved book for each"
                - "Read them and write one line on what each added"
            - name: Catch-up plan when you fall behind
              description: |-
                ## Purpose
                Illness, exams, a new baby or one enormous book can leave you ten weeks behind by the middle of the year. You have three honest choices: shorter books, more minutes or a lower goal. Reading only for the number, with no pleasure in it, is the one to avoid.

                ## Milestones
                1. The gap worked out in books or hours.
                2. One of the three choices made and written down.
                3. Three short books, novellas, plays or graphic novels picked if you want quick finishes.
                4. A new target for each remaining month.
                5. One month on the new plan completed.

                ## Notes
                Audiobooks can be a quick way back, since they fit round chores and travel.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "The gap is written down, one choice has been made, and a month has been completed on the new plan."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Work out how far behind you are in books or hours"
                - "Choose shorter books, more minutes or a lower goal"
                - "Pick three short books you would enjoy"
                - "Write a new target for each month that is left"
            - name: Choosing paper, screen or audio
              description: |-
                ## Purpose
                Each format wins somewhere. Paper is simple to lend and needs no charging, while a phone or e-reader holds hundreds of books and can enlarge the print. Audio works while you cook, walk or rest your eyes. Trying all three with what you already have tells you which suits which part of your day, before anyone spends money on a device.

                ## Milestones
                1. One week split between paper, screen and audio.
                2. Comfort, cost and how much you remembered noted for each.
                3. A main format and a second one chosen.
                4. Free sources found for both.

                ## Notes
                Before buying an e-reader, borrow one if you can and check that it works with your library.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "All three formats have been tried for at least an hour each, and a main and a second format are written down."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Borrow one title on paper, one for your phone and one in audio"
                - "Use each for at least an hour in the same week"
                - "Note comfort, cost and how much you remember"
                - "Choose a main format and a second one"
            - name: Reading spot with good light
              description: |-
                ## Purpose
                A chair, a lamp and somewhere to put a cup make it easy to stay with a book. If space is short, it can be one end of a bed, a windowsill or a bench outside in dry weather. The aim is a place your body links with a page and not with a screen.

                ## Milestones
                1. A spot chosen for light, quiet and a comfortable back.
                2. A lamp moved, a cushion found and a box for the current books.
                3. Chargers and remote controls moved away.
                4. The spot used ten times.

                ## Notes
                If you strain to see even in good light, book an eye test before buying a brighter lamp.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One reading spot with good light and no charger has been used on ten occasions."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Try three places at home at the time you usually read"
                - "Move a lamp, a cushion and a small box for books to the best one"
                - "Take chargers and remote controls out of reach"
                - "Use the spot for your next ten sessions"
            - name: Books passed on after reading
              description: |-
                ## Purpose
                Books you will not open again are still new to somebody else. Passing them on quickly, to friends, a swap shelf, a charity shop or a school that wants them, keeps your shelves light and starts conversations. Keep the few you love.

                ## Milestones
                1. A small place by the door for books that are leaving.
                2. Somewhere that wants them found, and its rules checked.
                3. A line in the log on who might like each book.
                4. Ten books passed on.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Ten finished books have been passed on, each to a person or a place that wanted it."
                cadence: rolling
              tasks:
                - "Put a box by the door for books that are leaving"
                - "Ask a charity shop, school or swap shelf what they accept"
                - "Empty the box and pass the books on @recurring(monthly:17)"
                - "Write a friend's name beside any book they would enjoy"
            - name: Half-time check on the reading goal
              description: |-
                ## Purpose
                At the middle of the year, sit down with the log, a drink and an hour. You will see which books were worth it, which months worked and whether the number still makes sense. Changing the goal now is good planning, in either direction.

                ## Milestones
                1. The first half's books read through in the log.
                2. The best three and the biggest disappointment marked.
                3. The goal kept, raised or lowered, with a reason.
                4. The list for the second half refreshed.
              priority: medium
              deadlineOffsetDays: 180
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "A half-time note names the best three books so far and says whether the goal is kept, raised or lowered."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Put an hour in the calendar for the middle of your reading year"
                - "Reread your log from the first line"
                - "Mark the best three and the biggest disappointment"
                - "Keep, raise or lower the goal and refresh the list"
            - name: Read-in evening at home
              description: |-
                ## Purpose
                One evening with no television, no phones and something warm to eat can carry you halfway through a book. Do it alone, with family or with friends who each bring their own book and agree to be quiet for two hours. The talking comes afterwards.

                ## Milestones
                1. An evening chosen and anyone invited told the rules.
                2. Simple food ready beforehand.
                3. Phones in a bowl or a drawer for two hours.
                4. At least ninety minutes of reading done.
                5. Half an hour of chat about the books, if you have company.
              priority: low
              deadlineOffsetDays: 60
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One evening included at least ninety minutes of quiet reading with the phones put away."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Pick an evening and invite anyone who would enjoy it"
                - "Get simple food ready beforehand"
                - "Put every phone in a drawer for two hours"
                - "Swap or copy down one good line at the end"
            - name: Books for a trip or a long weekend
              description: |-
                ## Purpose
                Holidays, hospital stays and long waits give you hours to read, if the right book is in the bag. Choose a few days ahead: one easy, one absorbing, one on your phone for delays. A book set where you are going can make the place come alive.

                ## Milestones
                1. Two or three books chosen to suit the trip and your mood.
                2. Loans checked so that nothing falls due while you are away.
                3. One title downloaded for use without a connection.
                4. At least one finished and logged.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "At least one of the chosen books was finished during the trip or weekend and entered in the log."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Choose one easy and one absorbing book for the trip"
                - "Renew or return any loan that falls due while you are away"
                - "Download one title to use offline"
                - "Leave room in the bag for one you find there"
            - name: Final six weeks of the reading challenge
              description: |-
                ## Purpose
                The end of the year can be a happy sprint or a guilty one. With six weeks left, count what remains, choose books you can finish and enjoy, and decide now that missing by one or two is fine. A good book finished a little late is worth more than a thin one rushed for the number.

                ## Milestones
                1. The books left and the weeks left written side by side.
                2. Short, tempting books chosen for the last stretch.
                3. Extra reading time found on quiet days, if you have any.
                4. The final total logged without stretching the rules.
              priority: medium
              deadlineOffsetDays: 340
              frontmatter:
                mode: operating
                output_kind: deliverable
                success_criteria: "The final total is in the log by the last day, counted by the rules you wrote at the start."
                cadence: phased
                effort_hours_estimate: "15"
              tasks:
                - "Count the books and the weeks you have left"
                - "Line up short books you are looking forward to"
                - "Read for an extra ten minutes on most days"
                - "Write the final total without bending your own rules"
            - name: Your five best books of the year
              description: |-
                ## Purpose
                The number matters for a day; the books matter for longer. Choosing five favourites, one regret and one surprise from the log is a pleasant hour. It answers the question behind the whole challenge: which ones were worth the time? Share it, because friends are often looking for something to read.

                ## Milestones
                1. The whole log read through.
                2. Five favourites chosen, with a sentence on each.
                3. One regret and one surprise named.
                4. The list sent to a few friends or put on the wall.
                5. One thing to do differently next year written down.

                ## Notes
                If you read fewer than five, choose the best one or two and say more about them.
              priority: medium
              deadlineOffsetDays: 365
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "A short list of favourites, one regret and one surprise has been shared with at least one person."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read your whole log in one sitting"
                - "Choose five favourites, one regret and one surprise"
                - "Write one sentence on each"
                - "Send the list to a few friends and ask for theirs"
                - "Write one thing to do differently next year"
            - name: First books after years of not reading
              description: |-
                ## Purpose
                School, work, small children or long hours on a phone stop a lot of people reading, and beginning again can feel like being behind. Nobody is marking you. Pick something short and hard to put down, a thriller, a memoir, a graphic novel or a book you loved at fourteen, and let it be easy.

                ## Milestones
                1. Three short, inviting books chosen for fun alone.
                2. One finished, at any speed.
                3. A second one begun within a few days.
                4. What you enjoyed written in a line, to guide the next choice.

                ## Notes
                If reading itself has always been hard, ask a library or adult learning centre what friendly help they offer.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "One short book has been finished and a second one started within six weeks."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Remember a book you enjoyed at any age and what you liked about it"
                - "Choose three books under two hundred and fifty pages"
                - "Try a few pages of each and keep the one that pulls you in"
                - "Start the second within three days of finishing the first"
            - name: Reading challenge on no book money
              description: |-
                ## Purpose
                You can read all year without buying a book. Libraries, swap shelves, friends, school and workplace collections and free websites cover thousands of titles. Project Gutenberg has out-of-copyright books to download, and LibriVox has recordings of many of them read by volunteers, both free.

                ## Milestones
                1. Four free sources listed: a library, a swap shelf, a friend, a website.
                2. The next three months planned from those sources alone.
                3. A small swap started with friends, neighbours or colleagues.
                4. Books you want reserved or put on a gift list.

                ## Notes
                Copyright rules differ between countries, so read the note on the site before you download.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Three months of reading have come entirely from free sources, each noted in the log."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "List four places near you or online that lend or give books free"
                - "Look through Project Gutenberg or LibriVox for three titles you would enjoy"
                - "Ask five people to start a book swap"
                - "Reserve the newer books you want at the library"
            - name: Reading year with a baby or small children
              description: |-
                ## Purpose
                With small children, reading happens in very short pieces and often when you are half asleep. An audiobook while you push the pram or fold the washing, and a slim book in each place you get stuck, keep you a reader. The picture books you read aloud can count too, if your rules say so.

                ## Milestones
                1. A goal set for this year, much smaller than usual or none at all.
                2. One hands-free way to read set up, such as audio.
                3. A short book left in each of two places you get stuck.
                4. One hour a month kept for you and a book, with someone covering if you have help.
                5. Favourite picture books written in the log.

                ## Notes
                Use one earphone only, so that you can hear the child and any traffic.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "At least one book for yourself has been finished every two months, in whatever format worked."
                cadence: rolling
              tasks:
                - "Set a small goal for this year, or none at all"
                - "Set up one way to read with your hands full"
                - "Leave a slim book in two places where you get stuck"
                - "Arrange one hour this month for you and a book @recurring(monthly:21)"
            - name: Shared reading challenge on the kitchen wall
              description: |-
                ## Purpose
                When the whole household fills in one chart, reading becomes something you do together, even with different books. Everyone counts in their own way, picture books, football magazines, recipes or thick novels, towards one shared total. Grandparents and friends far away can join by message.

                ## Milestones
                1. Everyone asked what they would like to count.
                2. One shared target set, with something everyone enjoys at the end of it.
                3. A chart on the wall that every person can reach.
                4. The chart filled in together once a week.
                5. The target reached and celebrated, or made smaller and then reached.

                ## Notes
                Count minutes or sessions if the readers are different ages, so that a toddler and a grandparent count the same.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The shared chart has been filled in weekly for two months, and every person in the household has added to it."
                cadence: rolling
              tasks:
                - "Ask everyone at home what they want to count"
                - "Agree a shared total and a treat that suits the budget"
                - "Draw the chart and hang it within reach"
                - "Fill in the chart together and ask each person about their book @recurring(weekly:fri)"
            - name: Reading for pleasure in a study year
              description: |-
                ## Purpose
                Students read all day and can forget that it is meant to be enjoyable. One small book a month that has nothing to do with the course rests the mind and keeps the habit alive until the exams are over. Short stories, poems and comics are ideal in term time.

                ## Milestones
                1. A goal set low enough for the busiest month.
                2. A list of short, undemanding books for term time and longer ones for breaks.
                3. Ten minutes of reading for pleasure placed after study, away from the desk.
                4. One book a month finished in term.

                ## Notes
                Ask whether your college library keeps a shelf of books for fun.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "One book unrelated to study has been finished in each of three term-time months."
                cadence: rolling
              tasks:
                - "Set a goal you could meet in your busiest month"
                - "List six short books that have nothing to do with your course"
                - "Choose this month's book for pleasure @recurring(monthly:2)"
                - "Enjoy ten minutes of it away from your desk after studying"
            - name: Reading with dyslexia, low vision or tired eyes
              description: |-
                ## Purpose
                Print is only one way in. Audiobooks, large print, coloured backgrounds, wider spacing and text read aloud by a phone all count as reading, and they suit different eyes and brains. Many countries also have a talking book library for people who cannot use ordinary print.

                ## Milestones
                1. Two or three formats tried with the same short text.
                2. Phone or e-reader settings changed: size, spacing, background, read aloud.
                3. The library asked about large print, audio and any talking book service.
                4. A goal set in hours or books that suits the format you chose.
                5. An eye test or a dyslexia assessment looked into if reading hurts or has changed.

                ## Notes
                A sudden change in your sight, such as blur, flashes or missing patches, needs urgent medical help.
              priority: high
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One comfortable format has been chosen after trying at least two, and one book has been finished in it."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Try the same page in large print, on a screen and in audio"
                - "Change the size, spacing and background on your phone or e-reader"
                - "Ask your library about audio, large print and talking books"
                - "Book an eye test if reading tires or hurts your eyes"
                - "Finish one book in the format that felt easiest"
            - name: Reading on shifts and long commutes
              description: |-
                ## Purpose
                Broken sleep and changing hours make a nightly chapter impossible, but journeys and breaks come with every shift. Load a phone or pack a slim book before the week starts, and use audio when you are too tired to look at a page. A light book is best for the day after nights.

                ## Milestones
                1. Journeys and breaks that could hold reading marked on the rota.
                2. Two titles downloaded or packed for each stretch of shifts.
                3. A rule made for listening safely while travelling.
                4. A light book kept for days after nights.
                5. Two rotas completed with the log up to date.

                ## Notes
                If you drive, use audio at a volume that lets you hear the road. If you cycle or walk beside traffic, keep your ears free.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Over two rotas, at least half of the journeys or breaks included reading or listening, with the log up to date."
                cadence: rolling
              tasks:
                - "Mark the journeys and breaks on your rota that could hold reading"
                - "Load or pack the titles for next month's shifts @recurring(monthly:25)"
                - "Keep a light book for the day after nights"
                - "Write your rule for listening safely while travelling"
            - name: Reading through a hard time
              description: |-
                ## Purpose
                Grief, illness or heartbreak can empty a page of meaning. You read the same line five times and nothing goes in. Many people find this, and it often eases with time. Put the goal away and read what comforts you: old favourites, poems, children's books, recipes, or a voice reading to you in the dark.

                ## Milestones
                1. The yearly goal paused without apology.
                2. Three comforting books or recordings chosen, most of them old friends.
                3. One person asked to read to you or beside you.
                4. The log picked up again only when you missed it.

                ## Notes
                If you cannot sleep, eat or cope for weeks, or you feel hopeless, speak to a doctor or someone you trust. If you are in danger or thinking of harming yourself, call your local emergency number or a crisis line now.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "The goal is paused in writing, and three comforting books or recordings are within reach."
                cadence: phased
                effort_hours_estimate: "2"
              tasks:
                - "Write paused beside your goal, with no end date"
                - "Gather three comforting books, poems or recordings"
                - "Ask someone to read to you or sit and read beside you"
                - "Pick up the log again only when you miss it"
            - name: Reading year in later life
              description: |-
                ## Purpose
                Retirement can bring the long afternoons you always wanted, and tired eyes or heavy books can spoil them. Light formats, a good lamp, shorter sessions and a group to talk with make a big reading year possible. It is also a chance to return to books you were too young for the first time.

                ## Milestones
                1. A goal set by enjoyment, with rereads counted.
                2. Large print, audio or an e-reader tried if holding or seeing a book is hard.
                3. A reading group or a reading friend found, in person or by phone.
                4. One conversation about books each month.
                5. A short list of books to give to younger relatives or friends.

                ## Notes
                If holding a book hurts, ask a library or an occupational therapist about book stands and lighter editions.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "A reading friend or group has met monthly for three months, and the log shows at least one reread."
                cadence: rolling
              tasks:
                - "List five books you would like to read again"
                - "Try one in large print, in audio or on a lighter device"
                - "Ask the library about reading groups in the daytime"
                - "Talk about a book with your group or a reading friend @recurring(monthly:9)"
            - name: Buddy read with a friend
              description: |-
                ## Purpose
                Reading the same book as somebody else, a few chapters a week, gives you a reason to keep going and someone to be outraged with. It works by message between two countries as well as over a cup of tea. Choose a friend who reads at about your pace.

                ## Milestones
                1. One friend and one book agreed.
                2. The book divided into weekly parts.
                3. A weekly message or call, with nothing given away beyond the agreed chapter.
                4. The ending talked over properly.
                5. A second book chosen by the other person.

                ## Notes
                If your friend drops out, finish at your own pace and tell them what they missed.
              priority: low
              frontmatter:
                mode: operating
                output_kind: event-completion
                success_criteria: "One book has been finished together in weekly parts, with a conversation about the ending."
                cadence: rolling
              tasks:
                - "Ask a friend to read one book with you"
                - "Agree weekly parts you can both manage"
                - "Send your thoughts on this week's chapters to your reading friend @recurring(weekly:wed)"
                - "Set a time to talk about the ending"
            - name: Reading challenge for a club, class or workplace
              description: |-
                ## Purpose
                Shared challenges with a light touch can get a whole group swapping books. Keep it open to every kind of reading, count one total for everybody and leave out any ranking of who read most. Your part is a start date, a board or a chat group, and a monthly nudge.

                ## Milestones
                1. Permission and a place for the list or board.
                2. Simple rules that welcome audio, comics, short books and other languages.
                3. A group target that everyone's reading adds to.
                4. A monthly update with two or three mini reviews.
                5. A swap table to mark the end.

                ## Notes
                Taking part should be a choice. Some people read slowly, or not at all, and may not want to say why.
              priority: low
              frontmatter:
                mode: service
                output_kind: event-completion
                success_criteria: "At least eight people have added books to the shared total over three months, with a closing swap."
                cadence: rolling
              tasks:
                - "Ask five people if they would join and what would put them off"
                - "Write rules that welcome audio, comics and other languages"
                - "Set a group target and a start date"
                - "Send a group update with two or three mini reviews @recurring(monthly:20)"
                - "Hold a book swap at the end"
            - name: Themed reading year
              description: |-
                ## Purpose
                After a few years of counting, a theme can be more satisfying than a bigger number. It might be one writer from first book to last, novels by poets, your own town, the sea or a single decade. A thread through eight or ten books lets each one talk to the next. Keep a few free choices for when you need air.

                ## Milestones
                1. Three themes tested with a short list each.
                2. One chosen, with eight to ten titles you can get hold of.
                3. An order that begins with the most inviting.
                4. A quarterly note on what the books say to each other.
                5. A page or a chat at the end on what you found.
              priority: low
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "At least six books on one theme have been read, with a one-page note on what they add up to."
                cadence: cyclic
              tasks:
                - "Write three themes you could enjoy for a year"
                - "Make a short list for each and see which excites you"
                - "Check that you can borrow most of the titles"
                - "Choose one theme and begin with its most inviting book"
                - "Write a few lines on how the books connect @recurring(quarterly)"
            - name: Three books chosen for someone else
              description: |-
                ## Purpose
                Matching a person with a book is a skill and a kindness. Think of a teenager who says books are boring, a friend in hospital or a neighbour with long evenings, and choose three that suit them, whatever your own taste. Lend or borrow; there is no need to buy.

                ## Milestones
                1. One person chosen and asked about films, hobbies and mood.
                2. Three different books found, one of them very easy.
                3. A line with each on why you thought of them.
                4. The offer made lightly, with no test afterwards.
                5. What they enjoyed noted for next time.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "One person has received three suggestions chosen for them and has tried at least one."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Ask them what films, hobbies or stories they enjoy"
                - "Find three books that fit, one of them very easy"
                - "Write a line with each on why you thought of them"
                - "Ask later what they liked and leave it there"
            - name: Several years of your reading log compared
              description: |-
                ## Purpose
                Your logs from several years hold a small history of you: the year of crime novels, the year you barely read, the year one writer took over. Side by side, they show how many books suit your life and what kind of year makes you read. Use that to set the next goal, and to forgive the thin years.

                ## Milestones
                1. Every log, list or library record you can find gathered.
                2. Totals, favourites and formats put in one table.
                3. What was happening in life during the best and thinnest years noted.
                4. Three things that help you read written down.
                5. Next year's goal set from the evidence.

                ## Notes
                Two years is enough to begin. Library accounts and old messages to friends can fill some of the gaps.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A table compares at least two years of reading, with three things that help you read and a goal based on them."
                cadence: cyclic
              tasks:
                - "Gather every log, list and library record you can find"
                - "Put totals, favourites and formats into one table"
                - "Ask the agent to describe any patterns across the years"
                - "List three things that helped you read"
                - "Compare this year's log with earlier ones and set the next goal @recurring(yearly)"
---

# Yearly Reading Challenge

This area is for anyone who would like to read more this year, from people who finish fifty books to people who have not finished one since school. It starts with small wins that cost nothing (ten pages today, a goal that fits, a library card, a log and a first list), then sets up the daily minutes and monthly checks that carry a year along, the skills of choosing, concentrating and remembering, and the decisions about format, variety and falling behind. After that come the landmarks of the year, plans for particular lives such as small children, study, shifts, low vision, hard times and later life, and ideas for experienced readers who want a theme, a partner or a group.

What repeats is fifteen minutes of reading a day, a weekly choice of book and time, a monthly log check and library run, a quarterly look at the mix and a yearly comparison. The Reading queue, Habit tracker and Metrics log templates pair with the projects that name them. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
