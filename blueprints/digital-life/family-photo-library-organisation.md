---
id: digital-life.family-photo-library-organisation
name: Family Photo Library Organisation
description: "Bring every family photo into one safe library, clear the copies and the clutter, name the people and make albums and books that somebody opens."
category: personal
version: 1.0.0
tags: [digital-life, family-photo-library-organisation, everyone, parent, photos, photo-albums, duplicates, photo-backup, phone-storage, photo-books]
author: Aurum Technology
starter_structure:
  templates:
    - purchase-decision
    - habit-tracker
  pillars:
    - name: Digital Life & Personal Tech
      emoji: "💻"
      description: "The devices and accounts a modern life depends on: passwords and security, backups and photos, email and files, home networks, screen time, digital legacy and the personal tech projects worth building."
      pillarFrontmatter:
        review_cadence: quarterly
      areas:
        - name: Family Photo Library Organisation
          description: "Pulling photos off old phones, cameras and cloud services into one library, removing duplicates, tagging people and building albums the family will open."
          projects:
            - name: Ten favourite photos in one album
              description: |-
                ## Purpose
                Thousands of photos, and nobody ever looks at them: it is the same in many families. Skip the sorting tonight. Scroll for fifteen minutes, pick ten that make you smile and put them in one album called Favourites. You now have something worth opening, and you know what the rest of this work is for.

                ## Milestones
                1. An album or favourites list made in the app you already use.
                2. Ten photos in it, chosen quickly.
                3. The ten shown to one other person.
                4. A note of what the ten have in common.

                ## Notes
                No smartphone? Pick ten prints or ten files and put them in one envelope or folder.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "An album of ten favourite photos exists and at least one other person has seen it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Open your photos and make an album called Favourites"
                - "Scroll for fifteen minutes and add ten that make you smile"
                - "Show them to someone tonight or send one"
                - "Write down what the ten have in common"
            - name: Where all the photos are
              description: |-
                ## Purpose
                Before you can gather them, you need to know where they are hiding. The current phone, two dead ones, a laptop, a camera card, three apps, a cousin's cloud folder: write every place down with a guess at how many and from which years. It takes half an hour and may turn up something you thought was gone.

                ## Milestones
                1. Every phone, computer, camera, card and disc in the house listed.
                2. Every account and app that holds photos listed.
                3. Rough years and numbers beside each.
                4. The places most at risk marked, such as an old phone or a failing laptop.

                ## Notes
                Write down where things are, not the passwords.
              priority: high
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "One list shows every device and account that holds family photos, the years they cover and which are most at risk."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Walk round the house and note every device with photos on it"
                - "List the apps and accounts where you have ever put pictures"
                - "Add rough years and numbers beside each"
                - "Mark the two places most likely to fail or be lost"
            - name: Quick check that this phone is backed up
              description: |-
                ## Purpose
                If this phone fell in the sea today, which photos would be gone? Many people believe their pictures are saved somewhere, and find out too late that it stopped months ago because the space was full. Two minutes in the settings will tell you the truth.

                ## Milestones
                1. The backup or sync setting for photos found.
                2. The date of the last backup seen and written down.
                3. The free space left checked.
                4. One recent photo found from another device or a web browser.

                ## Notes
                If nothing is backed up and you have no space online, copy the photos to a computer, or ask a friend or the library to help you do it this week.
              priority: high
              deadlineOffsetDays: 7
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "You have seen a photo from this week on a second device or in a browser, or you know that backup is off and have a date to fix it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Open your phone's settings and look for photo backup"
                - "Write down the date of the last backup"
                - "Sign in from another device and look for yesterday's photo"
                - "Turn backup on, or set a date to copy the photos by hand"
            - name: Twenty minutes with the blurry ones
              description: |-
                ## Purpose
                Nobody needs four pictures of the pavement. Start with the easy ones to delete: blurred, dark, the inside of a pocket, seven tries at one candle. Set a timer, do not touch anything you hesitate over and stop when it rings. It makes every later job lighter.

                ## Milestones
                1. A timer set for twenty minutes.
                2. At least a hundred clear mistakes removed.
                3. Anything you hesitated over left alone.
                4. A second round planned for another day.

                ## Notes
                If your photos sync, deleting one on the phone usually deletes it everywhere. Most apps keep deleted photos in a bin for a few weeks, so check how yours works first.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "At least a hundred clear mistakes are gone, and nothing you were unsure about has been deleted."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Check whether your app has a bin and how long it keeps things"
                - "Set a timer for twenty minutes"
                - "Delete the clear mistakes from one recent month"
                - "Write down how many went and when you will do the next round"
            - name: Screenshots and receipts cleared out
              description: |-
                ## Purpose
                Parking signs, recipes, bus times, a receipt from last spring: they are useful for a day and in the way for years. Most phones gather screenshots in an album of their own, so this is the quickest clear-out there is. Keep what matters somewhere better and let the rest go.

                ## Milestones
                1. The screenshots album found.
                2. Anything still needed moved to notes or a documents folder.
                3. The rest deleted.
                4. Saved jokes and forwarded pictures given the same treatment.

                ## Notes
                Before you delete, save proof of purchase, warranties and anything about tax, insurance or health somewhere you can find it.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The screenshots album is empty or holds only this week's, and important papers are saved somewhere you can find them."
                cadence: rolling
              tasks:
                - "Find the screenshots album on your phone"
                - "Move the ones you need to a notes or documents folder"
                - "Delete the rest"
                - "Clear out new screenshots and saved pictures @recurring(monthly:27)"
            - name: One photo sent to someone who will love it
              description: |-
                ## Purpose
                A photo in your phone is doing nothing for your old neighbour, your brother or the friend in the background. Pick one picture of somebody and send it with a line about that day. It takes three minutes, costs nothing and reminds you that these are for people, not for storage.

                ## Milestones
                1. One good photo of somebody else chosen.
                2. A short line written about that day.
                3. The photo sent, printed or shown.
                4. Any story it brings back written down.

                ## Notes
                If other people are in the picture, think about whether they would mind, above all children.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "One person has received a photo of themselves with a line from you about the day it was taken."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Scroll back three years and stop at a photo of a friend"
                - "Write one line about that day"
                - "Send it to them"
                - "Write down anything their reply tells you"
            - name: House rule for sharing photos of people
              description: |-
                ## Purpose
                One relative posts everything, another hates being online, and the children have never been asked. A short rule that everyone knows saves arguments and protects the ones who cannot speak up: ask first, nothing that would embarrass, no school badges or addresses, take it down when asked.

                ## Milestones
                1. Everyone in the household asked what they are happy with.
                2. Three or four rules written in plain words.
                3. Parents' wishes for each child known and followed.
                4. Grandparents, sitters and friends told.
                5. One old post that breaks the rule taken down.

                ## Notes
                Ask a child's parents or guardians before you share any picture of that child, and let children say no as soon as they have a view. If a picture is being used to harm or threaten someone, report it to the platform and the police.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "The household has three or four written rules on sharing photos, and the relatives who post most have seen them."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask each person at home how they feel about being posted"
                - "Write three or four simple rules"
                - "Send them kindly to the relative who shares most"
                - "Take down one picture that breaks the rules"
            - name: What you want from all these photos
              description: |-
                ## Purpose
                Sorting twenty thousand pictures for no reason is a fine way to give up by Thursday. Decide what you want in the end: a book each year, pictures the children can find, everything safe if something happens to the house. One sentence will tell you what to do first and what you can leave in a heap.

                ## Milestones
                1. The people who care asked what they would enjoy.
                2. One sentence written that says what finished looks like.
                3. Three jobs that serve it picked.
                4. Three jobs you have decided not to do.

                ## Notes
                Safe comes before tidy. If you only ever do one thing, make it a second copy.
              priority: medium
              deadlineOffsetDays: 14
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "One sentence says what you want the library to do, with three jobs chosen and three you will leave."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Ask two people at home or in the family what they would look at"
                - "Write your one sentence"
                - "Pick the three jobs that matter most for it"
                - "Cross three others off without guilt"
            - name: One home for every photo
              description: |-
                ## Purpose
                Three half-full places are worse than one full one, because you never know where to look. Choose a single home for the main library: a photo service, a computer or a drive at home. Judge it on cost over five years, who in the family can use it, privacy and how easily you can get everything out again.

                ## Milestones
                1. The number of photos and the space they take known.
                2. Two or three options compared on the same points.
                3. Full-size saving confirmed for each.
                4. A small test done: fifty photos in, and out again.
                5. One home chosen and written down.

                ## Notes
                Start from the **Purchase decision** template. Read how each service uses your pictures. A drive at home needs a second copy somewhere else, and an online service needs you to keep the account going.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One main home for the library is chosen after a test of fifty photos, with the five-year cost and the way out written down."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Check how much space your photos take now"
                - "Write down what matters: cost, privacy, family use, ease"
                - "Try fifty photos in two options"
                - "Choose one and tell the family where photos will live"
            - name: A safety copy before any sorting
              description: |-
                ## Purpose
                The sad stories are not only about fires. Many are about someone tidying up. Before you merge, rename or delete anything, make one complete copy of what you have and put it away untouched. If a tool goes wrong, you lose an afternoon instead of a childhood.

                ## Milestones
                1. Enough space found: a drive you own or borrow, or an online account.
                2. Everything on your list copied as it is, mess included.
                3. The copy labelled with the date and the words do not edit.
                4. Ten photos from different years opened from the copy.

                ## Notes
                Copy, do not move. Keep the safety copy until the new library has been finished and in use for several months.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "A complete, dated copy of every photo source exists, ten photos from it have been opened and it has been put away."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Add up the space you need from your list"
                - "Ask if anyone has a spare drive you could borrow"
                - "Copy everything, starting with the places most at risk"
                - "Open ten photos from the copy, then label it and put it away"
            - name: Old phones in the drawer
              description: |-
                ## Purpose
                Each one may hold two or three years that exist nowhere else, and old batteries do not wait for ever. Find the chargers, wake them one at a time and get the photos off before you think about selling or recycling anything.

                ## Milestones
                1. Every old phone and tablet found and labelled with whose it was.
                2. The right charger found or borrowed for each.
                3. Photos and videos copied to the library or the safety copy.
                4. The copies opened and counted before anything is wiped.

                ## Notes
                If a battery is swollen, hot or leaking, do not charge it, press it or put it in the bin. Keep it away from anything that burns, and ask a repair shop or your local recycling service what to do. Charge old phones on a hard, flat surface, and only while you are awake and nearby. Forgotten the passcode? The maker's official support page explains the options, and some of them wipe the phone.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every old phone has been charged or ruled out, and its photos are in the library and have been checked."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Collect every old phone and tablet in one box"
                - "Look for swollen batteries before you plug anything in"
                - "Charge one and copy its photos"
                - "Count the photos on both sides before you move on"
            - name: Memory cards, discs and old computers
              description: |-
                ## Purpose
                There was a time between film and phones when family life went onto little cards and silver discs. Cards get lost, discs stop reading and laptops stop starting. Work through them oldest first, and look in the odd places too: Downloads, Desktop, a folder named New Folder 2.

                ## Milestones
                1. Cards, discs, sticks and computers in one pile, oldest first.
                2. A way to read each type found, borrowed or paid for.
                3. Photos copied off with the original folders kept.
                4. Each item ticked and marked copied.

                ## Notes
                If a disc or drive clicks, fails or will not open, stop trying and ask a data recovery specialist. Some libraries and community workshops have readers you can use.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every card, disc, stick and old computer has been copied or marked as unreadable, with a decision on what to do next."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Put every card, disc and stick in one box"
                - "Borrow a card reader or disc drive if you need one"
                - "Copy the oldest item first"
                - "Mark each one as you finish it"
            - name: Photos stuck in messaging apps
              description: |-
                ## Purpose
                Some of the best pictures of your family were taken by other people and sent to a group chat. They sit there in a smaller size, mixed with jokes and thumbs up. Save the good ones to the library, and ask the sender for the original when it matters.

                ## Milestones
                1. The three chats with the most family photos chosen.
                2. The good ones saved to the library.
                3. Originals asked for where a picture is special.
                4. Automatic saving of every forwarded picture turned off.

                ## Notes
                Many messaging apps shrink photos unless you change a setting or send them as a file.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The good family photos from three main chats are in the library, and forwarded jokes no longer save themselves to your phone."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Open the media page of your busiest family chat"
                - "Save the photos worth keeping"
                - "Ask one person for a full-size original"
                - "Change the setting that saves every picture"
            - name: Photos left on social media
              description: |-
                ## Purpose
                For some years the only copy of a party or a first haircut may be the one you posted. The big networks let you ask for a download of what you shared. Get it, keep what you want and then decide, with a clear head, what should still be public.

                ## Milestones
                1. A download asked for from each network you have used.
                2. The files saved with the network and year in the folder name.
                3. Photos that exist nowhere else added to the library.
                4. Old posts you no longer want public hidden or removed.

                ## Notes
                Downloaded copies are often smaller and may have lost their dates. Use them only where you have nothing better.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "You hold a copy of your photos from each network you have used, and anything unique is in the library."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "List every network you have ever posted photos on"
                - "Ask one of them for a download of your information"
                - "Look through it for photos you have nowhere else"
                - "Hide or delete five old posts you no longer like"
            - name: Cloud accounts you had forgotten
              description: |-
                ## Purpose
                A free trial in one place, a phone maker's cloud in another, an old email address with a gallery attached: photos gather in accounts nobody opens. Some services remove accounts that are not used for a long time, so bring the pictures home before that happens.

                ## Milestones
                1. Old email inboxes searched for welcome and storage messages.
                2. Each account opened, or its recovery started.
                3. Everything exported at full size.
                4. A sample checked for dates and quality before any account is closed.

                ## Notes
                Some exports put the dates in separate small files. Look up how to join them again before you delete the originals, and keep the account until you are sure.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every old photo account you can still open has been exported and checked, and you have chosen to keep or close each one."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Search your email for the words storage, photos and backup"
                - "Sign in to the oldest account first"
                - "Ask for a full export"
                - "Check twenty photos for date and size"
            - name: Photos other relatives are holding
              description: |-
                ## Purpose
                Your aunt has the picnic, your brother has the wedding and your mother has a biscuit tin. Ask for one thing at a time, make it easy to send and give something back. People who ignore a big request will often answer a small one.

                ## Milestones
                1. Relatives and friends who took photos at key events listed.
                2. One easy way to send full-size photos set up.
                3. Five people asked for one event each.
                4. Each new batch filed with the name of who took it.

                ## Notes
                Say thank you with a finished album. If someone would rather not share, leave it there.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "At least five relatives or friends have been asked for one event each, and what came back is filed with their names."
                cadence: rolling
              tasks:
                - "List the events you have no pictures of"
                - "Make a shared folder where people can drop photos"
                - "Ask the agent to draft a short, friendly request you can reuse"
                - "Ask one relative for photos of one event @recurring(monthly:6)"
                - "Send back an album of what you made from them"
            - name: Ten-minute photo tidy each week
              description: |-
                ## Purpose
                A small broom beats a big clear-out. Once a week, look only at the last seven days: delete the mistakes, mark the good ones and let the rest be. Do it while the kettle boils, and the heap does not grow back.

                ## Milestones
                1. A day and a moment chosen.
                2. The last seven days looked at, nothing older.
                3. One to five favourites marked each week.
                4. Eight weeks done.

                ## Notes
                Start from the **Habit tracker** template. Missed a week? Do only the latest one, and do not try to catch up.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Eight weekly tidies are done, and each of those weeks has a few favourites marked."
                cadence: rolling
              tasks:
                - "Choose the day and the moment, such as Sunday with a hot drink"
                - "Do this week's now"
                - "Tidy the last seven days of photos and mark favourites @recurring(weekly:sun)"
                - "Ask a friend or relative to do theirs at the same time"
            - name: Best of the month
              description: |-
                ## Purpose
                Twelve good photos a month is a hundred and forty-four a year, which is a book, a calendar and a present. At the start of each month, pick up to a dozen from the one before and add them to a best-of album. You choose while you still know why each one mattered.

                ## Milestones
                1. One album made for this year's best.
                2. Up to twelve photos added each month.
                3. A line written for the two or three that need a story.
                4. Six months done in a row.

                ## Notes
                Pick the photo with the laugh, not the one where everyone is looking at the camera.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "The year's best album has up to twelve photos from each of the last six months."
                cadence: rolling
              tasks:
                - "Make an album named Best of with the year"
                - "Add last month's best twelve"
                - "Choose the best photos of last month @recurring(monthly:2)"
                - "Write a line for any photo that needs explaining"
            - name: Family phones gathered in each season
              description: |-
                ## Purpose
                The library is only as good as the phones that feed it, and one person's usually gets forgotten. Four times a year, bring in what is on everyone's phone, check the count and free some space. Make it a short evening with snacks, not a chore for one person.

                ## Milestones
                1. Every phone, tablet and camera in the household listed.
                2. A way to bring in each one's photos that works.
                3. Counts compared before and after.
                4. Space freed on the phones once the copy is checked.

                ## Notes
                Let teenagers and other adults choose what they share. Their phones are private.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Every household phone has been brought in this season, with the numbers checked before anything was removed."
                cadence: rolling
              tasks:
                - "Write down whose photos are missing from the library"
                - "Bring in one phone and check the count"
                - "Bring in photos from every family phone and camera @recurring(quarterly)"
                - "Free up space only after the copy has been opened"
            - name: Shared family album that stays alive
              description: |-
                ## Purpose
                Shared albums work when they ask very little: one or two pictures a week, no comments needed. Choose something the least technical person can open, invite the few who truly care and post the ordinary days as well as the birthdays. A new pair of school shoes can please people as much as a sunset.

                ## Milestones
                1. An app or page chosen that the least confident person can open.
                2. The people invited told the house rule for photos.
                3. One or two photos added each week for two months.
                4. At least one other person adding theirs.

                ## Notes
                Check who can see, add and download, and whether the link can be passed on.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "The shared album has had something new every week for two months, from at least two people."
                cadence: rolling
              tasks:
                - "Ask who would like to see family photos, and on what device"
                - "Set up the album and invite two people first"
                - "Add one or two ordinary photos @recurring(weekly:fri)"
                - "Ask one other person to add theirs"
            - name: Backup check with five real photos
              description: |-
                ## Purpose
                Until someone opens it, a backup is only a hope. Four times a year, choose five photos from different years and open them from the second copy, at full size. Look at the space left as well, because a full account often stops saving without much fuss.

                ## Milestones
                1. The library kept in at least two places, one of them away from home.
                2. Five photos from five different years opened from the backup.
                3. The newest photo in the backup less than a month old.
                4. Space and renewal dates checked.

                ## Notes
                If a test fails, fix that before you do anything else in this area.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "This season five photos from different years opened at full size from the backup, and the newest one was less than a month old."
                cadence: rolling
              tasks:
                - "Write down where your second copy is"
                - "Open five photos from it, each from a different year"
                - "Test the photo backup and check the space left @recurring(quarterly)"
                - "Note the renewal date of any storage you pay for"
            - name: The year closed each January
              description: |-
                ## Purpose
                One session at the turn of the year keeps a library from sliding back into a heap. Move the stragglers into the right year, check the best-of album, note who was born, married or lost and start the new year's folder. Then leave the old year alone.

                ## Milestones
                1. Loose photos from the year filed.
                2. The best-of album finished.
                3. A short note of the year's main events saved with the photos.
                4. A new folder and album ready.

                ## Notes
                Use any month that suits you. The end of the school year works well for families with children.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Last year's folder is complete, has a short note of the main events and has been copied to the backup."
                cadence: cyclic
              tasks:
                - "Look at what is missing from last year"
                - "Close the old year's folder and open the new one @recurring(yearly)"
                - "Write ten lines on what happened in the year"
                - "Copy the finished year to the backup"
            - name: Duplicates removed without losing the best one
              description: |-
                ## Purpose
                Gathering from six places means that many photos arrive three times, and the copies are not equal. One may be full size with the right date, another a small version from a chat. Learn how your app finds duplicates, practise on one folder and always keep the largest file with the right date.

                ## Milestones
                1. The safety copy in place before you start.
                2. The difference between exact copies and similar shots understood.
                3. One folder done as a trial and checked.
                4. The rest done year by year.

                ## Notes
                Try the tool in your own photo app first. Be wary of free clean-up apps that want your whole library or a quick payment, and never let any tool delete without showing you.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One full year has had its duplicates removed, the largest copy of each photo was kept and nothing else is missing."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Check that your safety copy opens"
                - "Read how your photo app finds duplicates"
                - "Try it on one folder and check ten results"
                - "Do one year at a time from there"
            - name: Faces tagged with care
              description: |-
                ## Purpose
                Ask for every picture of Grandma and get them in a second: that is what tags are for. Start with the ten people who matter most, confirm the app's guesses by hand and correct the cousins it mixes up. A few minutes a month keeps it going.

                ## Milestones
                1. A decision on whether you want face grouping switched on at all.
                2. The ten most important people named.
                3. Mistaken matches fixed for those ten.
                4. Names written the same way everywhere.

                ## Notes
                Face grouping studies people's features, so read where that information is kept and ask the family how they feel. You can name people in captions or folders instead.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Ten people are tagged well enough that a search for any of them brings up the right person."
                cadence: rolling
              tasks:
                - "Read what your app does with face information"
                - "Name the first five people"
                - "Confirm or correct face matches for ten minutes @recurring(monthly:11)"
                - "Search for one person and see who is missing"
            - name: Wrong dates and places put right
              description: |-
                ## Purpose
                With the wrong clock, a camera puts a summer wedding in 1980 and a baby's first steps after her second birthday. Dates hold the whole library together, so fix the big errors: scanned prints, old cameras and anything that came through a chat. Many apps can move a whole batch at once.

                ## Milestones
                1. The batches with clearly wrong dates found.
                2. The true date worked out from clothes, people, places or a diary.
                3. One batch corrected and checked.
                4. Uncertain ones given a rough year, with the word about.

                ## Notes
                Try it on a copy of a few photos first. Some apps change the date only inside the app and not in the file.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "The three worst batches now sit in the right year, and photos with uncertain dates say so."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Scroll to the very start and end of your library and look for strays"
                - "Pick one batch and work out the true date"
                - "Learn how your app changes many dates at once"
                - "Add the word about where you are guessing"
            - name: Captions that make sense in fifty years
              description: |-
                ## Purpose
                Dad and the boys at the lake will mean nothing to someone born in 2070. Good captions have full names, a place, a year and one thing the picture cannot show, such as who was behind the camera. Five a week, starting with the photos you love most, adds up quickly.

                ## Milestones
                1. A simple pattern chosen: who, where, when and why it matters.
                2. Captions added to your favourites first.
                3. Full names used at least once for every person.
                4. An older relative asked about ten faces you do not know.

                ## Notes
                Check that captions stay with the photo when you export it. If they do not, keep a plain text list beside the folder.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "Fifty favourite photos have captions with full names, place and year, and an older relative has helped with the unknown ones."
                cadence: rolling
              tasks:
                - "Write your caption pattern on a card"
                - "Caption one favourite now"
                - "Add captions to five photos @recurring(weekly:wed)"
                - "Show ten unknown faces to an older relative"
            - name: Searching instead of scrolling
              description: |-
                ## Purpose
                You do not have to file everything to find it. Many photo apps can already search for dog, beach, birthday cake or a place name, and some can add a year. Learn five searches, and you may discover that half the folders you planned are not needed.

                ## Milestones
                1. Five real searches tried: a person, a place, a thing, a year, a word in the picture.
                2. A note of what your app finds well and what it misses.
                3. One long-lost photo found.
                4. The trick shown to someone else at home or in the family.

                ## Notes
                If your app cannot search like this, good folder names and captions will do the job.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can find a photo you have in mind in under a minute using search, and have shown someone else how."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Search for a place you visited years ago"
                - "Try an object, such as a bicycle or a cake"
                - "Put a person and a year together"
                - "Write down the searches that worked best"
            - name: Straighten, crop and brighten
              description: |-
                ## Purpose
                Three small edits rescue a great many family photos: level the horizon, cut out the stranger's elbow and lift the light on the faces. The tools are already in your phone, and most keep the original so that you can go back. Practise on five favourites, and stop before anyone turns orange.

                ## Milestones
                1. The way to undo an edit in your app found.
                2. Five photos straightened and cropped.
                3. Five dark ones brightened.
                4. Before and after compared the next day.

                ## Notes
                Leave old documents and historic pictures as they are, and edit a copy instead.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Ten photos have been improved with simple edits, and you know how to get each original back."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Open one favourite and find the edit button"
                - "Straighten and crop it"
                - "Brighten one dark photo"
                - "Undo an edit to prove that you can"
            - name: File types and full-size originals
              description: |-
                ## Purpose
                Not every copy of a photo is the whole photo. Phones may keep small versions and leave the originals online, apps send reduced copies, and some newer formats will not open on an older computer. Half an hour here explains why some prints come out fuzzy.

                ## Milestones
                1. A clear answer on whether your phone keeps full-size originals or small copies.
                2. The file types you have, such as JPEG or HEIC, understood.
                3. One photo opened on a different computer or phone.
                4. A way to send and export at full size found.

                ## Notes
                JPEG opens almost anywhere. Keep the original even if you make a JPEG to share.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You know where your full-size originals are and can send one photo at full size."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Check your phone's setting for storing full-size photos"
                - "Look at the details of one photo: type, size, date"
                - "Export it at full size and compare it with a version from a chat"
                - "Open it on another device"
            - name: Fewer, better family photos
              description: |-
                ## Purpose
                The easiest photo to sort is the one you did not take. Learn a few habits: wipe the lens, get down to a child's height, turn people towards the window, take one breath and three pictures, then put the phone away. You get better pictures and more of the day.

                ## Milestones
                1. The lens cleaned before every outing.
                2. Light from a window or open shade tried.
                3. Photos taken from the eye level of a child, a dog or a seated relative.
                4. One event photographed with a limit of twenty.

                ## Notes
                Take hands, rooms, shoes and ordinary mornings too. They are often what people miss later.
              priority: low
              frontmatter:
                mode: learning
                output_kind: habit
                success_criteria: "You have photographed one event with no more than twenty pictures and kept at least five you love."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Wipe the lens and take one photo by a window"
                - "Take the same scene from standing and from sitting height"
                - "Set yourself a limit for the next outing"
                - "Photograph three ordinary things at home"
            - name: One event, twenty photos
              description: |-
                ## Purpose
                Nobody will ever look through four hundred pictures of one birthday. Choose an event and cut it to about twenty: who was there, where it was, the best laugh, one detail and the end of the day. Use it as the pattern for every big day in the library.

                ## Milestones
                1. One overfull event chosen.
                2. A first fast pass that keeps only what you like.
                3. A second pass down to about twenty.
                4. The rest deleted, or moved to a folder called extras.
                5. The twenty shared with the people in them.

                ## Notes
                Cannot bear to delete? Use the extras folder and look again in a year.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One event has about twenty photos that tell its story, and the people in them have seen them."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Pick the event with the silliest number of photos"
                - "Go through fast and mark only the ones you like"
                - "Cut the marked ones to twenty"
                - "Share them with the people who were there"
            - name: Videos sorted on their own
              description: |-
                ## Purpose
                Just a few videos can take more room than years of photos, and most are watched once. Sort them by size, keep the voices, the first steps and the songs and let go of the shaky fireworks. Trim the ones you keep so that the good part is at the start.

                ## Milestones
                1. Videos listed by size, largest first.
                2. The ten largest kept, trimmed or deleted.
                3. Clips with voices that matter marked as favourites.
                4. Kept videos named with who and what.

                ## Notes
                Check that your backup covers videos at full quality. Some settings leave them out.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "The ten largest videos have each been kept, trimmed or deleted, and the ones with precious voices are marked and backed up."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Sort your videos by size"
                - "Watch the three largest and decide"
                - "Trim one so that the good part comes first"
                - "Mark every clip with a voice you would miss"
            - name: Location and sharing settings checked
              description: |-
                ## Purpose
                Photos can carry the exact spot where they were taken, including your home and a child's school. Check what goes out with the pictures you send, which apps can see your whole library and which old shared links still work. It takes twenty minutes now, and once a year after that.

                ## Milestones
                1. The list of apps that can open your photos checked, and cut where not needed.
                2. The way to remove a location before sharing found.
                3. Old shared albums and links closed.
                4. Two-step sign-in switched on for the main photo account.

                ## Notes
                Keep the location in your own library if you like it, because it is useful there. The point is what leaves with a shared copy.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "Only the apps that need your photos can open them, old links are closed and you know how to share without a location."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Look in the privacy settings for which apps can see your photos"
                - "Remove two apps that do not need it"
                - "Find the option to leave out location when you share"
                - "Check photo access and shared links again @recurring(yearly)"
            - name: Private pictures kept apart
              description: |-
                ## Purpose
                Passports, bank cards, medical pictures, something meant for one person only: these should not pop up when you hand your phone to a colleague. Move them to a locked place or delete them. Do it before you share an album or a screen, not after.

                ## Milestones
                1. Pictures of identity papers, cards and passwords found.
                2. Anything you must keep moved to a locked folder or document store.
                3. The rest deleted, and the bin emptied.
                4. A check made that none of them is in a shared album.

                ## Notes
                Locked folders may not be included in a backup, so check. If someone threatens to share a private picture of you, do not pay. Save the evidence and contact the police or a helpline.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Identity papers, medical pictures and private photos are locked away or deleted, and none of them is in a shared album."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Search your photos for passport, card and password"
                - "Move what you need to a locked folder"
                - "Delete the rest and empty the bin"
                - "Look through your shared albums for anything private"
            - name: Folder names that work without any app
              description: |-
                ## Purpose
                Apps come and go, and folders last. If your photos sit in plain folders named by year and event, a computer in thirty years' time should still make sense of them. Year first, then month, then a few words: 2019-07 Lake with the cousins.

                ## Milestones
                1. One naming pattern chosen.
                2. One folder for each year, with events inside.
                3. Three years renamed to match.
                4. A short text file in the top folder that explains the pattern.

                ## Notes
                If you use only an online service, do this for the copy you export, not inside the service.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Three full years sit in folders that follow one pattern, and a short note explains it."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Write the pattern down with one example"
                - "Make a folder for each of the last three years"
                - "Rename the events in one year"
                - "Add a text file that explains the pattern"
            - name: Photos you can see without a screen
              description: |-
                ## Purpose
                People remember the pictures they walked past every day. Put a few where they will be seen: on the fridge, in a hallway, inside a cupboard door, in a wallet. Change them with the seasons, and include the relatives who live far away.

                ## Milestones
                1. Three places at home chosen.
                2. Five to ten photos printed, cheaply or at home.
                3. The prints up, with names and year on the back.
                4. The set changed once.

                ## Notes
                Check that the photo is large enough before you order, and keep prints out of direct sun. Renting? Use string and pegs or magnets, not nails.
              priority: low
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "At least five family photos are on show at home, and the set has been changed once."
                cadence: rolling
              tasks:
                - "Pick five photos that should not live in a phone"
                - "Print them at a shop, a library or a friend's"
                - "Write names and the year on the back"
                - "Change the photos on show @recurring(quarterly)"
            - name: Printed book of the year
              description: |-
                ## Purpose
                Books on a shelf get opened. Folders often do not. Twenty to forty pages from your best-of album is a weekend's work, and nobody needs a password to read it. Start with last year, keep the design plain and put in more words than you think you need.

                ## Milestones
                1. Sixty to a hundred photos chosen from the best-of album.
                2. A simple order: month by month or event by event.
                3. Names, places and a few lines of story added.
                4. A proof read by someone else.
                5. The book ordered, with a copy for one other home.

                ## Notes
                Compare two printers and set a limit before you start. Too costly? Print thirty photos and use an ordinary album or a stapled booklet.
              priority: medium
              deadlineOffsetDays: 330
              frontmatter:
                mode: event
                output_kind: deliverable
                success_criteria: "A printed book or album of one year, with names and places, is on the shelf."
                cadence: one-shot
                effort_hours_estimate: "10"
              tasks:
                - "Count how many photos are in last year's best album"
                - "Choose the size and a limit on what you will spend"
                - "Ask the agent to suggest a page order from your list of events"
                - "Lay out the first four pages"
                - "Ask someone to check names and dates before you order"
            - name: Album for a wedding, big birthday or farewell
              description: |-
                ## Purpose
                Few presents beat a life in forty pictures. Start six weeks ahead, because relatives are slow and the best photo is often in someone else's cupboard. Ask each person for one picture and one sentence, and the album almost writes itself.

                ## Milestones
                1. The date, the format and one helper settled.
                2. Ten to twenty people asked for one photo and one sentence.
                3. About forty pictures in order, with nothing that hurts.
                4. The album finished three days early.

                ## Notes
                Check for former partners, lost friends and private moments. Ask someone close to look through it first.
              priority: low
              frontmatter:
                mode: event
                output_kind: deliverable
                success_criteria: "The finished album reached the person on the day, with pictures from at least ten people."
                cadence: one-shot
                effort_hours_estimate: "8"
              tasks:
                - "Write down the date and count back six weeks"
                - "Ask five people today for one photo and one sentence"
                - "Put the pictures in order and look for gaps"
                - "Ask someone close to check it before it is shown"
            - name: Photos for a funeral or memorial
              description: |-
                ## Purpose
                In the week after a death, somebody will ask for pictures. If it falls to you, keep it small: one good portrait, twenty or so photos from across the life, and copies made of everything. Looking together can be one of the gentler parts of that week.

                ## Milestones
                1. One portrait agreed by the closest family.
                2. About twenty photos from different ages.
                3. Borrowed prints photographed or scanned and returned.
                4. The set shared with relatives afterwards.

                ## Notes
                Let others help, and leave it for a while if it is too much. A bereavement charity, a faith leader or your doctor can support you now or later.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "The family has agreed one portrait and a small set of photos, and every borrowed print has gone back to its owner."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Ask the closest family who should choose the portrait"
                - "Ask three people for two photos each"
                - "Photograph any borrowed prints and return them"
                - "Send the finished set to the family"
            - name: Family photo night
              description: |-
                ## Purpose
                Put the phone on the television, or pass one album round, and let people talk. Choose fifty pictures, not five hundred, from several branches of the family, and stop for every story. It costs nothing, and you may leave with names for faces you could not place.

                ## Milestones
                1. About fifty photos chosen from different years and people.
                2. A way to show them tested beforehand.
                3. Stories and names written down, or recorded if everyone agrees.
                4. New names added to the photos within a week.

                ## Notes
                Seat older relatives close to the screen and read captions aloud. Far apart? Share the screen on a video call. On your own? Invite a neighbour to swap albums.
              priority: low
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "You have held one photo evening and added at least five names or stories to the library from it."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Choose a date and three or more people to invite"
                - "Pick fifty photos"
                - "Test the screen or the album the day before"
                - "Add the names and stories you heard"
            - name: New baby, thousands of pictures
              description: |-
                ## Purpose
                By the first birthday you may have five thousand photos and no idea where the first smile is. Keep one album with one rule: a few pictures each month and one line about what changed. It takes ten tired minutes, and you will be glad of it when the days have blurred.

                ## Milestones
                1. One album for the first year, shared by the people who care for the baby.
                2. Five to ten photos added each month.
                3. One line a month on what was new.
                4. The main carer in at least one photo a month.
                5. Agreement on who may post pictures of the baby.

                ## Notes
                Decide about posting before the first visitor does. If the days feel very heavy, or you feel nothing when you look at the photos, talk to your midwife, nurse or doctor. If you think of harming yourself or the baby, call the emergency number now.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "The baby's album has five to ten photos and one line for every month so far."
                cadence: rolling
              tasks:
                - "Make the album and share it with whoever cares for the baby"
                - "Add this month's first five photos"
                - "Add the month's photos and one line on what is new @recurring(monthly:20)"
                - "Ask someone to take a photo of you with the baby"
            - name: Separated parents, shared memories
              description: |-
                ## Purpose
                Children live one childhood, even when it happens in two homes. A neutral album that both sides can add to lets a child see all of it without having to ask. Keep it about the child, keep comments out and agree what happens to older family photos.

                ## Milestones
                1. A shared place agreed that neither parent controls alone.
                2. Simple rules: the child's life only, no comments, no posting elsewhere without a yes.
                3. Copies of photos from before the separation made for both homes.
                4. The child able to see it, in a way that suits their age.

                ## Notes
                If talking is hard, a mediator or a relative can help you agree. If there has been abuse, or there is a court order, get advice first, and never share photos that show where someone lives or goes to school.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Both homes can see and add to one album about the child, and both have copies of the older family photos."
                cadence: phased
                effort_hours_estimate: "4"
              tasks:
                - "Write down what you want the child to have"
                - "Suggest one shared album and three simple rules"
                - "Copy the older photos for both homes"
                - "Ask the child which pictures they would like to see"
            - name: School, club and team photos
              description: |-
                ## Purpose
                School photos arrive as paper forms, app links and a hundred pictures of someone else's child. Decide once what you keep each year, such as one portrait, one group photo and three of your own, and where it goes. Then the rest can go without a second thought.

                ## Milestones
                1. A yearly limit set for each child.
                2. One place for school and club pictures.
                3. Names written on the group photo while you still know them.
                4. Download links used before they run out.

                ## Notes
                Group photos show other people's children. Do not post them without their parents' consent, and follow the rules of the school or club.
              priority: low
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Each child has one small set of school and club photos for the year, with names on the group picture."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find this year's school and club photos and links"
                - "Download anything that will expire"
                - "Write names on the group photo"
                - "Choose the three pictures worth keeping"
            - name: Album for someone with memory or sight loss
              description: |-
                ## Purpose
                For this person a good album looks different: one large photo to a page, a plain background, few people and a short caption in big dark letters. Choose faces and places they still enjoy, and make it something to hold, not a test to pass.

                ## Milestones
                1. Twenty clear photos chosen with the family.
                2. One large picture on each page, with a few big words.
                3. Captions that tell, not ask: this is your sister Ana at the beach.
                4. The album tried together and changed to suit.

                ## Notes
                For someone who is blind or sees very little, record a short voice note for each picture. If a photo brings distress, take it out quietly.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "The person has an album of about twenty large photos with big captions, and has enjoyed it with someone at least twice."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Ask the family which faces and places bring a smile"
                - "Choose twenty clear photos with few people in each"
                - "Print them large with a short caption"
                - "Look through it together and note what works"
            - name: Relatives who do not use a smartphone
              description: |-
                ## Purpose
                Often the person who would treasure the photos most is the one who never sees them. A few prints in an envelope, a cheap album or a digital frame that someone else fills can bring them in. Ask what they would like before you buy a gadget.

                ## Milestones
                1. The relative asked how they like to see pictures.
                2. One simple method tried.
                3. Names and dates on every photo.
                4. Three deliveries or updates made.

                ## Notes
                A digital frame needs power, often Wi-Fi, and someone to look after it. An envelope needs a stamp.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "One relative without a smartphone has received family photos three times, in a way they chose."
                cadence: rolling
              tasks:
                - "Ask how they would like to see photos"
                - "Print or choose the first ten"
                - "Write who and when on each one"
                - "Send or deliver a few new photos @recurring(monthly:24)"
            - name: More photos with you in them
              description: |-
                ## Purpose
                Go through last year and count the pictures you are in. The person who takes the photos is usually missing, and those who love you will notice one day. Hand the phone over, use the timer or take a mirror shot, and keep the ones where you think you look tired.

                ## Milestones
                1. The number of photos with you in them last year counted.
                2. One person asked to take pictures of you now and then.
                3. Ten new photos with you in them this season.
                4. At least one you like, marked as a favourite.

                ## Notes
                Living alone? Ask a friend, a neighbour or a passer-by at a nice view. Your ordinary day belongs in the library too.
              priority: low
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Ten photos from the last three months have you in them, and none was deleted for looking tired."
                cadence: phased
                effort_hours_estimate: "1"
              tasks:
                - "Count last year's photos with you in them"
                - "Learn the timer on your phone"
                - "Hand your phone to someone at the next meal"
                - "Keep the next three photos of yourself"
            - name: Starting again after photos were lost
              description: |-
                ## Purpose
                Years of pictures can go in a moment: a stolen phone, a flood, a fire or one wrong tap. It is a real loss. More may survive than you think, in other people's phones, old emails, chats, social media or a cloud bin that has not emptied yet. Look there quickly, then ask widely.

                ## Milestones
                1. Bins and old accounts checked in the first days.
                2. A recovery specialist asked about any damaged device before you use it again.
                3. Friends and relatives asked for their copies.
                4. Everything that comes back saved in one new library with a second copy.

                ## Notes
                After a flood or fire, follow the emergency service's advice before you go in to look for things. Do not plug in anything that has been wet. Ask a data recovery firm, or a photo conservator for prints.
              priority: medium
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every likely place has been checked, at least ten people have been asked, and what came back is saved in two places."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Look in the deleted folder of every photo app and account today"
                - "Stop using a damaged card or drive"
                - "Send one message asking friends and family for pictures"
                - "Save whatever comes back in one new folder with a copy"
            - name: Whole archive sorted, one decade at a time
              description: |-
                ## Purpose
                Cut it up, and the full job is possible. Take one decade, or one year if you have a lot, and give it a month: remove the junk, fix the dates, name the people and choose the best. Cross it off and rest. Each finished piece is already worth having.

                ## Milestones
                1. The archive divided into twelve or fewer pieces.
                2. The same four steps used for each piece.
                3. One piece finished each month.
                4. A small showing after every third piece.

                ## Notes
                Start with the years your older relatives can still tell you about.
              priority: medium
              deadlineOffsetDays: 365
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Every piece of the archive has been through the same four steps and is in the main library with a backup."
                cadence: phased
                effort_hours_estimate: "50"
              tasks:
                - "Divide your archive into twelve or fewer pieces"
                - "Write the four steps on a card"
                - "Finish one piece of the archive @recurring(monthly:16)"
                - "Show the family what you have done so far"
            - name: A long-term copy in plain formats
              description: |-
                ## Purpose
                This copy is not for now. It is for people who are not born yet, or for a local archive. Choose a few hundred of the best, save them as ordinary picture files with names, dates and a plain text list, and keep them on two kinds of storage. Make fresh copies before the storage gets old.

                ## Milestones
                1. Two to five hundred photos chosen.
                2. Files in a common format, named by date and event.
                3. A plain text or printed list of who, where and when.
                4. Two copies on different kinds of storage, in two homes.
                5. A yearly check, with a fresh copy when the storage ages.

                ## Notes
                Drives and sticks do not last for ever. A copy that nobody has opened for ten years may not open at all.
              priority: low
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "Two copies of a few hundred best photos, with a plain list of names and dates, are kept in two homes and were opened this year."
                cadence: cyclic
              tasks:
                - "Choose the first fifty photos for the long-term set"
                - "Write the list with full names, places and dates"
                - "Save two copies on two kinds of storage"
                - "Open the long-term copy and check it still works @recurring(yearly)"
            - name: A photo library someone else could take over
              description: |-
                ## Purpose
                If only you know how it works, it ends with you. One page with where the photos are, how to get in, what the folder names mean and what you would like kept lets someone else carry on. Walk one person through it while you are both in a good mood.

                ## Milestones
                1. One person asked, and a yes received.
                2. A one-page guide: where, how, what matters, what can go.
                3. Access set up the official way, such as a shared album or a trusted contact.
                4. A practice run, with them finding three photos alone.

                ## Notes
                Do not write passwords on the guide. Use the sharing option in a password manager or the service's own legacy setting. A lawyer can tell you how accounts fit into a will where you live.
              priority: medium
              deadlineOffsetDays: 180
              frontmatter:
                mode: building
                output_kind: artifact
                success_criteria: "One other person has a one-page guide, has the right access and has found three photos without your help."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Choose the person and ask them"
                - "Write one page on where, how and what matters"
                - "Set up shared or trusted access in the app"
                - "Go through the guide together and update it @recurring(yearly)"
---

# Family Photo Library Organisation

This area is for anyone whose family photos are scattered over old phones, cameras, chats and cloud accounts, and who would like to look at them again. It starts with quick wins that need nothing bought (ten favourites, a list of where everything is, a backup check, a kind rule about sharing), then chooses one home, makes a safety copy and brings the pictures in. After that come the small habits that stop the heap growing back, the skills of removing duplicates, dating, naming and searching, and the books, albums and evenings that make it worth doing. The last projects cover particular families and the long view.

What repeats is a ten-minute tidy each week, a best-of pick each month, a round-up of family phones and a backup test each season, and a yearly close. The Purchase decision and Habit tracker templates pair with the projects that name them. Never delete an original until you have opened its copy somewhere else, and ask before you share a picture of anyone, children most of all. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
