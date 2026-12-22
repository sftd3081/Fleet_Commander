label start:
    scene expression ship_background("State Room")
    "The Hyperion, flagship of the First Fleet, travels between the stars of the Hundred Worlds of Man."
    "Its commander has a fleet to lead, a ship full of people depending on him, and very little time left for himself."

    show ronaldus uniform at left
    show katie uniform at right
    katie concerned "First Speaker? Your morning briefing is ready. So is the report you asked me not to soften."
    ronaldus neutral "That sounds ominous, Colonel. Come in."
    katie neutral "I'm already in your state room, sir. You were staring out the window when I knocked."
    ronaldus neutral "A fleet commander is allowed to admire the stars."
    katie concerned "Of course. But you missed two calls from the bridge, and yesterday you approved the same patrol schedule twice."
    ronaldus concerned "No ships were put in danger."
    katie neutral "No. I caught it, and the captains know their jobs. That's precisely why I'm bringing it to you privately."
    ronaldus neutral "Straight to the point, as always, Katie."
    katie neutral "You've relied on me as your chief assistant for years. At thirty-five, I've learned when paperwork is the problem and when it isn't."
    katie concerned "You're forty-eight, Ronaldus. You've spent most of your life carrying other people's responsibilities. You don't have to prove you can do it alone."
    ronaldus concerned "The First Fleet doesn't stop because its First Speaker is tired."
    katie neutral "It won't have to. The bridge crew can manage routine watches while you take an afternoon away from your desk."
    katie concerned "I'm worried about more than fatigue. You've isolated yourself, and you've admitted that the lack of intimacy is weighing on you."

    menu:
        "How does Ronaldus answer?"
        "Admit that she has a point.":
            ronaldus concerned "I haven't made room for anyone in my life for a long time. Perhaps it shows."
            katie happy "Thank you for trusting me enough to say that."
        "Defend his focus on duty.":
            ronaldus neutral "Duty has always come first. I thought that was what the fleet needed."
            katie concerned "It needs a commander with a life beyond his duty, too."
        "Ask what she has in mind.":
            ronaldus neutral "I assume you haven't brought this up without a proposal."
            katie happy "You know me well, sir. I do have one."

    katie neutral "As madam of your household, I've arranged for a small group of adult attendants to join us. They volunteered, and their comfort and choices matter as much as yours."
    ronaldus neutral "A household? On a battlecruiser?"
    katie happy "The Hyperion has a dormitory, a study, a training gym, and more than enough room for a little humanity."
    katie neutral "Nicole Roberts is the first person I'd like you to meet. She's eighteen, a second-class attendant, and eager to find her place aboard."
    katie neutral "Allison Hicks and Madison Reese are also eighteen and hold the same rank. They'll be settling into the dormitory. You can meet them when you're ready."
    ronaldus concerned "And if any of them decide this isn't for them?"
    katie neutral "Then we respect that. Nobody owes you affection because of your rank. Start with a conversation and see where it leads."
    ronaldus neutral "You've thought of everything."
    katie happy "Not everything. You still have to introduce yourself."
    "A chime sounds at the door."
    katie neutral "That will be Nicole. May I invite her in?"

    menu:
        "Invite Nicole in now.":
            ronaldus neutral "Please do."
        "Take a moment first.":
            ronaldus concerned "Give me a moment to put the reports away. I'd rather give her my attention."
            katie happy "A promising start."

    hide katie
    show nicole uniform at right
    nicole concerned "Second-Class Attendant Nicole Roberts reporting, First Speaker. Colonel."
    ronaldus happy "Welcome aboard, Nicole. You can relax; this isn't an inspection."
    nicole happy "Thank you, sir. I wasn't sure what to expect from the commander of an entire fleet."
    ronaldus neutral "Today, apparently, someone who needs to be reminded to answer his calls."
    hide nicole
    show katie uniform at right
    katie happy "He's learning."
    hide katie
    show nicole uniform at right
    nicole happy "Then perhaps I can learn the ship while you learn to take a break. I came aboard because I wanted a new start, not just another assignment."
    ronaldus neutral "That's a good reason. What would make this feel like a good start?"
    nicole neutral "Getting to know the people here, I think. And finding out where I can be useful without pretending to be someone else."
    ronaldus happy "That sounds fair. We'll take it one conversation at a time."
    nicole happy "I'd like that."
    $ met_crew.append("nicole")
    hide nicole
    show katie uniform at right
    katie neutral "I've added Nicole to your phone. You can check the profiles of people you've met and contact them from there."
    katie neutral "For now, the bridge is waiting. The morning fleet exercise will help you settle into command. Afterwards, the rest of the ship is yours to explore."
    ronaldus neutral "Thank you, both. Let's see what the day brings."
    hide katie
    hide ronaldus
    jump ship_loop
