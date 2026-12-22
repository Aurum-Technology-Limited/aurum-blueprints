---
id: hobbies-play.chess-rating-improvement
name: Chess Rating Improvement
description: "A steady way to get better at chess: short daily puzzles, slow games you review, endings and openings you understand, and tournaments that track your rating."
category: personal
version: 1.0.0
tags: [hobbies-play, chess-rating-improvement, everyone, student, chess, tactics, openings, endgames, tournaments, strategy-games]
author: Aurum Technology
starter_structure:
  templates:
    - training-program
    - metrics-log
    - purchase-decision
  pillars:
    - name: Hobbies & Play
      emoji: "🎲"
      description: "Things done for the joy of them: games and puzzles, collecting, model making, gaming, crafts and pastimes, clubs and conventions, and protecting time for play in an adult schedule."
      pillarFrontmatter:
        review_cadence: quarterly
      areas:
        - name: Chess Rating Improvement
          description: "Getting better at chess through tactics training, opening study, game analysis and over-the-board or online tournaments that track your rating."
          projects:
            - name: Rules check, including the odd ones
              description: |-
                ## Purpose
                Many people who have played for years are still unsure about castling out of check, capturing en passant or when a game is a draw. One of those moments will cost you a game sooner or later. An hour with a free lesson closes the gaps for good.

                ## Milestones
                1. Castling, en passant and pawn promotion each played out on a board.
                2. The difference between checkmate and stalemate explained in your own words.
                3. The common draws known: agreement, repetition, the fifty-move rule and too few pieces to give mate.
                4. A rules quiz or a set of free lessons finished.

                ## Notes
                Free sites such as Lichess have beginner lessons, and many libraries have a chess book. The official rules are on the website of FIDE, the international chess federation.
              priority: medium
              deadlineOffsetDays: 10
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "You can explain castling, en passant, promotion, stalemate and the common draws without looking them up."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Do a free beginner lesson on castling and en passant"
                - "Set up a stalemate and a checkmate side by side"
                - "Write the common ways a game is drawn on one card"
                - "Explain one odd rule to someone else"
            - name: Starting rating from your first ten games
              description: |-
                ## Purpose
                You cannot see progress without a starting point. Ten rated games at one speed give you a rough number, and it will jump about at first because the system is still learning about you. Low is fine. It only marks where you began.

                ## Milestones
                1. A free account open on one chess site.
                2. One game speed chosen, with at least ten minutes for each player.
                3. Ten rated games played over two or three weeks.
                4. The rating, date, site and speed written down.

                ## Notes
                Numbers from different sites and speeds cannot be compared directly, so keep to one when you measure yourself. Children should set up an account with a parent.
              priority: high
              deadlineOffsetDays: 21
              frontmatter:
                mode: building
                output_kind: knowledge
                success_criteria: "Ten rated games played at one speed on one site, with the rating and date written down."
                cadence: one-shot
                effort_hours_estimate: "5"
              tasks:
                - "Open a free account on one chess site"
                - "Choose a speed with at least ten minutes each and write it down"
                - "Play the first two rated games"
                - "Write down your rating after game ten"
            - name: Ten minutes of puzzles a day
              description: |-
                ## Purpose
                Games between newer players are mostly decided by simple tactics: a piece left undefended, a fork, a mate in two. Ten minutes a day trains your eye better than one long session at the weekend. Aim for right answers, not quick ones.

                ## Milestones
                1. A free puzzle source chosen, online or in a book.
                2. A fixed moment picked, such as the bus ride or after breakfast.
                3. Thirty days done with no more than five missed.
                4. Missed puzzles solved again the following week.

                ## Notes
                Work out the whole line before you move. Guessing and checking teaches very little.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Puzzles done on at least twenty-five days out of thirty, with the missed ones solved again."
                cadence: rolling
              tasks:
                - "Choose one free source of puzzles at your level"
                - "Solve puzzles for ten minutes, working out the full answer first @recurring(daily)"
                - "Keep a list of the ones you got wrong"
                - "Solve last week's misses again"
            - name: Safety check before every move
              description: |-
                ## Purpose
                Giving away a piece for free is one of the most common ways to lose a game. A few seconds of checking stops most of it. Look at what their last move threatens, then at what they could take or check after the move you want to play.

                ## Milestones
                1. The check written as two short questions and kept beside the board.
                2. Five slow games played with both questions asked before each move.
                3. Pieces given away for free counted in each of those games.
                4. The count down by half over ten games.

                ## Notes
                If you move too fast, sit on your hands. It is old advice and it works.
              priority: high
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Ten games in which the number of pieces given away for free is no more than half what it was at the start."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Write two questions on a card: what do they threaten, and what can they take"
                - "Play one slow game asking both questions before each move"
                - "Count the pieces you gave away in your last five games"
                - "Count again after ten games with the check"
            - name: Tally of why you lost your last ten games
              description: |-
                ## Purpose
                Ask players why they lose and many will blame the opening. Then they look at ten lost games and find undefended pieces, missed mates and empty clocks. An honest tally shows you what to work on first and saves months of studying the wrong thing.

                ## Milestones
                1. Ten recent losses collected.
                2. The moment each game turned found and noted.
                3. One cause given to each: loose piece, missed tactic, bad trade, no plan, ending or time.
                4. The top cause named in one sentence.

                ## Notes
                Fewer than ten losses so far? Use the games you have and finish the tally later.
              priority: high
              deadlineOffsetDays: 30
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Ten lost games, or as many as you have, each with one named cause and the most common cause written down."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Open your last three losses and find the move where it went wrong"
                - "Give each loss one main cause"
                - "Add up the causes for all ten games"
                - "Write your top cause where you will see it before you play"
            - name: Fair play rules and engine help
              description: |-
                ## Purpose
                Chess programs are far stronger than any person, so help from one during a game is cheating, and sites close accounts for it. Some rules are less obvious, such as whether you may look at an opening book in a game played over several days. Ten minutes of reading saves an awkward mistake.

                ## Milestones
                1. The fair play page of your chess site read.
                2. The rules for live games and for games played over days both known.
                3. Engines used only after a game has ended.
                4. A plan for when you suspect someone: report it and move on.

                ## Notes
                Tips from a friend during a rated game count as outside help too.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "You can say what help your site allows during live games and during daily games, and you follow it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Read the fair play page on the site you use"
                - "Write down what is allowed in daily games, if you play them"
                - "Close analysis tools before you start a rated game"
                - "Find the report button so you know where it is"
            - name: Reading and writing chess notation
              description: |-
                ## Purpose
                Nearly every chess book, video and puzzle uses the same short code for moves, and most slow tournaments ask you to write down your own. It looks hard and takes about an hour to learn. Once you have it, you can replay famous games and share yours.

                ## Milestones
                1. The files a to h and the ranks 1 to 8 named without counting.
                2. The letters for each piece and the signs for capture, check and castling known.
                3. One short game replayed from the page.
                4. One of your own games written down as you play.

                ## Notes
                Some free sites have a coordinates trainer that turns this into a quick game.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "One of your own games written down in full and replayed correctly from the page."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Point at ten squares on a board and name each one out loud"
                - "Replay one short famous game from a book or website"
                - "Write down your moves in one slow game"
                - "Replay your own game from what you wrote"
            - name: A goal you control, not just a number
              description: |-
                ## Purpose
                Ratings go up and down for reasons outside your control, such as a bad night's sleep or an unusually strong opponent. A goal made of actions keeps you steady. Four slow games and four reviews a month is a better target than two hundred points by summer.

                ## Milestones
                1. A reason for improving written in one honest sentence.
                2. A three-month goal made of actions you can count.
                3. A rating hope written beside it and held lightly.
                4. A date set to look at both again.

                ## Notes
                Enjoying the game more is a perfectly good reason to improve.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "A written three-month goal made of countable actions, with a date to review it."
                cadence: one-shot
                effort_hours_estimate: "1"
              tasks:
                - "Write one sentence on why you want to get better"
                - "Choose two actions you can count each month"
                - "Tell one friend your goal"
                - "Put the review date in your calendar"
            - name: Basic mates with a queen and with a rook
              description: |-
                ## Purpose
                It hurts to win a queen and then only draw because the other king never gets caught. Mating with king and queen, and then with king and rook, takes an evening each to learn. After that, a winning position is much more likely to stay won.

                ## Milestones
                1. King and queen against king won five times in a row.
                2. King and rook against king won five times in a row.
                3. Two rooks against king won with the ladder method.
                4. All three done from random positions with no stalemate.

                ## Notes
                Practise against a computer or a patient friend, and change the starting position each time.
              priority: medium
              deadlineOffsetDays: 45
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Both the queen mate and the rook mate delivered five times in a row from random positions without stalemate."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Watch or read one short lesson on the king and queen mate"
                - "Practise the queen mate against a computer"
                - "Learn the box method for the rook mate"
                - "Test both again after one week"
            - name: Opening principles before opening moves
              description: |-
                ## Purpose
                Memorised moves stop helping the moment your opponent plays something else, and that is often on move three. A few principles carry you further. Fight for the centre, bring out knights and bishops, castle early and do not chase pawns with your queen.

                ## Milestones
                1. Five principles written in your own words.
                2. Your last five games checked against them up to move ten.
                3. The principle you break most often named.
                4. Five new games in which you castled by about move ten, or had a good reason not to.

                ## Notes
                Principles are not laws. If your opponent leaves a piece for free, look twice and then take it.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Five games in a row in which you brought out your pieces and castled by about move ten, or can say why not."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Write five opening principles on one card"
                - "Check the first ten moves of your last game against the card"
                - "Play three games with the card beside you"
                - "Note the principle you forget most"
            - name: Weekly chess plan that fits your real hours
              description: |-
                ## Purpose
                Three hours a week, well split, can do more for you than ten hours of very fast games. A simple split is a third playing slow games, a third reviewing them and a third on puzzles. Plan it around work, sleep and family, because chess has to fit your life and not the other way round.

                ## Milestones
                1. Your real weekly hours written down, even if it is one.
                2. Time split between playing, reviewing and puzzles.
                3. Sessions placed at hours when you are awake enough to think.
                4. Eight weekly plans made and mostly kept.

                ## Notes
                Start from the **Training program** template. A rest day does no harm.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Eight weekly plans written, with at least three quarters of the planned sessions done."
                cadence: rolling
              tasks:
                - "Count how many hours you really spent on chess last week"
                - "Ask the agent to split your hours between playing, reviewing and puzzles"
                - "Write next week's chess sessions into your calendar @recurring(weekly:sun)"
                - "Drop one thing that takes time and teaches you nothing"
            - name: One slow game every week
              description: |-
                ## Purpose
                Fast games are fun, but they mostly repeat what you already do. A slow game, with half an hour or more for each side if you can spare it, is where you practise thinking. One a week is enough to feel a difference after a few months.

                ## Milestones
                1. A slow speed chosen that fits your week.
                2. A quiet place and a free hour or two found.
                3. Every game written down or saved.
                4. Twelve slow games played in about three months.

                ## Notes
                If half an hour each is not possible, fifteen minutes with a few seconds added per move still helps. Tell people at home that you cannot pause.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Twelve slow games played over about three months, each saved for review."
                cadence: rolling
              tasks:
                - "Choose the slowest speed you can fit into one sitting"
                - "Play one slow game with your full attention @recurring(weekly:sat)"
                - "Silence messages and calls while you play"
                - "Save the game and write one line about how it felt"
            - name: Your own review before the computer's
              description: |-
                ## Purpose
                Turning on the engine straight after a game gives you the answers and none of the learning. Go through it yourself first and write down what you were thinking. Then let the computer check you, and look only at the two or three moments that mattered.

                ## Milestones
                1. One slow game played through with no computer.
                2. Notes written on what you planned and feared at three key moments.
                3. The engine used second, to test your notes.
                4. One lesson from the game written in a single sentence.
                5. Eight games reviewed this way.
              priority: high
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Eight slow games reviewed by you first and the engine second, each with one written lesson."
                cadence: rolling
              tasks:
                - "Play through your last slow game without the engine"
                - "Write what you were thinking at the three hardest moments"
                - "Review the week's slow game yourself, then check it with the engine @recurring(weekly:mon)"
                - "Add the lesson to one running list"
            - name: Book of positions you got wrong
              description: |-
                ## Purpose
                You will meet the same mistakes again, because they are yours. A notebook or file of positions from your own games, with the right move underneath, is the most personal training book you can own. It costs nothing and grows with you.

                ## Milestones
                1. A format chosen: cards, notebook pages or a private online study.
                2. The first ten positions added from your own games.
                3. Each position solved again at least a month later.
                4. Thirty positions collected.

                ## Notes
                Write why the right move works, not just what it is.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: artifact
                success_criteria: "At least thirty positions from your own games collected, each solved again at least a month later."
                cadence: rolling
              tasks:
                - "Save three positions from recent games where you missed something"
                - "Write the right move and the reason below each one"
                - "Solve ten old positions from the book again @recurring(monthly:23)"
                - "Retire any you have solved three times in a row"
            - name: Rating and practice log
              description: |-
                ## Purpose
                Checking your rating after every game is a fast route to misery. Once a month is enough to see a direction. Put the number beside what you did that month, and after half a year you will have a good idea which habits move it.

                ## Milestones
                1. A log with columns for month, rating, slow games, reviews and puzzle days.
                2. One rating source chosen and kept.
                3. Six monthly lines filled in.
                4. One sentence written on the link between habits and results.

                ## Notes
                Start from the **Metrics log** template. If your site lets you hide ratings while you play, try it for a month.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: knowledge
                success_criteria: "Six monthly lines recorded, with rating and practice side by side, and one conclusion written down."
                cadence: rolling
              tasks:
                - "Set up the log with five columns"
                - "Fill in this month as the first line"
                - "Write down your rating and your practice numbers for the month @recurring(monthly:2)"
                - "Turn off rating pop-ups if they bother you"
            - name: Stopping rules for bad days and fast games
              description: |-
                ## Purpose
                Three losses in a row at midnight often have little to do with chess. They come from tiredness and the wish to win it back. A rule you set on a calm day, such as stop after two losses, protects your rating, your sleep and your mood.

                ## Milestones
                1. A stop rule for losses, such as two in a row.
                2. A weekly limit on very fast games.
                3. A latest time of day for starting a game.
                4. A month with no more than two broken rules.

                ## Notes
                Losing stings everyone. If playing keeps cutting into sleep, work or your mood for weeks, take a break and talk to a doctor or someone you trust.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "One month in which your written stopping rules were broken no more than twice."
                cadence: rolling
              tasks:
                - "Write a rule for when you stop after losses"
                - "Set the latest hour at which you will start a game"
                - "Choose what you will do instead, such as a walk or a bath"
                - "Check how often you broke your rules and adjust them @recurring(monthly:18)"
            - name: Regular training partner
              description: |-
                ## Purpose
                Studying alone gets dull, and a partner of about your strength notices things you miss. Meet online or at a table, play one slow game, then go through it together. You will both have to explain your ideas aloud, and that is where a lot of the learning happens.

                ## Milestones
                1. A partner found through a club, class, friend or forum.
                2. A meeting rhythm that suits you both.
                3. A simple shape for each meeting: play, review, one puzzle each.
                4. Four meetings held.

                ## Notes
                Meet in a public place if you found each other online, and keep personal details private until you know each other.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Four training meetings held, each with one game played and reviewed together."
                cadence: rolling
              tasks:
                - "Ask one person near your level if they would like to train together"
                - "Agree how often you will meet and for how long"
                - "Play and review one game with your partner @recurring(monthly:12)"
                - "Swap one useful book, video or lesson"
            - name: Monthly endgame hour
              description: |-
                ## Purpose
                Endings are the part many players skip and the part that decides close games. Unlike opening fashions, the basics do not change, so an hour spent now keeps paying. Once a month, put a few pieces on the board and play one ending until it feels easy.

                ## Milestones
                1. A list of endings to cover, one for each month.
                2. The first ending practised from both sides.
                3. Each ending replayed against a computer or partner.
                4. Six monthly hours done.

                ## Notes
                A good order is queen mate, rook mate, king and pawn, then simple rook endings.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Six endgame hours done in six months, each on one named ending that you can now win or hold."
                cadence: rolling
              tasks:
                - "List the endings you want to know, easiest first"
                - "Spend one hour on this month's ending, from both sides @recurring(monthly:21)"
                - "Test last month's ending for five minutes"
                - "Mark each ending as solid or shaky"
            - name: Quarterly check on what is working
              description: |-
                ## Purpose
                Every three months, look up from the board. Are you losing for different reasons than before, which is progress, or for the same ones? The answer tells you what to keep, what to drop and what to try next.

                ## Milestones
                1. Ten recent losses tallied again by cause.
                2. The tally compared with the last one.
                3. One habit kept, one dropped and one added.
                4. The next three-month goal written.

                ## Notes
                If your losses now come from harder mistakes than before, that is good news, even when the number has not moved yet.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: decision
                success_criteria: "Two quarterly checks done, each comparing causes of losses and ending with one change to your plan."
                cadence: cyclic
              tasks:
                - "Tally the causes of your last ten losses @recurring(quarterly)"
                - "Ask the agent to compare the new tally with the last one"
                - "Keep one habit, drop one and add one"
                - "Write the goal for the next three months"
            - name: Forks, pins and skewers on sight
              description: |-
                ## Purpose
                Three simple patterns turn up again and again: one piece hitting two, a piece stuck in front of something bigger, and a big piece forced to step aside. Learn them one at a time with easy puzzles. Speed comes from seeing hundreds of easy ones, not a few hard ones.

                ## Milestones
                1. Each pattern explained with an example from your own games.
                2. Fifty easy puzzles solved on each theme.
                3. A mixed set of thirty solved, with at least twenty-four right.
                4. One of each spotted in a real game.

                ## Notes
                Stay at a level where you get most answers right. If you are guessing, go down a level.
              priority: high
              deadlineOffsetDays: 60
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "A mixed set of thirty easy puzzles on these three themes solved with at least twenty-four right."
                cadence: phased
                effort_hours_estimate: "12"
              tasks:
                - "Learn the fork and solve ten easy examples"
                - "Do the same for the pin and the skewer"
                - "Look for one of each in your own recent games"
                - "Solve a mixed set and count your right answers"
            - name: Checkmate patterns worth knowing by heart
              description: |-
                ## Purpose
                Strong players do not work out most mates from scratch. They recognise shapes: the back rank, the ladder, the smothered king, queen and bishop lined up at a castled king. Learning a dozen shapes lets you aim for them several moves ahead.

                ## Milestones
                1. Twelve patterns copied onto cards with a small diagram.
                2. Each one set up on a board and played out.
                3. Thirty mate in two puzzles solved.
                4. One pattern used or prevented in a real game.

                ## Notes
                Learn each shape from the losing side too. Seeing it coming saves as many points as playing it.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Twelve mating patterns named and set up from memory on a board."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Set up the back rank mate and the smothered mate"
                - "Draw three patterns on cards and add three each week"
                - "Solve ten mate in two puzzles"
                - "Ask a friend to test you with the cards"
            - name: Calculating before you touch a piece
              description: |-
                ## Purpose
                Seeing three moves ahead is less about talent than about order. Look at every check, then every capture, then every threat, for you and for them. Do it in your head, say the final position out loud, and only then move the pieces to see if you were right.

                ## Milestones
                1. The order of checks, captures and threats used on twenty puzzles.
                2. Final positions described before anything is moved.
                3. Lines of two full moves seen clearly, then three.
                4. The method used at least five times in a slow game.

                ## Notes
                Stop when the picture blurs and start again. Ten careful minutes are worth more than an hour of blur.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: habit
                success_criteria: "Ten three-move puzzles attempted with the full line written down before any piece was moved, at least seven correct."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "Solve one puzzle and write the whole line before you check"
                - "Say every check and capture in a position out loud"
                - "Describe where the pieces stand after two moves"
                - "Use the method three times in your next slow game"
            - name: King and pawn endings you must not get wrong
              description: |-
                ## Purpose
                One extra pawn wins or draws depending on where the kings stand, and the difference can be a single step. Two ideas solve most of these endings: the opposition and the square of the pawn. Each takes an evening to learn and saves points for as long as you play.

                ## Milestones
                1. The opposition explained and shown on a board.
                2. The square of the pawn used to judge a race without counting every move.
                3. King and pawn against king played correctly from both sides.
                4. Ten practice positions solved.

                ## Notes
                Trade the last pieces only when you know who wins the pawn ending. A careless swap throws away many won games.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "Ten king and pawn positions judged correctly as won or drawn, then played out to prove it."
                cadence: phased
                effort_hours_estimate: "6"
              tasks:
                - "Read one lesson on the opposition"
                - "Set up king and pawn against king and play both sides"
                - "Learn the square of the pawn and test it three times"
                - "Solve ten practice positions"
            - name: Rook endings that save half points
              description: |-
                ## Purpose
                Rook endings come up more often than any other kind, because rooks tend to be the last pieces to leave the board. Two positions do most of the work. One shows how to win with an extra pawn, and the other shows how to hold a draw.

                ## Milestones
                1. The winning method, known as the Lucena position, played five times.
                2. The drawing method, known as the Philidor position, held five times.
                3. The habit of putting a rook behind a passed pawn understood.
                4. One of your own rook endings reviewed.

                ## Notes
                Keep your rook busy. An active rook can often hold a draw a pawn down, while a passive one tends to lose.
              priority: low
              frontmatter:
                mode: learning
                output_kind: knowledge
                success_criteria: "The Lucena win and the Philidor draw each played correctly five times against a computer or partner."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Set up the Philidor position and hold it against a computer"
                - "Set up the Lucena position and win it"
                - "Find one rook ending in your own games"
                - "Play both positions two weeks later without notes"
            - name: Finding a plan when nothing is happening
              description: |-
                ## Purpose
                The opening ends, no tactic is in sight, and you shuffle a rook back and forth. Many games drift away right there. Three questions give you something to do: which is my worst piece, which line can I open, and which of their pawns or squares is weak?

                ## Milestones
                1. The three questions written on a card.
                2. Five quiet positions from your games studied with them.
                3. A plan of two or three moves written for each.
                4. The questions used in three slow games.

                ## Notes
                A small useful move beats a grand plan that loses a piece. Keep the safety check going.
              priority: medium
              frontmatter:
                mode: learning
                output_kind: habit
                success_criteria: "Three slow games in which you can point to a plan you chose at a quiet moment and say why."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Write the three questions on a card"
                - "Find a quiet position from a recent game and write a plan for it"
                - "Move your worst-placed piece to a better square in your next game"
                - "Ask a stronger player what they would have done"
            - name: Using an engine without letting it think for you
              description: |-
                ## Purpose
                An engine can tell you that a move was bad, but it will not always show you why in words. Used well, it is a patient checker. Used badly, it turns your review into watching a bar go up and down.

                ## Milestones
                1. A rule set: engine off until your own notes are done.
                2. Only the big swings looked at, such as a lost piece or a missed mate.
                3. Each engine move turned into a reason you could explain to a friend.
                4. Three games reviewed this way.

                ## Notes
                Ignore tiny differences. A small fraction of a pawn rarely decides a game between ordinary players.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Three games reviewed with the engine used last, each with two engine moves explained in your own words."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Switch the engine off by default on your analysis page"
                - "Pick the two biggest swings in your last game"
                - "Write why the engine's move is better in one sentence each"
                - "Play the position out if you still do not understand it"
            - name: Where your minutes go on the clock
              description: |-
                ## Purpose
                Some players lose with twenty minutes unused, and others play their last ten moves with seconds left. Both are clock problems, not chess problems. Look at your time per move in a few games and you will know which one you are.

                ## Milestones
                1. Time used per move checked in three slow games.
                2. Your pattern named: too fast, too slow or stuck on one move.
                3. A simple plan set, such as half the time for the first twenty moves.
                4. Three games played to the plan.

                ## Notes
                Spend time when the position changes, such as before a trade or a pawn push you cannot take back. Easy recaptures need very little.
              priority: medium
              frontmatter:
                mode: research
                output_kind: habit
                success_criteria: "Three slow games in a row finished without time trouble and without a large pile of unused minutes."
                cadence: phased
                effort_hours_estimate: "3"
              tasks:
                - "Check how long each move took in your last slow game"
                - "Write down whether you play too fast or too slow"
                - "Set a time mark for move twenty"
                - "Note your clock at moves ten and twenty in the next game"
            - name: Model games replayed by hand
              description: |-
                ## Purpose
                Playing slowly through a great game, on a real board if you have one, teaches planning in a way short clips cannot. Choose games with plain explanations in words. Cover the next move, guess it, then look.

                ## Milestones
                1. One source of games with written explanations found.
                2. The first game replayed with your guesses noted.
                3. One idea from each game written down.
                4. Six games replayed.

                ## Notes
                Older games are often easier to follow, because the plans are clearer. Many libraries have a collection or two.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Six explained games replayed slowly, each with your guesses and one idea written down."
                cadence: rolling
              tasks:
                - "Find a book or website with games explained in words"
                - "Replay one model game, guessing each move for one side @recurring(monthly:14)"
                - "Write the one idea you want to try yourself"
                - "Use that idea in your next slow game"
            - name: One opening for White that you understand
              description: |-
                ## Purpose
                Ten half-known openings leave you lost in all of them. One first move, kept for a few months, means you meet the same kinds of position again and again. Learn the plans and the usual traps, not twenty moves by heart.

                ## Milestones
                1. One first move chosen for White.
                2. The main ideas written for the three or four most common replies.
                3. Where each piece usually goes known.
                4. Twenty games played with it.
                5. A list of positions that still confuse you.

                ## Notes
                Nearly any sound opening works for everyday players. Choose one whose positions you enjoy.
              priority: medium
              deadlineOffsetDays: 75
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "Twenty games played with one White opening, with a page that explains your plan against the common replies."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Choose a first move and promise to keep it for three months"
                - "Write where your pieces usually go in the first eight moves"
                - "Learn one common trap and how to avoid it"
                - "Look up only the first move you did not know after each game"
            - name: Answers as Black to 1.e4 and 1.d4
              description: |-
                ## Purpose
                As Black you do not choose the first move, but most opponents will push the king's pawn or the queen's pawn two squares. One reliable reply to each covers most of your games. Solid and simple beats sharp and half remembered.

                ## Milestones
                1. One reply chosen against the king's pawn.
                2. One reply chosen against the queen's pawn.
                3. A simple set-up known for anything else.
                4. Ten games played with each reply.
                5. The main plan for each written in three sentences.

                ## Notes
                Replies that lead to similar pawn shapes save study time. A stronger player can suggest a pair that goes together.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One reply against each of the two main first moves used in ten games, with the plan for each written in three sentences."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Count which first moves you face most often"
                - "Choose one reply to the king's pawn and learn its first five moves"
                - "Choose one reply to the queen's pawn"
                - "Write the plan for each on one card"
            - name: Thirty days against your most common mistake
              description: |-
                ## Purpose
                Your tally of losses named one main cause. For one month, work on that and nothing else. A narrow month often does more for a rating than a year of a little of everything.

                ## Milestones
                1. The mistake named in one plain sentence.
                2. Two exercises chosen that train exactly that.
                3. A reminder kept beside the board or screen.
                4. Thirty days done, with the mistake counted in every game.
                5. The count compared with the month before.

                ## Notes
                For loose pieces, do the safety check and easy tactics. For missed mates, do mate in two. For time trouble, note your clock every ten moves.
              priority: high
              deadlineOffsetDays: 45
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Thirty days completed, with the chosen mistake happening less often in the last ten games than in the first ten."
                cadence: phased
                effort_hours_estimate: "8"
              tasks:
                - "Write your most common mistake in one sentence"
                - "Choose two exercises that train exactly that"
                - "Put a one-line reminder beside your board or screen"
                - "Count the mistake in each game for thirty days"
            - name: Choosing between books, videos and a coach
              description: |-
                ## Purpose
                There is enough free chess teaching to last a lifetime, so spend money only when you know what is missing. A book gives depth, a video is easy to follow, and a coach sees what you cannot. Plenty of players do well for years with a library card and honest reviews.

                ## Milestones
                1. What you are missing written in one sentence.
                2. Free options for that gap tried first.
                3. Two paid options compared on cost, fit and how you like to learn.
                4. A decision made, with a date to judge it.

                ## Notes
                Start from the **Purchase decision** template. Ask a coach for one trial lesson and bring three games. For a child, a parent should check references and sit in.
              priority: low
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "One learning source chosen for one named gap, with the cost and a date to judge whether it helped."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Write down what you cannot seem to fix alone"
                - "Try one free lesson series on that subject"
                - "Ask one coach what a first lesson would cover"
                - "Set a date to decide if it is worth paying for"
            - name: Moving off a rating plateau
              description: |-
                ## Purpose
                Ratings tend to climb in steps, and a flat stretch of several months is normal. It often means that what brought you here is no longer enough. Change one thing at a time and give it eight weeks, or you will not know what worked.

                ## Milestones
                1. The length of the flat stretch checked on your rating graph.
                2. Your training compared with your top cause of losses.
                3. One change chosen, such as slower games or more endings.
                4. Eight weeks kept to that change.
                5. The result judged by the quality of your games as well as the number.

                ## Notes
                Rest counts as a change. Two weeks away from the board can clear your head.
              priority: medium
              frontmatter:
                mode: building
                output_kind: decision
                success_criteria: "One change kept for eight weeks, with losses before and after compared and a decision made to keep or drop it."
                cadence: phased
                effort_hours_estimate: "15"
              tasks:
                - "Look at your rating graph and mark when it went flat"
                - "Compare your training hours with your reasons for losing"
                - "Choose one change and write it down"
                - "Set a day eight weeks from now to judge the change"
            - name: First visit to a chess club
              description: |-
                ## Purpose
                Clubs can look serious from outside, but most are friendly people who like a quiet evening. You will find slower games, free advice and a reason to leave the house. You do not need to be good, because most clubs want beginners who keep coming.

                ## Milestones
                1. Two clubs, library groups or cafe meet-ups found, near you or online.
                2. Cost, access and beginner nights checked by message.
                3. One evening attended, with at least one game played.
                4. A decision made about going back.

                ## Notes
                Ask about steps, toilets, lighting and noise if they matter to you. If no club is near, look for one that meets online.
              priority: medium
              deadlineOffsetDays: 60
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One club evening attended, at least one game played and a decision made about returning."
                cadence: one-shot
                effort_hours_estimate: "4"
              tasks:
                - "Search for chess clubs, library groups and cafe meet-ups near you"
                - "Message the organiser to ask which evening suits beginners"
                - "Go to one evening and play at least one game"
                - "Go to a club or meet-up at least once this month @recurring(monthly:10)"
            - name: Online tournament evening
              description: |-
                ## Purpose
                Online tournaments are free on many sites, run at all hours and often last only an hour or two. They are a gentle way to learn about pairings, clocks and nerves before you play in a hall. Treat the first one as practice and nothing more.

                ## Milestones
                1. An event chosen with a speed you know and a rating group that fits.
                2. The format read: how pairings work and how long it lasts.
                3. A quiet space, a charged device and a steady connection ready.
                4. Every round played, even after a loss.
                5. Three games saved to review.
              priority: low
              deadlineOffsetDays: 75
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One online tournament played to the last round, with three of its games saved for review."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Look at this week's events on your chess site"
                - "Choose one at a speed of ten minutes or more"
                - "Charge your device and tell people at home when you are busy"
                - "Save three games to look at the next day"
            - name: Joining your national chess federation
              description: |-
                ## Purpose
                An official rating comes from games in registered events, run under your national chess federation or FIDE, the international one. Joining is usually simple, but costs and rules differ from country to country. Read the official page before you pay anyone.

                ## Milestones
                1. The official website of your national federation found.
                2. Membership types, costs and any junior or low-income rates noted.
                3. What you need for a rating written down.
                4. A decision made to join now, later or not at all.

                ## Notes
                An official rating will not match your online one. That is normal, because the players and the systems are different.
              priority: low
              deadlineOffsetDays: 120
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A decision on membership recorded, based on the official federation website, with costs and rating rules noted."
                cadence: one-shot
                effort_hours_estimate: "2"
              tasks:
                - "Find the official website of your national chess federation"
                - "Note what membership costs and what it gives you"
                - "Ask a club player how they got their first rating"
                - "Check whether your membership is still worth renewing @recurring(yearly)"
            - name: First over-the-board tournament
              description: |-
                ## Purpose
                Playing someone face to face, with a clock ticking and a score sheet to fill in, feels very different from a screen. The first event is for learning how it all works. Go in expecting nerves, a few blunders and a good story.

                ## Milestones
                1. A beginner-friendly event found and the entry rules read.
                2. Two practice games played on a real board with a clock and written moves.
                3. The main customs known: a piece you touch on purpose must be moved, the arbiter settles disputes, and phones stay off and away.
                4. All your rounds played.
                5. One thing you did well and one to work on written down.

                ## Notes
                Ask the organiser what to bring, since boards and clocks are sometimes up to you. Tell them early about any access needs.
              priority: high
              deadlineOffsetDays: 180
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One over-the-board tournament completed, with your games written down and two lessons noted."
                cadence: one-shot
                effort_hours_estimate: "12"
              tasks:
                - "Find a beginner event in the next six months"
                - "Read the entry rules and the time control"
                - "Play two practice games with a clock while writing down the moves"
                - "Pack water, a snack, a pen and a warm layer the night before"
            - name: Weekend tournament without running out of energy
              description: |-
                ## Purpose
                Four or five long games in two days are as tiring as they sound. Players who eat, walk and sleep properly have more left for the last round. Plan your body as carefully as your openings.

                ## Milestones
                1. Travel, food and a place to rest planned.
                2. A simple routine between rounds: eat, walk, breathe, no engine.
                3. Bed at a normal hour on the night between.
                4. All rounds played with your moves written down.

                ## Notes
                Ask whether you can take a round off, often called a bye. If you have diabetes, a heart condition or another health concern, ask your doctor or nurse how to handle long days of sitting and late meals. Phones and other devices are not allowed while you play unless the arbiter agrees, so if you use one for your health, get that agreed before the event.
              priority: low
              deadlineOffsetDays: 270
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One weekend event completed, with a rest and food plan followed and no engine used between rounds."
                cadence: one-shot
                effort_hours_estimate: "20"
              tasks:
                - "Check the round times and work out when you can eat"
                - "Plan travel so you arrive half an hour early"
                - "Choose a ten-minute walk you can do between rounds"
                - "Pack food that will not make you sleepy"
            - name: Post-tournament review of every game
              description: |-
                ## Purpose
                Tournament games are the most honest test you will get, because you were trying your hardest. Review all of them within two weeks, while you still remember your thoughts, and you have a study plan for months. Wins count too, since they can hide plenty of luck.

                ## Milestones
                1. Every game entered from your score sheet.
                2. Your own notes written before any engine is used.
                3. Two themes found that appear in more than one game.
                4. A stronger player asked about one hard position.
                5. One study goal set for the next two months.
              priority: medium
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "Every game of one tournament reviewed within two weeks, with two repeated themes and one study goal written down."
                cadence: phased
                effort_hours_estimate: "5"
              tasks:
                - "Enter your games from the score sheets"
                - "Note two moments in each game when you felt unsure"
                - "Look for a mistake that shows up more than once"
                - "Send your hardest position to a stronger player and ask one question"
            - name: Season of team or league chess
              description: |-
                ## Purpose
                Playing for a team changes the feeling. You turn up on dark evenings because other people need you, and you get slow games all season long. Many leagues have a lower division where newer players are welcome.

                ## Milestones
                1. A captain told that you would like to play.
                2. Dates and travel for the season in your calendar.
                3. At least half of the matches played.
                4. Each match game reviewed within a week.
                5. A line written at the end on what the season taught you.

                ## Notes
                Say early when you cannot make a match. Captains forgive losses far more easily than empty boards.
              priority: low
              frontmatter:
                mode: operating
                output_kind: event-completion
                success_criteria: "One league season played, with at least half of the matches attended and each game reviewed."
                cadence: cyclic
              tasks:
                - "Ask your club which team has space"
                - "Add every match to your diary, with travel time"
                - "Arrange travel with a teammate"
                - "Tell the captain your free dates for the new season @recurring(yearly)"
            - name: Chess around school, exams and coursework
              description: |-
                ## Purpose
                For a student, chess is a good break and a risky one, because five minutes easily becomes an hour. Decide on the chess after the schoolwork is planned, and cut it down in exam weeks without guilt. The games will still be there afterwards.

                ## Milestones
                1. Homework and exam dates in the calendar first.
                2. Chess slots placed after study blocks, as a reward.
                3. A smaller exam-week version agreed, such as puzzles only.
                4. One term kept with no missed deadline because of chess.

                ## Notes
                Slow games on school nights rarely end on time. Keep them for weekends and holidays.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "One school term or semester finished with coursework handed in on time and chess played most weeks."
                cadence: rolling
              tasks:
                - "Write your next four deadlines before you plan any chess"
                - "Set the week's chess times after the schoolwork is planned @recurring(weekly:fri)"
                - "Choose a smaller chess plan for exam weeks"
                - "Log out of chess sites during study time"
            - name: Trying out for a school or college team
              description: |-
                ## Purpose
                School and college teams often need players more than anyone realises. A trial usually means a few games and a chat with the teacher or captain. Turning up on time, writing down your moves and losing with good grace will be noticed as well as your rating.

                ## Milestones
                1. The teacher, captain or club leader asked how the team is picked.
                2. Four practice games played at the team's speed.
                3. The trial or ladder games played.
                4. A yes, a reserve place or advice on what to improve.

                ## Notes
                No team where you study? Ask a teacher if a few of you could enter a local event together.
              priority: low
              deadlineOffsetDays: 120
              frontmatter:
                mode: event
                output_kind: event-completion
                success_criteria: "One trial or ladder completed, with a clear answer from the team and one thing to work on."
                cadence: one-shot
                effort_hours_estimate: "10"
              tasks:
                - "Ask who runs the chess team and when they meet"
                - "Find out the time control they play"
                - "Play four practice games at that speed"
                - "Ask for one piece of advice after the trial"
            - name: Coming back to chess after years away
              description: |-
                ## Purpose
                Perhaps you played at school, with a grandparent or in a cafe long ago, and then life filled up. The moves come back quickly. What feels new is the online world, the free tools and opponents who know more openings than people used to.

                ## Milestones
                1. Ten casual games played with no rating at stake.
                2. The rules and basic tactics refreshed.
                3. One free modern tool learned, such as a puzzle trainer.
                4. A weekly rhythm found that you look forward to.
                5. One person to play with regularly.

                ## Notes
                Do not measure yourself against your old rating. Give it three months before you measure anything.
              priority: medium
              frontmatter:
                mode: building
                output_kind: habit
                success_criteria: "Ten casual games and one month of weekly chess done, with a choice made about whether to chase a rating."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "Play one unrated game against a gentle computer level"
                - "Do a short refresher on simple tactics"
                - "Contact one person from your past who might like a game"
                - "Choose a weekly time that suits your life now"
            - name: Backing a child who loves chess
              description: |-
                ## Purpose
                Children do best when chess stays theirs. Your job is travel, snacks, kind words after a loss and a safe online set-up. You do not need to play well, and you do not need to pick apart their games on the way home.

                ## Milestones
                1. The online account set up by an adult, with chat off or limited.
                2. A club, school group or library session found.
                3. A rule agreed for screen time and bedtime.
                4. The child asked what they enjoy, with no talk of ratings.
                5. One event attended, if the child wants it.

                ## Notes
                Ask how any club or coach keeps children safe, including background checks and whether parents may stay. Take a break if chess brings more tears than smiles.
              priority: medium
              frontmatter:
                mode: service
                output_kind: habit
                success_criteria: "Three months in which the child plays by choice, the online account is set up safely and results are not a source of pressure."
                cadence: rolling
              tasks:
                - "Set the chat and privacy options on the child's chess account together"
                - "Ask what the best part of their last game was"
                - "Look for a children's session at a club, school or library"
                - "Ask the child what they want from chess this month @recurring(monthly:26)"
            - name: Chess with low vision, sore hands or little energy
              description: |-
                ## Purpose
                Chess can suit a very wide range of bodies. There are boards you can read by touch, large screens, moves spoken aloud, and games played over days instead of minutes. The right set-up lets you spend your energy on the game and not on fighting the pieces.

                ## Milestones
                1. What makes play tiring or difficult written down.
                2. Two or three changes tried, such as larger pieces, spoken moves or a daily game.
                3. A chess group for disabled or visually impaired players looked for, if useful.
                4. A club or event organiser asked what they can offer.

                ## Notes
                The official rules include provisions for blind and visually impaired players, so ask the arbiter before an event. Talk to your doctor or therapist about pain or tiredness that gets worse.
              priority: medium
              frontmatter:
                mode: research
                output_kind: decision
                success_criteria: "A set-up chosen that lets you play for as long as you want to, with one club or event asked about access."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Note when and why playing gets uncomfortable"
                - "Try larger pieces, a bigger screen or spoken moves"
                - "Try one game with days allowed for each move"
                - "Ask one club what support they can offer"
            - name: Improving with only a board and a library card
              description: |-
                ## Purpose
                You do not need a subscription, a fast connection or even a computer to get good at chess. People did it for generations with a cheap set and borrowed books. A notebook, a library and one person to play are a full training room.

                ## Milestones
                1. A set borrowed, made from paper or found second-hand.
                2. Two books borrowed: one on tactics and one with explained games.
                3. A notebook started for moves, mistakes and ideas.
                4. Three months of weekly sessions done.

                ## Notes
                Ask the library to reserve titles from other branches. Some newspapers and magazines print a puzzle too.
              priority: medium
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Three months of weekly study done with borrowed books and a board, all recorded in one notebook."
                cadence: rolling
              tasks:
                - "Ask your library which chess books they can lend you"
                - "Solve five tactics from the book on a real board"
                - "Swap your library chess book or renew it @recurring(monthly:5)"
                - "Find one person to play face to face"
            - name: Teaching a beginner what you know
              description: |-
                ## Purpose
                Explaining why a move is bad makes you understand it far better yourself. Teach a friend, a child or a neighbour from the beginning: how the pieces move, how to spot a free piece, how to give mate. Go slowly and let them win some.

                ## Milestones
                1. Someone who wants to learn found.
                2. Four short lessons planned: moves, captures, checkmate and a first full game.
                3. Each lesson kept short enough to end with a smile.
                4. Your pupil playing full games without help.

                ## Notes
                Play mini-games with only kings and pawns at first. They are quicker and less confusing.
              priority: low
              frontmatter:
                mode: service
                output_kind: deliverable
                success_criteria: "One beginner able to play a full legal game without help after your lessons."
                cadence: rolling
              tasks:
                - "Offer to teach one person who has shown interest"
                - "Play a kings and pawns game with them as lesson one"
                - "Give your pupil a lesson or a friendly game @recurring(monthly:16)"
                - "Look up one question you could not answer"
            - name: Daily chess for slow, deep thinking
              description: |-
                ## Purpose
                In daily chess you have a day or more for each move, so you can play in the middle of a busy life and still think properly. Two or three games at once is plenty. It is a good place to try plans you would not risk with a clock running.

                ## Milestones
                1. Two or three games started, with three days or more for each move.
                2. A short note kept on your plan in each game.
                3. No move made in a hurry.
                4. Ten daily games finished.

                ## Notes
                Most sites ban engines in daily games too, though some allow opening books. Read the rules of the place you play.
              priority: low
              frontmatter:
                mode: operating
                output_kind: habit
                success_criteria: "Ten daily games finished, each with a written plan and no move made in a rush."
                cadence: rolling
              tasks:
                - "Start two daily games with three days for each move"
                - "Write your plan for each game in one line"
                - "Make your moves in your daily games @recurring(weekly:mon,wed,fri)"
                - "Set up the position on a board before any big decision"
            - name: Pawn structures from your own openings
              description: |-
                ## Purpose
                Pawns cannot move backwards, so their shape shows where the pieces belong for much of the game. Keep the same openings for a while and you will see the same two or three shapes again and again. Studying those gives you a plan before the game even starts.

                ## Milestones
                1. The pawn shapes from your last thirty games grouped.
                2. The two most common shapes named.
                3. Good squares, open files and useful pawn pushes for each written down.
                4. Three explained games with each shape replayed.
                5. One of your own games reviewed again with the new ideas.

                ## Notes
                Take away all the pieces and look only at the pawns. The plan is often easier to see.
              priority: low
              frontmatter:
                mode: research
                output_kind: knowledge
                success_criteria: "A one-page note on two pawn structures from your own games, with the plan for each side and one example game."
                cadence: phased
                effort_hours_estimate: "10"
              tasks:
                - "Sort your last ten games by pawn shape at move fifteen"
                - "Choose the shape that turns up most"
                - "Write down where each side's pieces belong"
                - "Replay one explained game with that shape"
            - name: Preparing for a known opponent
              description: |-
                ## Purpose
                In league matches and the later rounds of a tournament you sometimes know who you will play. An hour of preparation can steer the game towards positions you like. More than that tends to tire you out and fill your head.

                ## Milestones
                1. Public games by your opponent looked up, if there are any.
                2. Their usual first moves and replies noted.
                3. Your own opening choice refreshed.
                4. A quiet line ready in case they surprise you.
                5. A note afterwards on whether it helped.

                ## Notes
                Use only public game records, and keep it about the chess. Sleep helps more than another hour of study.
              priority: low
              frontmatter:
                mode: event
                output_kind: artifact
                success_criteria: "One prepared game played, with a one-page plan made beforehand and a note on whether it helped."
                cadence: one-shot
                effort_hours_estimate: "3"
              tasks:
                - "Look for your opponent's games in a public database"
                - "Write their two most common openings on one page"
                - "Refresh your own lines for thirty minutes"
                - "Stop preparing at least an hour before the game"
---

# Chess Rating Improvement

Getting better at chess is mostly a matter of small, honest habits: puzzles, slow games and a look at what went wrong. This plan is for anyone from a nervous beginner to a club player who has been stuck for a year, including students fitting it around exams and parents of a keen child. It starts with the rules, a first rating and a few safety habits, moves on to weekly practice, tactics, endings and openings, and ends with clubs, tournaments and deeper study.

The rhythm is ten minutes of puzzles a day, one slow game and one review a week, and a look at your rating once a month. The Training program, Metrics log and Purchase decision templates pair with it. Installing adds all 50 projects as active, so archive the ones that are not for you yet.
