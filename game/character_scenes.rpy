label character_visit(person):
    $ scene_number = character_scenes.get(person, 0)
    if scene_number < 2:
        $ scene_label = person + "_scene_" + str(scene_number + 1)
        call expression scene_label
        $ character_scenes[person] = scene_number + 1
    else:
        call character_repeat(person)
    hide ronaldus
    hide katie
    hide nicole
    hide allison
    hide madison
    call advance_time
    return

label katie_scene_1:
    show ronaldus uniform at left
    show katie uniform at right
    katie neutral "I brought the personnel reports, but they can wait. You asked how I was doing."
    ronaldus neutral "It's a reasonable question, even for my chief assistant."
    katie happy "You usually ask whether the reports are doing well."
    ronaldus happy "Only when they're behind schedule."
    katie neutral "Truthfully, I'm adjusting. Organizing a household on a warship is a new assignment, even for me."
    ronaldus neutral "You make it look effortless."
    katie concerned "That's because I practice looking effortless. It isn't the same thing."
    ronaldus concerned "What has been the hardest part?"
    katie neutral "Making sure the attendants know they can disagree with both of us. A commander's attention can feel like an order."
    ronaldus neutral "Then we need to make it clear that it isn't."
    katie happy "I thought you'd say that. I also made sure they each have someone outside the household to talk to."
    ronaldus neutral "You anticipated the problem before I saw it."
    katie concerned "I learned to anticipate problems growing up. In my family, a quiet dinner usually meant someone had forgotten to pay a bill."
    ronaldus concerned "You were managing everyone even then?"
    katie neutral "My younger brothers, mostly. I liked helping them, but I didn't know when to stop."
    menu:
        "How do you respond?"
        "Ask what she enjoys for herself.":
            ronaldus neutral "What do you do when nobody needs you to solve a problem?"
            katie happy "Old detective stories. The less plausible the solution, the better."
        "Offer to share the load.":
            ronaldus neutral "You shouldn't have to hold everything together alone."
            katie happy "Then you can take the unpleasant duty of helping me choose a detective story."
    ronaldus happy "I accept this dangerous assignment."
    katie happy "Good. I'll bring two contenders next time, and you can argue for the worse one."
    ronaldus neutral "You can also tell me when the work is too much."
    katie neutral "I will. And I'll expect you to do the same, Ronaldus."
    return

label katie_scene_2:
    show ronaldus uniform at left
    show katie uniform at right
    katie happy "As promised: one locked-room mystery and one suspiciously long account of a stolen moon."
    ronaldus neutral "The moon sounds difficult to conceal."
    katie neutral "The author solves that problem by never explaining it."
    ronaldus happy "A bold tactical omission."
    katie happy "I used to read these to my brothers when the power went out. We'd invent better endings by candlelight."
    ronaldus neutral "Were yours better?"
    katie neutral "Naturally. My brothers still dispute that, despite overwhelming evidence."
    ronaldus happy "I'm beginning to understand your approach to a briefing."
    katie concerned "They live on different worlds now. We talk, but I miss being there for ordinary things."
    ronaldus concerned "Is command keeping you from visiting?"
    katie neutral "Not entirely. I keep promising I'll schedule leave after the next crisis."
    ronaldus neutral "There will always be another crisis."
    katie happy "That's exactly what I tell you about taking an afternoon off."
    ronaldus neutral "Then we both know how persuasive you can be."
    menu:
        "Choose a response."
        "Suggest a call to her brothers.":
            ronaldus neutral "Why not arrange a call tonight? The reports can wait."
            katie happy "I'll ask if they're free. And I won't bring my work to the call."
        "Offer to help protect her leave.":
            ronaldus neutral "Choose a date for leave. I'll make sure the schedule respects it."
            katie happy "I'll find a date and hold you to that."
    katie neutral "Thank you for listening to me as Katie, not just as Colonel Forester."
    ronaldus neutral "You've given me that same courtesy more times than I can count."
    katie happy "Then perhaps we should make it a habit."
    ronaldus happy "Over a mystery with an entirely implausible ending?"
    katie happy "Only if you promise not to requisition the missing moon."
    return

