---
id: customer-success.help-centre-knowledge-base
name: Help Centre Knowledge Base
description: "Help articles customers can find and follow: start with the questions you answer most, write in plain steps, keep pages true and learn from what people search for."
category: business
version: 1.0.0
tags: [customer-success, help-centre-knowledge-base, small-business, team, knowledge-worker, help-articles, faq, support-content, team-plan]
author: Aurum Technology
starter_structure:
  templates:
    - content-pipeline
    - feedback-themes
    - metrics-log
    - purchase-decision
    - portfolio-piece
  pillars:
    - name: Customer Success & Support
      emoji: "🎧"
      description: "Keeping customers successful and staying: onboarding and adoption, support operations, account health and renewals, help content, feedback loops, escalations and customer advocacy."
      pillarFrontmatter:
        review_cadence: monthly
      areas:
        - name: Help Centre Knowledge Base
          description: "Writing, organising and maintaining help articles, guides and videos so customers can answer their own questions accurately."
          projects:
            - name: Ten questions customers ask most
              description: |-
                ## Purpose
                Your inbox already knows what your help pages should say. Reading back through the last fifty messages, calls or comments and counting the questions gives you a list of ten that comes from real people, not from guesses.

                ## Milestones
                1. The last fifty or so messages, calls and comments looked through.
                2. Questions counted and put in order.
                3. The top ten written in customers' own words.
                4. The list shared with anyone else who answers customers.

                ## Notes
                If you have few messages yet, ask three customers or friends what confused them.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A ranked list of ten real customer questions, in customers' own words, is written down."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read back through your last fifty customer messages"
                - "Tally each question as it appears"
                - "Write the top ten in the words customers used"
                - "Ask a colleague who answers customers what you missed"
            - name: First help article in half an hour
              description: |-
                ## Purpose
                One finished answer is worth more than a plan for a hundred. Take the top question, write the answer as you would in a friendly email, put the steps in order and publish it or send it the same day.

                ## Milestones
                1. One question chosen from the top of the list.
                2. The answer written in steps, with the result described.
                3. The page read once by someone else.
                4. The article published or sent to a customer.

                ## Notes
                A plain page on your website or a shared document is good enough to start.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One article answers a real customer question in clear steps and has been read by at least one customer."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Take the top question from your list"
                - "Write the answer as if you were emailing a friend"
                - "Put the steps in order and say what the customer should see at the end"
                - "Publish it or send it to the next person who asks"
            - name: Same layout for every article
              description: |-
                ## Purpose
                Readers in trouble want to know where to look without thinking. A fixed order, with the question as the title, the short answer first, then the steps, then what to do if it did not work, lets them find their place in seconds.

                ## Milestones
                1. A five-part layout written.
                2. Two articles moved into it.
                3. The short answer visible first on a phone screen.
                4. A blank copy saved for the next writer.

                ## Notes
                End every article with a way to reach a person.
              priority: medium
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Two published articles follow the same five-part layout, and a blank copy is saved."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Set out five parts: question, short answer, steps, if it did not work, contact"
                - "Rework your first article to fit the layout"
                - "Check that the short answer shows first on a phone"
                - "Save a blank copy for next time"
            - name: Article tested by someone who has never seen it
              description: |-
                ## Purpose
                You know your product too well to judge your own help page. Spend ten minutes watching a friend, a relative or a new customer try to follow it, without helping. You will see which step is missing.

                ## Milestones
                1. A tester found who does not know the product.
                2. The task tried using only the article.
                3. Each stop, guess or wrong turn noted.
                4. The article fixed and published again.

                ## Notes
                Tell them you are testing the page, not them.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Someone new to the product finished the task using only the article, after at least one correction."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask someone who has never used the product to follow the article"
                - "Watch quietly and note where they stop"
                - "Ask what they expected to see at that point"
                - "Fix the step that caused the most trouble"
            - name: Clear ways to reach a person
              description: |-
                ## Purpose
                Help pages that hide the contact details can make people angry, and angry people leave. One page that lists how to reach you, when you answer and how long it usually takes builds trust, even if you only reply twice a day.

                ## Milestones
                1. Every contact route listed, with hours and time zone.
                2. An honest reply time stated.
                3. What to have ready, such as an order number, explained.
                4. The page linked from every article.

                ## Notes
                If a customer might ever contact you while in danger, say clearly that they should call the local emergency number instead.
              priority: high
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A contact page shows every route, opening hours and an honest reply time, and is linked from every article."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List every way a customer can reach you"
                - "Write your hours and your usual reply time"
                - "Say what to have ready before getting in touch"
                - "Add a link to this page at the end of each article"
                - "Check that hours and contact details are still right @recurring(quarterly)"
            - name: Titles in customers' own words
              description: |-
                ## Purpose
                Customers do not search for 'account credential recovery'. They type 'forgot password'. Renaming articles with the words people use, as a question or a short action, helps them see straight away that the page is for them.

                ## Milestones
                1. Every title compared with real customer messages.
                2. Company words and product nicknames removed.
                3. Titles kept to about ten words or fewer.
                4. Three people able to say what each page covers.

                ## Notes
                If people use two words for the same thing, put one in the title and the other in the first line.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every article title uses words found in real customer messages, and three people could say what each page covers."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read each title beside a real customer message"
                - "Rewrite titles as a question or a short action"
                - "Put any second common word in the first line"
                - "Ask three people what they would expect to find on each page"
            - name: Free home for your first articles
              description: |-
                ## Purpose
                Five articles do not need special software. A page on the website you already have, a shared document that anyone can open or the help section in your shop platform will do while you learn what customers need.

                ## Milestones
                1. Two options that you already have compared.
                2. One chosen and set up.
                3. Articles readable on a phone without logging in.
                4. A short link that is easy to share.

                ## Notes
                Check that visitors cannot edit a shared document, and that it shows nothing private.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Your first articles live at one link that opens on a phone without a login, and nobody outside can edit them."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List places you already have where a page could live"
                - "Put one article there and open it on a phone"
                - "Check that visitors can read it but not change it"
                - "Keep the link somewhere you can reach it quickly"
            - name: Links to help where customers already look
              description: |-
                ## Purpose
                An article nobody knows about answers nobody. Adding the link to your email signature, order messages, receipts and social profiles puts help in front of people at the moment they need it.

                ## Milestones
                1. The four or five places customers look listed.
                2. The right article linked from each.
                3. Links tested on a phone.
                4. Replies to common questions sent with a link and one friendly line.

                ## Notes
                Answer the question in a sentence first, then give the link. A link alone can feel like a closed door.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "At least four places where customers look now link to the right article, and every link has been tested."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "List where customers look when they are stuck"
                - "Add the most useful link to your email signature"
                - "Put help links in order and delivery messages"
                - "Test each link on a phone"
            - name: Tone and word list for help writing
              description: |-
                ## Purpose
                When three people write help pages, customers can feel they are reading three different companies. One page that says how you sound, which word you use for each thing and what you never say keeps the writing steady and makes it quicker.

                ## Milestones
                1. Five rules on tone, each with an example.
                2. A list of the words you use for parts, buttons and services.
                3. Words to avoid, with a better one beside each.
                4. Three articles checked against the page.

                ## Notes
                Aim for calm and kind. Jokes wear thin when someone is stuck.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page guide lists tone rules, chosen words and words to avoid, and three articles have been checked against it."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write five short rules on how your help should sound"
                - "Choose one name for each part or service and list it"
                - "Write better words beside the ones to avoid"
                - "Check three articles against the page"
            - name: Topics customers recognise
              description: |-
                ## Purpose
                Folders named after your departments make sense only to you. Grouping articles by what customers are trying to do, such as order, set up, pay, change or fix, helps people who browse instead of search.

                ## Milestones
                1. Every article title written on its own slip of paper.
                2. Two people outside the team asked to sort them.
                3. Five to eight topics named in plain words.
                4. Each article placed in one main topic.

                ## Notes
                If a page seems to belong in two places, keep one copy and link to it from the other.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Articles are grouped in five to eight plainly named topics that two people outside the team helped to sort."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write each article title on a slip of paper"
                - "Ask two people to sort the slips into groups"
                - "Name each group in plain words"
                - "Move the articles into the new topics"
            - name: First twenty articles planned
              description: |-
                ## Purpose
                Twenty good articles can cover a large share of what a small business is asked. Planning them in order of how often each question comes up, with a writer and a checker for each, gets the useful ones out first.

                ## Milestones
                1. Twenty questions listed in order of how often they are asked.
                2. A writer and a checker named for each.
                3. The first ten published.
                4. All twenty published and linked.

                ## Notes
                Start from the **Content pipeline** template. Stop at twenty and see what customers still ask before you plan more.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: deliverable
                success_criteria: "Twenty articles that answer the most common questions are published, each checked by someone who knows the answer."
                cadence: phased
                effort_hours_estimate: "12"
              tasks:
                - "Put the twenty most common questions in order"
                - "Give each one a writer and a checker"
                - "Write the first three this week"
                - "Mark each article as planned, drafted, checked or live"
            - name: Safety, health and money pages approved by an expert
              description: |-
                ## Purpose
                Wrong advice about a battery, an allergy, a medicine or a payment can do real harm. Any page on those subjects needs a named expert to approve it, official guidance to point to and a clear line on when to get help.

                ## Milestones
                1. Every page with a safety, health, legal or money risk listed.
                2. A qualified person named to approve each.
                3. Official sources linked.
                4. Emergency advice placed at the top.
                5. A yearly check planned.

                ## Notes
                If nobody qualified can approve a page, take it down and point customers to the official source instead.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every help page with a safety, health, legal or money risk shows a qualified approver and a date from the last year."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Find the pages where a mistake could hurt someone"
                - "Ask a qualified person to approve each one"
                - "Link to the maker's or regulator's own guidance"
                - "Take down any page that nobody qualified will approve"
                - "Have the risky pages approved again @recurring(yearly)"
            - name: One article a week from the inbox
              description: |-
                ## Purpose
                The best time to write an article is the second time you answer the same question. Turning one reply into a page each week keeps the help centre growing from real needs, in about an hour, without a big project.

                ## Milestones
                1. A weekly hour in the diary.
                2. One sent reply chosen each week.
                3. Private details removed before publishing.
                4. Eight weeks completed.

                ## Notes
                If nothing new came up, improve an old article instead.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Eight articles in eight weeks were made from real replies, with all customer details removed."
                cadence: rolling
              tasks:
                - "Mark good replies as you send them"
                - "Set aside one hour a week for writing"
                - "Turn one good reply into an article @recurring(weekly:tue)"
                - "Remove names, order numbers and other private details"
            - name: Weekly look at searches that found nothing
              description: |-
                ## Purpose
                When someone searches your help pages and gets nothing, they have told you what to write next. Five minutes a week with that list shows you missing articles and words you have not used.

                ## Milestones
                1. The list of failed searches found in your help tool, or another signal chosen.
                2. Each one marked as missing page, different word or not ours.
                3. Customers' own words added to existing articles.
                4. Missing pages added to the writing list.

                ## Notes
                If your tool does not record searches, ask customers what they looked for first when they write in.
              priority: high
              frontmatter:
                mode: research
                output_kind: habit
                success_criteria: "For two months, failed searches were read weekly, and each was answered with a new word, a new page or a reason."
                cadence: rolling
              tasks:
                - "Find out whether your help tool records searches"
                - "Read the searches that found nothing @recurring(weekly:mon)"
                - "Add the word customers used to the right article"
                - "Put missing topics on the writing list"
            - name: Monthly check of the ten most read pages
              description: |-
                ## Purpose
                Busy pages matter most, because a mistake on one of them reaches many people. Reading the ten most visited from top to bottom once a month, as if you were a customer, keeps the important ones right.

                ## Milestones
                1. The ten most visited pages listed.
                2. Each one followed step by step on the real product or website.
                3. Errors fixed the same day.
                4. Three months completed.

                ## Notes
                If you cannot see visit numbers, choose the ten you send most often.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For three months, the ten most read pages were followed step by step, and each error was fixed the same day."
                cadence: rolling
              tasks:
                - "List your ten most visited or most sent pages"
                - "Follow the ten busiest pages as if you were a customer @recurring(monthly:7)"
                - "Correct anything that no longer matches"
                - "Write the date you checked each one"
            - name: Owner and review date on every article
              description: |-
                ## Purpose
                Help pages go out of date quietly, one changed button at a time. An owner and a review date on each, kept where your team can see them, means there is always someone whose job it is to notice.

                ## Milestones
                1. An owner and a review date for each article.
                2. Shorter gaps for prices, policies and anything that changes often.
                3. A list of what is due each month.
                4. No article overdue by more than a month.

                ## Notes
                In a one-person business, every page is yours, so spread the dates across the year.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every article has an owner and a review date, and none is more than a month overdue."
                cadence: rolling
              tasks:
                - "Make a list of articles with owner and review date"
                - "Give pages on prices and policies the earliest dates"
                - "Check the articles due for review this month @recurring(monthly:22)"
                - "Show customers the date a page was last checked"
            - name: Was this helpful answers put to use
              description: |-
                ## Purpose
                A thumbs down tells you something is wrong but not what. Adding one optional question, such as what they were looking for, and reading the answers every month turns a score into a list of fixes.

                ## Milestones
                1. A simple yes or no question on each article.
                2. One optional box for a comment.
                3. Comments grouped into themes each month.
                4. The three lowest pages improved.

                ## Notes
                Start from the **Feedback themes** template. Some people press no because they dislike the policy, not the page. Note those separately.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Three months of ratings and comments were grouped into themes, and the three lowest-rated articles were improved."
                cadence: rolling
              tasks:
                - "Add a yes or no question to the end of each article"
                - "Ask one optional question about what was missing"
                - "Group the month's comments into themes @recurring(monthly:14)"
                - "Rewrite the page with the most unhappy readers"
            - name: Broken links and old pictures sweep
              description: |-
                ## Purpose
                Dead links and pictures of last year's screens make a reader doubt everything else on the page. A sweep each quarter, with a link checker and a quick look at every picture, takes an hour or two and keeps that trust.

                ## Milestones
                1. All links tested.
                2. Dead links fixed or removed.
                3. Pictures that no longer match replaced or deleted.
                4. A note made of which pages change most.

                ## Notes
                Fewer pictures mean less to fix. Remove any that only decorate.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "In the last three months, every link was tested and every out-of-date picture was replaced or removed."
                cadence: cyclic
              tasks:
                - "Find a link checker you trust, or click through by hand"
                - "Test every link and picture in the help pages @recurring(quarterly)"
                - "Replace pictures that no longer match"
                - "Note which pages go out of date fastest"
            - name: Articles updated before each change goes live
              description: |-
                ## Purpose
                Little fills an inbox faster than a change your help pages do not mention. Ask each month what is about to change in prices, products, opening hours or screens. Update the pages first, and customers find the new answer on day one.

                ## Milestones
                1. A person or list that tells you about coming changes.
                2. Articles touched by each change marked.
                3. New versions written and waiting.
                4. Updates published at the same time as the change.

                ## Notes
                Ask for help pages to be a line on the launch checklist, so nobody has to remember.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For the last three changes, every affected article was updated on or before the day the change went live."
                cadence: rolling
              tasks:
                - "Find out who knows first about changes to prices, products or hours"
                - "Add help pages to the checklist for any change"
                - "Ask what will change next month and which articles it touches @recurring(monthly:25)"
                - "Publish the new version on the day of the change"
            - name: Quick flag from people who answer customers
              description: |-
                ## Purpose
                The people on the phone, at the counter or in the chat hear about gaps first. Giving them a one-line way to say 'we need a page on this', and answering every flag each week, brings the help centre closer to real life.

                ## Milestones
                1. One simple way to flag a gap or an error.
                2. Everyone who talks to customers shown how.
                3. Flags answered weekly.
                4. Helpers credited when a page goes live.

                ## Notes
                If you work alone, keep a running note on your phone and flag things to yourself.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "For two months, every flag from the team was answered within a week, and at least four led to a new or better page."
                cadence: rolling
              tasks:
                - "Choose one place where anyone can flag a gap"
                - "Show everyone who talks to customers how to use it"
                - "Answer the week's flags and pick one to act on @recurring(weekly:thu)"
                - "Tell the person when their page is live"
            - name: Quarterly tidy of double and dead pages
              description: |-
                ## Purpose
                Two pages that answer the same question in different ways are worse than one average page. Every few months, join the doubles, retire what nobody needs and send old links to the right place, so everyone sees one answer.

                ## Milestones
                1. Pages covering the same question found.
                2. The best version kept and the others joined to it.
                3. Old addresses pointed to the new page.
                4. The number of pages written down before and after.

                ## Notes
                Before you delete a page, check whether it is linked from emails, packaging or leaflets.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "No question has two competing answers, retired pages point to the right place, and the page count was recorded."
                cadence: cyclic
              tasks:
                - "Search for two or three common questions and count the answers"
                - "Join doubles and retire dead pages @recurring(quarterly)"
                - "Point old links to the page you kept"
                - "Look at leaflets and emails for links to retired pages"
            - name: Help centre numbers on one page
              description: |-
                ## Purpose
                Page views alone say little. Four numbers give a fairer picture: how many people read help, how many searches found nothing, how many rated a page helpful and how many still had to contact you. They fit on one line a month.

                ## Milestones
                1. Four numbers chosen and explained in plain words.
                2. Starting figures written.
                3. One line added each month.
                4. One decision made from the trend.

                ## Notes
                Start from the **Metrics log** template. A rise in messages is not always bad news. It can mean you have more customers.
              priority: low
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "Four measures have been recorded for at least three months, and one decision was made from them."
                cadence: rolling
              tasks:
                - "Choose four numbers you can really get"
                - "Write down this month's figures as a starting point"
                - "Add a line to the help centre numbers @recurring(monthly:3)"
                - "Write one sentence on what the trend tells you"
            - name: Steps a tired person can follow
              description: |-
                ## Purpose
                People may read your help page late at night, on a small screen, already annoyed. Write for that reader, with one action in each step, the exact words on the button and what should happen next. The page will then work for everyone else too.

                ## Milestones
                1. One article rewritten with one action in each step.
                2. Button and label names matched exactly.
                3. The expected result added after the key steps.
                4. The page read aloud without a stumble.

                ## Notes
                Put any warning before the step it belongs to, never after.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Two articles have one action in each step, exact button names and the expected result after each key step."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Read one article aloud and mark where you stumble"
                - "Split steps that hold two actions"
                - "Copy button names exactly as they appear"
                - "Add what the reader should see after the key steps"
            - name: Fault-finding pages that start with the symptom
              description: |-
                ## Purpose
                A customer knows that 'the light is blinking red', not that the sensor has failed. Learning to start from what they can see, then offering the quickest and safest checks first, helps many people fix things without waiting for you.

                ## Milestones
                1. Five common problems described as customers see them.
                2. Checks put in order: quick, safe and likely first.
                3. A clear point where the reader should stop and contact you.
                4. One page tested on a real problem.

                ## Notes
                Never ask customers to open electrical, gas or sealed parts. Send them to a qualified person and to the maker's instructions.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: artifact
                success_criteria: "Five fault-finding pages start from what the customer sees, list safe checks in order and say when to stop and get help."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Write five problems in the words customers use"
                - "List the checks you would try, quickest and safest first"
                - "Mark the point where they should stop and contact you"
                - "Try one page with a colleague who pretends to have the problem"
            - name: Pictures that stay useful
              description: |-
                ## Purpose
                Screenshots age quickly and are no help to someone who cannot see them. Learning when a picture helps, how to crop it and how to describe it in words keeps pages light and fair to every reader.

                ## Milestones
                1. Pictures that add nothing removed from five pages.
                2. Useful ones cropped close, with one clear marker.
                3. Every picture described in words for screen readers.
                4. Private details hidden.

                ## Notes
                If the steps make no sense without the picture, the steps need work.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Five pages have only useful pictures, each cropped, marked and described in words, with no private details showing."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Look at five pages and remove pictures that only decorate"
                - "Crop the rest so one thing stands out"
                - "Write a short description for each picture"
                - "Check for names, emails and order details"
            - name: Short how-to videos filmed on a phone
              description: |-
                ## Purpose
                Some things, like fitting a strap or folding a chair, are quicker to watch than to read. A steady phone, daylight and a script of five lines are enough for a useful minute of video, with captions for people who watch without sound.

                ## Milestones
                1. One task chosen that words struggle to explain.
                2. A five-line script written.
                3. A video of about a minute filmed, with captions.
                4. The written steps kept beside it.

                ## Notes
                Show safe use only, and get agreement from anyone who appears.
              priority: low
              frontmatter:
                mode: learning
                output_kind: artifact
                success_criteria: "One captioned video of about a minute sits beside its written steps, and a customer has used it."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Choose one task that is hard to explain in words"
                - "Write a script of five short lines"
                - "Film it in daylight with the phone held steady"
                - "Add captions and read them through for mistakes"
            - name: Help pages everyone can use
              description: |-
                ## Purpose
                Some customers use a screen reader, large text, a keyboard instead of a mouse or a very old phone. Learning a few basics, such as real headings, clear link words, strong contrast and captions, opens your help to people who are too often shut out.

                ## Milestones
                1. Three pages checked against a recognised accessibility guide.
                2. Headings, links and lists built properly.
                3. Colour never used as the only signal.
                4. One page tried by someone who uses a screen reader or large text.

                ## Notes
                The international Web Content Accessibility Guidelines are a good starting point. Some places require accessible websites by law, so ask an adviser what applies to you.
              priority: high
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Three help pages were checked against a recognised accessibility guide, the problems were fixed, and a real user tried one."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Open one page with the text size at its largest"
                - "Move through the page using only the keyboard"
                - "Change links that say click here into words that say where they go"
                - "Ask someone who uses a screen reader to try one page"
            - name: Plain language edit of five articles
              description: |-
                ## Purpose
                Long sentences and office words slow down every reader and stop some altogether. Editing five old articles by cutting about a third of the words is a practical way to learn clear writing, and customers feel the difference at once.

                ## Milestones
                1. Five articles chosen, with their word counts noted.
                2. About a third of the words cut from each.
                3. Everyday words used in place of formal ones.
                4. Someone outside the team able to explain each page back.

                ## Notes
                Cut the introduction first. Readers who are stuck rarely need it. Leave safety warnings and legal wording as they are until the person responsible agrees to a change.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Five articles are about a third shorter, and a person outside the team could explain each one back."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Choose five wordy articles and note their length"
                - "Cut the first paragraph and see if anything is lost"
                - "Swap formal words for everyday ones"
                - "Ask someone outside the team to explain the page back"
            - name: Honest pages on refunds, delivery and cancelling
              description: |-
                ## Purpose
                Unclear pages about money and dates cause real anger. Explain in plain words what customers can expect, how long it takes and why the rule exists, with a worked example. It prevents arguments and shows you have nothing to hide.

                ## Milestones
                1. Pages for refunds, delivery and cancelling written in plain words.
                2. One worked example on each.
                3. The wording checked against your official terms.
                4. Advice taken on anything unclear.

                ## Notes
                In many places customers have legal rights that your policy cannot remove. Check the consumer rules where you sell, and ask a legal adviser if you are unsure.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Pages on refunds, delivery and cancelling match your official terms, each with an example, and were checked against local consumer rules."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Read your official terms and list what customers ask about"
                - "Write each rule in one plain sentence with an example"
                - "Ask a legal adviser about anything you are unsure of"
                - "Compare the policy pages with your terms and local consumer rules @recurring(yearly)"
            - name: Search that finds the right page
              description: |-
                ## Purpose
                Customers type two or three words, often misspelt, and judge your whole help centre by the first result. Learning how your tool uses titles, tags and common words lets you lift the right page to the top without writing anything new.

                ## Milestones
                1. Twenty real searches tried and scored.
                2. Common misspellings and other words added.
                3. Titles and first lines improved where the wrong page came first.
                4. The same twenty searches tried again.

                ## Notes
                If your site has no search, a clear list of topics on one page will do for a small set.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Twenty real searches were scored twice, and more of them brought up the right page first the second time."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Collect twenty searches or phrases customers really use"
                - "Try each one and note whether the right page comes first"
                - "Add missing words to titles, first lines or tags"
                - "Run the twenty searches again and compare"
            - name: Getting the answer from the person who knows
              description: |-
                ## Purpose
                The answer often sits in the head of a busy engineer, baker or driver. Learning to ask short, specific questions, take notes and send back a draft for a quick yes or no gets you an accurate article without taking up their day.

                ## Milestones
                1. Five questions prepared before the talk.
                2. A talk of fifteen minutes or less.
                3. A draft sent back within two days.
                4. The expert's corrections added and their help acknowledged.

                ## Notes
                Ask what people usually get wrong. The reply is often the most useful line in the article.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Two articles were written from fifteen-minute talks and confirmed as correct by the person who knows."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write five short questions before you ask for time"
                - "Keep the talk to fifteen minutes"
                - "Send a draft and ask for a yes, a no or a change"
                - "Thank them and show them the finished page"
            - name: Help centre tool decision
              description: |-
                ## Purpose
                Once a simple page feels crowded, help software can add search, ratings and easier editing. Compare two or three tools against what you need, and check how to get your articles out again. It saves a painful move later.

                ## Milestones
                1. Needs written in two lists: must have and nice to have.
                2. Two or three tools tried with the same five articles.
                3. Yearly cost worked out for the team you expect to have.
                4. A way to export every article confirmed.
                5. A decision recorded with reasons.

                ## Notes
                Start from the **Purchase decision** template. Staying where you are is a real option too.
              priority: medium
              deadlineOffsetDays: 90
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A written decision names the chosen tool or the reason to wait, the yearly cost and how articles can be exported."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "List what your present pages cannot do"
                - "Try two or three tools with the same five articles"
                - "Work out the yearly cost, with extra users included"
                - "Test getting your articles out again"
            - name: Front page that answers in one click
              description: |-
                ## Purpose
                Visitors arrive at the help front page with one thing on their mind. Putting a search box, the five most common questions and a clear way to contact you at the top, and moving everything else down, gets them to an answer faster.

                ## Milestones
                1. The five most common questions linked at the top.
                2. Search and contact easy to see on a phone.
                3. Company news and adverts removed.
                4. Three people timed while finding an answer.

                ## Notes
                The five top questions change with the seasons, so look at them again now and then.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Three people each found the answer to a common question in two clicks or fewer from the front page."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Look at your help front page on a phone"
                - "Remove anything that is not help"
                - "Time three people as they look for an answer"
                - "Change the top five questions to match what people ask now @recurring(quarterly)"
            - name: Old FAQ page turned into proper articles
              description: |-
                ## Purpose
                Frequently asked questions pages tend to grow until nobody can find anything. Splitting a long one into separate short articles, each with a proper title, makes every answer easier to find, to link to and to keep up to date.

                ## Milestones
                1. Every question on the old page marked as keep, join or drop.
                2. Each kept question given its own article.
                3. The old page replaced by a short list of links.
                4. Links elsewhere updated.

                ## Notes
                Some of those questions were never asked by anyone. Drop them.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The old page is now a short list of links, and each real question has an article of its own."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Sort each old question into keep, join or drop"
                - "Write an article for each one you keep"
                - "Replace the old page with a list of links"
                - "Make sure old links still lead somewhere useful"
            - name: AI drafts checked by someone who knows
              description: |-
                ## Purpose
                An AI assistant can turn a messy thread of replies into a clean draft in seconds, and it can also state something false in a calm voice. A short rule on where you use it and who checks it gives you the speed with less of the risk.

                ## Milestones
                1. Rules on AI tools and customer data read.
                2. Two articles drafted with help.
                3. Every step checked on the real product.
                4. A written rule on who must approve before publishing.

                ## Notes
                Remove names, order numbers and anything private before you paste text into any tool.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Two AI-drafted articles were checked step by step on the real product, and a written rule says who must approve."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Read your organisation's rules on AI and customer data"
                - "Ask the agent to turn three sent replies into one draft article"
                - "Check every step on the real product"
                - "Write one line on who must approve a draft"
            - name: Public or customers-only help decision
              description: |-
                ## Purpose
                Open help pages can be found by anyone, including people deciding whether to buy. Some content, such as security details or partner prices, should not be. Deciding topic by topic with a simple rule avoids both hiding too much and showing too much.

                ## Milestones
                1. Every topic marked as public, customers only or internal.
                2. A reason written for anything not public.
                3. Access tested from a device that is not logged in.
                4. The rule added to the writing guide.

                ## Notes
                Open unless there is a reason works for most small businesses. Ask your security lead about anything that could help an attacker.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Each topic is marked as public, customers only or internal, and access was tested from a device that is not logged in."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Mark each topic as public, customers only or internal"
                - "Give a reason for anything that is not public"
                - "Open the help pages without logging in and look around"
                - "Add the rule to your writing guide"
            - name: Help pages people can find from a web search
              description: |-
                ## Purpose
                Many customers ask a search engine before they ask you. Clear titles, one question to a page and a short direct answer near the top help your own page appear instead of a stranger's guess on a forum.

                ## Milestones
                1. Ten common questions typed into a search engine and the results noted.
                2. Titles and first lines rewritten to match real questions.
                3. Pages checked to see that search engines are allowed to show them.
                4. The same ten searches repeated after two months.

                ## Notes
                Nobody can promise a top place. Write for the reader first and give it time.
              priority: medium
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "Ten questions were searched twice, two months apart, with results noted and at least five pages improved in between."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Search the web for ten questions your customers ask"
                - "Note whether your page appears and what does"
                - "Put a direct answer in the first two lines"
                - "Search again after two months and compare"
            - name: Printed and spoken help for offline customers
              description: |-
                ## Purpose
                Plenty of customers prefer paper, a phone call or a person at the counter. Turning your five most used articles into large-print sheets, and a short script for whoever answers the phone, brings the same good answers to them.

                ## Milestones
                1. Five articles chosen for print.
                2. A large-print version of each on one page.
                3. A phone script of a few lines for each.
                4. Copies at the counter or sent on request.

                ## Notes
                Put a date on each sheet so that old copies are easy to spot.
              priority: low
              frontmatter:
                mode: service
                output_kind: artifact
                success_criteria: "Five common answers exist as dated large-print sheets and short phone scripts, and customers have used them."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Ask staff which customers struggle with the website"
                - "Make a large-print page from one popular article"
                - "Write a short phone version of the same answer"
                - "Put a date on every printed copy"
            - name: Launch day for the help centre
              description: |-
                ## Purpose
                Quiet launches leave good pages unread. Picking a day, checking the top articles once more and telling customers in three places turns weeks of writing into something people use.

                ## Milestones
                1. The top ten articles checked one last time.
                2. A message written for customers, with one useful link.
                3. Everyone who answers customers shown where things are.
                4. First-week reading and questions looked at.

                ## Notes
                Ten good pages make a better launch than a hundred half-finished ones.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Customers were told about the help centre in at least three places, and first-week questions were read and acted on."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Choose a launch day with no other big news"
                - "Go through the top ten articles one last time"
                - "Write a short message with one useful link"
                - "Read the first week's searches and comments"
            - name: Articles ready for a new product or service
              description: |-
                ## Purpose
                New things bring new questions, and many arrive in the first days. Write four pages before launch: what it is, how to start, common problems, and how to stop or return it. The answers are then waiting when the first customers arrive.

                ## Milestones
                1. Early testers or staff asked what confused them.
                2. Four core pages written.
                3. Each page tested on the real thing.
                4. Pages published on launch day.
                5. New questions added in the first two weeks.

                ## Notes
                Ask to try the product yourself. It is hard to write good help for something you have never touched.
              priority: medium
              deadlineOffsetDays: 75
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Four tested articles were live on the day the new product or service opened, and new questions were added within two weeks."
                cadence: one-shot
                effort_hours_estimate: "6"
              tasks:
                - "Ask early testers which parts confused them"
                - "Write pages on what it is, starting, problems and returning it"
                - "Test each page on the real product"
                - "Publish on the day and watch for new questions"
            - name: Busy season help check
              description: |-
                ## Purpose
                Holidays, sales, exam weeks or the start of the rainy season can bring the same rush of questions every year. An hour spent checking delivery dates, opening hours and returns pages a month ahead saves many replies later.

                ## Milestones
                1. Your busiest weeks marked in the calendar.
                2. Last year's questions from those weeks reread.
                3. Dates, hours and returns pages updated.
                4. Seasonal questions moved to the front page.

                ## Notes
                Take the seasonal notes down afterwards. Old dates confuse people for months.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "Before the busiest weeks, dates, hours and returns pages were updated, and seasonal notes were removed afterwards."
                cadence: cyclic
              tasks:
                - "Mark your busiest weeks in the calendar"
                - "Reread last year's questions from those weeks"
                - "Update the seasonal pages a month before the rush @recurring(yearly)"
                - "Take down the seasonal notes when it is over"
            - name: Urgent article for a known problem
              description: |-
                ## Purpose
                Something breaks, and the same question arrives again and again within the hour. Have a blank 'we know about this' page ready, with space for what is affected, what to do meanwhile and when you will update it. You can then publish an honest answer within minutes.

                ## Milestones
                1. A blank known-problem page saved.
                2. One person named who may publish it.
                3. A practice run done with a made-up problem.
                4. A rule written for updating it and taking it down.

                ## Notes
                If there is any danger to people, say first what to stop doing, and follow your safety or recall procedure.
              priority: medium
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "A blank known-problem article is ready, and a practice run got it published in under thirty minutes."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write a blank page with space for what, who, what to do and next update"
                - "Name the person who can publish it"
                - "Practise with a made-up problem and time it"
                - "Decide when the page should come down"
            - name: Five-article help page for a one-person business
              description: |-
                ## Purpose
                When you are the baker, the driver and the support desk, repeated questions eat into your evenings. Five short answers, on ordering, prices, delivery, changes and problems, can sit on one page and give you some of that time back.

                ## Milestones
                1. The five questions that interrupt you most chosen.
                2. Each answered in under a hundred words.
                3. The page linked from your messages and profiles.
                4. Repeated questions counted for two weeks before and after.

                ## Notes
                Keep your own voice. Many customers choose a small business because there is a person behind it.
              priority: medium
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One page answers five common questions, is linked from your messages, and repeated questions were counted before and after."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Note which questions interrupt you this week"
                - "Answer each one in under a hundred words"
                - "Save the page link as a quick reply on your phone"
                - "Count repeated questions before and after"
            - name: Getting started guide for nervous beginners
              description: |-
                ## Purpose
                Some customers are afraid of breaking something. A first guide that shows three simple things to try, and says what cannot go wrong, gives first-time users of any age the confidence to begin.

                ## Milestones
                1. Three easy first tasks chosen.
                2. Reassurance written about what cannot be broken.
                3. The guide kept to one page.
                4. The guide tried by someone who feels unsure with new things.

                ## Notes
                Avoid the word 'just'. It can make people feel foolish when a step is not easy for them.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A one-page first guide with three easy tasks was tried by a nervous beginner, who finished all three."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Ask a beginner what they are afraid of doing wrong"
                - "Choose three easy things to try first"
                - "Write what cannot go wrong and how to undo the rest"
                - "Watch a beginner use the guide, then simplify it"
            - name: New writer taking over an old help centre
              description: |-
                ## Purpose
                Inheriting three hundred articles from people who have left can feel hopeless. Reading the most used first, finding who knows what and fixing one topic properly shows progress within weeks and tells you what the rest needs.

                ## Milestones
                1. A list of every article with its age and visits.
                2. The twenty most used read and followed.
                3. One topic fully repaired.
                4. A short report on what to keep, fix and drop.

                ## Notes
                Do not promise to fix everything. Agree with your manager what will be left for later.
              priority: medium
              deadlineOffsetDays: 90
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Within about three months, the twenty most used articles are right, one topic is repaired and a plan covers the rest."
                cadence: phased
                effort_hours_estimate: "15"
              tasks:
                - "Build a list of all articles with date and visits"
                - "Test the twenty most used pages step by step"
                - "Repair one topic from top to bottom"
                - "Write one page on what to keep, fix and drop"
            - name: Top articles in a second language
              description: |-
                ## Purpose
                If many of your customers read another language more easily, their most common questions are worth translating well. Starting small, with a fluent person checking each page and a plan for updates, is kinder than a full translation that is soon out of date.

                ## Milestones
                1. The languages your customers use asked about.
                2. Five articles chosen and simplified first.
                3. Each translation checked by a fluent reader.
                4. A rule written that both versions change together.

                ## Notes
                Machine translation is a draft. Never rely on it alone for safety, health, money or legal pages.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "Five articles exist in a second language, each checked by a fluent reader, with a rule for updating both versions."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Ask customers which language they would like help in"
                - "Simplify five articles before translating them"
                - "Have a fluent reader check every page"
                - "Link each pair so they are updated together"
            - name: Different versions of a product in one help centre
              description: |-
                ## Purpose
                Last year's model and this year's rarely work in quite the same way. A clear way to pick the right version at the top of the page, and a rule for when old ones retire, stops people following the wrong steps.

                ## Milestones
                1. Versions customers still use counted.
                2. How to tell them apart explained in words and a picture.
                3. Steps that differ marked by version.
                4. A date set for ending help on the oldest.

                ## Notes
                Keep help for old versions for as long as customers reasonably need it, and say plainly when it will end. Safety instructions and recall notices should stay up even after that.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Readers can tell which version they own and see the right steps, and the oldest version has a date for ending help."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Find out which versions customers still use"
                - "Explain how to tell them apart in one line"
                - "Mark the steps that differ by version"
                - "Decide when help for the oldest version will end"
            - name: Articles that AI answer tools can use safely
              description: |-
                ## Purpose
                More tools now answer customers by reading your help pages, so an old or vague page can become a wrong answer given with confidence. Short pages with one topic each, clear dates and no clashes give those tools, and people, something safe to work from.

                ## Milestones
                1. Twenty common questions put to the tool and marked right or wrong.
                2. Wrong answers traced back to the page behind them.
                3. Clashing or old pages fixed.
                4. The same questions asked again.

                ## Notes
                Tell customers when they are talking to a tool, and always give a way to reach a person.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Twenty questions were tested before and after the pages were fixed, with fewer wrong answers the second time."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Write twenty real questions with the right answers"
                - "Put them to the answer tool and mark each reply"
                - "Find the page behind each wrong answer and fix it"
                - "Ask the same twenty questions again"
            - name: Help writing samples for your portfolio
              description: |-
                ## Purpose
                Help writing is a real job, and people come to it from support, teaching, translation and office work. Two or three strong samples, showing the messy question, your article and what changed, say more to an employer than a list of duties.

                ## Milestones
                1. Three samples chosen that show different skills.
                2. Before and after versions saved.
                3. Private and confidential details removed.
                4. Permission given for anything written at work.
                5. The samples shown to one person in the field.

                ## Notes
                Start from the **Portfolio piece** template. No job in it yet? Rewrite a confusing public help page and explain your choices.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Three help writing samples, with permission and private details removed, have been shown to one person who works in the field."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Choose an article you are proud of and note what changed because of it"
                - "Save the version before and the version after"
                - "Get permission to show anything you wrote at work"
                - "Ask one person in the field for honest comments"
            - name: Yearly review of the whole help centre
              description: |-
                ## Purpose
                Once a year it pays to read your help centre as a stranger would. Counting what is there, what is used, what is wrong and what is missing, then choosing three aims, stops it from turning into an attic.

                ## Milestones
                1. Every article listed with its date, visits and owner.
                2. Each marked as keep, fix, join or drop.
                3. The ten biggest gaps named.
                4. Three aims for the year agreed.

                ## Notes
                Ask one customer and one new colleague to look round with you. They will see what you cannot.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Every article was marked as keep, fix, join or drop in the last year, and three aims for the next year are agreed."
                cadence: cyclic
              tasks:
                - "Export or write out the full list of articles"
                - "Go through the whole list and mark keep, fix, join or drop @recurring(yearly)"
                - "Name the ten biggest gaps"
                - "Agree three aims for the coming year"
---

# Help Centre Knowledge Base

A help centre is a set of answers that work while you sleep. This area starts with the questions already in your inbox and one article written today, then builds a steady routine, better writing, fair policies and pages that everyone can use. It suits a person running a small shop alone, a support team with hundreds of pages and anyone whose job is to explain things clearly.

What repeats is an article a week, a quick look at failed searches and flags from colleagues, a few monthly checks and a tidy each quarter. The Content pipeline, Feedback themes, Metrics log, Purchase decision and Portfolio piece templates each go with one project here. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