label nicole_scene_1:
    show ronaldus casual at left
    show nicole casual at right
    nicole concerned "I was trying to make this corner feel less like a temporary berth. Is the plant in the way?"
    ronaldus neutral "It looks comfortable there. What kind is it?"
    nicole happy "A sunbell. It folds its leaves when the lights dim."
    ronaldus neutral "Does it mind being so far from a sun?"
    nicole neutral "Apparently not, as long as I remember its lamp. I brought a cutting from home."
    ronaldus neutral "You mentioned wanting a new start. Did you leave much behind?"
    nicole concerned "My mother, two noisy neighbors, and a job where everyone assumed I'd stay forever."
    ronaldus concerned "Was it difficult to leave?"
    nicole neutral "Yes. I liked helping at the community greenhouse. I just wanted a choice beyond it."
    ronaldus neutral "What made the Hyperion appealing?"
    nicole happy "So many people from different worlds in one place. I thought I could learn what makes a place feel like home."
    ronaldus neutral "That sounds more ambitious than finding a new job."
    nicole happy "I have a notebook. Ambitious plans look less frightening when they're written down."
    ronaldus neutral "What's the first entry?"
    nicole neutral "Learn everyone's favorite way to spend a quiet hour. I haven't asked many people yet."
    menu:
        "What do you tell her?"
        "Describe watching the stars.":
            ronaldus neutral "I like watching the stars when I don't have to think about where the fleet is going."
            nicole happy "I'll write that down: looking without needing a destination."
        "Ask about her own quiet hour.":
            ronaldus neutral "What about yours? Your notebook should include you."
            nicole happy "Watering plants with music on. I hadn't thought to put myself on the list."
    nicole neutral "I worry about being useful enough to belong here."
    ronaldus concerned "You don't need to earn the right to feel at home."
    nicole happy "I'll try to remember that. The sunbell might need the reminder too."
    ronaldus happy "Then we should both check on it."
    return

label nicole_scene_2:
    show ronaldus casual at left
    show nicole casual at right
    nicole happy "The sunbell has a new leaf! I know that's a small event, but I wanted to show someone."
    ronaldus happy "A new leaf seems worth celebrating."
    nicole neutral "I've been keeping notes about the crew, too. The cook likes silence; the navigator likes terrible jokes."
    ronaldus neutral "Have you found any patterns?"
    nicole neutral "People relax when someone remembers the little things. Back home I thought everyone already knew that."
    ronaldus concerned "Did someone make you doubt it?"
    nicole concerned "A supervisor said I spent too much time talking to visitors and not enough time being efficient."
    nicole neutral "Sometimes he was right about the schedule. But the visitors kept coming back because someone listened."
    ronaldus neutral "Both things can matter. Listening is work, even if it doesn't fit neatly in a report."
    nicole happy "I wish I'd been able to say that without feeling defensive."
    ronaldus neutral "You can practice here."
    nicole neutral "Then I want to try organizing a small gathering for people who are new aboard."
    ronaldus happy "What would it need?"
    nicole neutral "Tea, a few plants, and permission for people to leave whenever they like."
    menu:
        "How do you support her?"
        "Offer to help arrange a room.":
            ronaldus neutral "I'll ask which common room is available. You can decide how to use it."
            nicole happy "I'd like that. I want it to feel welcoming, not like an inspection."
        "Offer to attend as a guest.":
            ronaldus neutral "If you'd like me there, I'll come as a guest and let you host."
            nicole happy "I'd like that. You can be the first person to try the tea."
    nicole concerned "I might be nervous when the day comes."
    ronaldus neutral "You can change your mind, or ask for help, whenever you need to."
    nicole happy "Knowing that makes it easier to try. Thank you."
    ronaldus happy "I'll look forward to seeing your idea grow."
    nicole happy "The sunbell approves. Probably."
    return

label allison_scene_1:
    show ronaldus casual at left
    show allison casual at right
    allison happy "I found a history in the study with three different accounts of the same battle."
    ronaldus neutral "Which account do you believe?"
    allison neutral "None entirely. One captain claims the enemy had twice as many ships as anyone else recorded."
    ronaldus happy "A convenient way to make a victory sound impressive."
    allison happy "Exactly! The footnotes are arguing with each other more politely than I would."
    ronaldus neutral "Have you always enjoyed history?"
    allison neutral "Stories, mostly. My father repaired old data archives, and he'd let me read whatever he recovered."
    allison concerned "Sometimes a file would end halfway through. I used to imagine the missing pages."
    ronaldus neutral "Did you write your own endings?"
    allison neutral "In a notebook I hid under my bed. I didn't want anyone to tell me they were silly."
    ronaldus concerned "Did someone tell you that before?"
    allison neutral "A teacher said I should focus on practical work. She wasn't trying to be cruel, but I stopped showing anyone."
    ronaldus neutral "A practical mind can still make room for stories."
    allison happy "I'm glad you think so. This ship has enough material for a hundred."
    menu:
        "What interests you?"
        "Ask about her favorite imagined ending.":
            ronaldus neutral "What was your favorite ending?"
            allison happy "A stranded explorer found a library, not treasure, and decided that was better."
        "Ask about the archive work.":
            ronaldus neutral "Did your father teach you to repair archives too?"
            allison happy "A little. I liked the moment a broken file became a voice again."
    allison concerned "I want to write something of my own, but a blank page can be intimidating."
    ronaldus neutral "It doesn't have to be perfect, or public."
    allison happy "Maybe I'll start with the argument between those historians."
    ronaldus happy "I suspect the footnotes would be delighted."
    return

label allison_scene_2:
    show ronaldus casual at left
    show allison casual at right
    allison concerned "I've written a page. I haven't decided whether anyone gets to read it."
    ronaldus neutral "That's entirely your decision."
    allison neutral "It's about an archivist who finds a message with the sender's name missing."
    ronaldus neutral "Does she try to find the sender?"
    allison happy "She does, but she keeps getting distracted by everyone else's stories."
    ronaldus happy "An occupational hazard."
    allison concerned "I think I made her braver than I am."
    ronaldus neutral "Bravery doesn't have to mean never being uncertain."
    allison neutral "She asks people questions even when she thinks they'll laugh at her."
    ronaldus neutral "You've done that with me."
    allison happy "You haven't laughed. Not unkindly, anyway."
    ronaldus neutral "What does she discover?"
    allison neutral "I haven't decided. I keep trying to give the mystery a perfect answer before I know the characters."
    ronaldus concerned "Does that stop you writing?"
    allison neutral "Often. The blank page feels like a test I haven't studied for."
    menu:
        "Offer encouragement."
        "Suggest writing without an ending.":
            ronaldus neutral "Perhaps follow the archivist for a while and let the answer surprise you."
            allison happy "A reconnaissance mission for a story. I can try that."
        "Offer to listen to an excerpt.":
            ronaldus neutral "If you ever want a listener, I'm available. There's no obligation to share."
            allison happy "Thank you. I might read you a paragraph when I'm ready."
    allison neutral "I used to think being uncertain meant I wasn't a real writer."
    ronaldus neutral "It sounds more like you care about what you make."
    allison happy "Then I'll keep the page, imperfect as it is."
    ronaldus happy "And the archivist gets another day to find her answer."
    return

label madison_scene_1:
    show ronaldus casual at left
    show madison casual at right
    madison happy "I've been trying to find a good time to use the gym without interrupting the crew's drills."
    ronaldus neutral "Have they made room for you?"
    madison neutral "They have. One of the technicians even challenged me to a rowing contest."
    ronaldus happy "Who won?"
    madison happy "The technician. I demanded a rematch after I could feel my arms again."
    ronaldus neutral "You sound used to competition."
    madison neutral "I played on a local team before joining the Hyperion. We weren't famous, but we worked hard."
    madison concerned "When our captain was injured, I pushed myself to cover her position as well as my own."
    ronaldus concerned "How did that go?"
    madison neutral "Badly. I exhausted myself and stopped listening when my teammates offered help."
    ronaldus neutral "It's difficult to recognize a limit while you're trying to protect someone."
    madison neutral "Our captain said the same thing. She reminded me a team can't help if I won't let it."
    ronaldus happy "A lesson the bridge could use sometimes."
    madison happy "And its commander?"
    ronaldus neutral "Especially its commander."
    menu:
        "Continue the conversation."
        "Ask about her team.":
            ronaldus neutral "Do you still hear from them?"
            madison happy "We exchange messages after matches. They never miss a chance to tease me."
        "Ask about her training goals.":
            ronaldus neutral "What are you working toward now?"
            madison happy "Endurance, mostly. I want to finish strong, not just start fast."
    madison concerned "I'm still learning how to fit into a new team here."
    ronaldus neutral "You don't have to do it all at once."
    madison happy "Good. First I need a rematch with that technician."
    ronaldus happy "I'll wish you luck, but I won't interfere with the result."
    return

label madison_scene_2:
    show ronaldus casual at left
    show madison casual at right
    madison happy "I won the rematch. The technician says the deciding factor was my extremely intimidating warm-up."
    ronaldus happy "Was it?"
    madison neutral "No. She taught me how to pace myself between rounds."
    ronaldus neutral "A generous opponent."
    madison happy "She's a good teammate too. We ended up helping a new crew member learn the equipment."
    ronaldus neutral "How did that go?"
    madison concerned "I nearly took over when he struggled. Then I remembered how frustrating that can be."
    ronaldus neutral "What did you do instead?"
    madison neutral "I asked what kind of help he wanted. He wanted a demonstration, not someone counting every repetition."
    ronaldus happy "Sounds like you listened."
    madison neutral "I did. He improved, and he looked proud of himself instead of embarrassed."
    ronaldus neutral "That seems like a victory worth remembering."
    madison concerned "I like being dependable. Sometimes I confuse that with being responsible for everyone."
    ronaldus concerned "I know that feeling."
    madison happy "Perhaps we can remind each other to stop before we run ourselves into the deck."
    menu:
        "How do you respond?"
        "Agree to exchange reminders.":
            ronaldus happy "Agreed. You have permission to tell me when I'm overdoing it."
            madison happy "Only if you'll return the favor."
        "Ask what support she needs.":
            ronaldus neutral "What helps you notice when you're doing too much?"
            madison neutral "Someone asking whether I've eaten and slept. It's surprisingly effective."
    ronaldus neutral "I'll remember. And you can always tell me when you want space."
    madison happy "Thank you. A team works better when everyone gets a choice."
    ronaldus happy "Including the person giving the demonstrations."
    madison happy "Especially her."
    return

label character_repeat(person):
    if person == "katie":
        show ronaldus uniform at left
        show katie uniform at right
        katie happy "My brothers have started sending competing theories about that missing moon."
        ronaldus happy "I hope the evidence is suitably implausible."
        katie neutral "Completely. It's a welcome break from the reports."
    elif person == "nicole":
        show ronaldus casual at left
        show nicole casual at right
        nicole happy "The sunbell is doing well. I've been asking the crew for plant-care advice."
        ronaldus neutral "Has anyone agreed on an answer?"
        nicole happy "Not yet, but they've all offered to help."
    elif person == "allison":
        show ronaldus casual at left
        show allison casual at right
        allison happy "My archivist found another clue, and now I have three possible endings."
        ronaldus neutral "A healthy number of mysteries."
        allison neutral "I'm letting her choose which one to follow."
    elif person == "madison":
        show ronaldus casual at left
        show madison casual at right
        madison happy "The gym crew is planning another friendly contest. No one has to compete."
        ronaldus neutral "And are you remembering to rest?"
        madison happy "Yes. You should too."
    return
