from content.utility import *
from content.dictionaries import *

# Text for the story (In order,
storyStartText = [
    "Darkness.",
    "A sharp ringing fills your ears.",
    "...beep... beep... beep...",
    "Your eyes slowly open.",
    "You are lying on a cold metal table.",
    "The air smells sterile and artificial.",
    "Dim red lights flicker above you, casting shadows across the room.",
    "For a moment, you cannot remember anything.",
    "Who you are.",
    "Why you are here.",
    "Then",
    "AI: WARNING Subject instability detected.",
    "A mechanical voice echoes through the chamber.",
    "AI: Initiating lockdown protocol.",
    "The room suddenly hums to life.",
    "Alarms begin to blare.",
    "Red lights flash faster.",
    "You sit up, your head pounding.",
    "Your body feels weak but functional.",
    "You look around.",
    "This is not a hospital.",
    "This is a containment unit.",
    "The door in front of you unlocks with a sharp hiss.",
    "AI: All subjects are to remain in place.",
    "The voice pauses.",
    "Then colder this time",
    "AI: Non compliance will result in termination.",
    "Silence.",
    "You have one chance.",
    "Escape.",
]
goingToHallwayText = [
    "You swing your legs off the table and stand.",
    "Your body feels heavy, but you force yourself forward.",
    "The metal floor is cold beneath your feet.",
    "The alarms continue to echo through the chamber.",
    "You look toward the door.",
    "It is already open.",
    "A faint red glow spills in from outside.",
    "You hesitate for a moment.",
    "Then you step forward.",
    "Out of the chamber.",
    "Into the unknown.",
    "",
    "You enter a long hallway.",
    "The walls are lined with cables and flickering lights.",
    "Sparks burst from a damaged panel nearby.",
    "The air feels tense, like the entire facility is about to collapse.",
    "The alarm is louder here.",
    "More aggressive.",
    "",
    "Something is very wrong.",
]


TalkingToViktor = [
    "You hear something.",
    "A faint movement nearby.",
    "You turn your head slowly.",
    "There is someone there.",
    "A man, crouched behind a broken console.",
    "He looks injured.",
    "But his eyes are sharp.",
    "Watching you.",
    "",
    "AI: WARNING Unauthorized movement detected.",
    "All subjects are to remain in place.",
    "",
    "The man raises his hand slightly.",
    "Not threatening.",
    "A signal.",
    "",
    "Viktor: Keep your voice down.",
    "Viktor: They are listening.",
]

TalkingToViktor2 = [
    "you hesitate",
    "you do not know if you can trust him",
    "time is running out",   
    "\n",
    "1-Talk to Viktor",
    "2-ignore Viktor",
]

TalkingToViktor_Choice_1 = [
    f"{player['name']}: who are you?",
    "Viktor: m-my name is Viktor",
    "Viktor: I am a scientist and a ripperdoc at Arasaka",
    "Viktor: I have been trying to leave Arasaka for so long",
    "Viktor: but they will not let me",
    "Viktor: please take this data chip and expose them",
    "",
]


ChosingNetrunner = [
    "...static...",
    "...connection established...",
    "",
    "Unknown Voice: Can you hear me?",
    "Unknown Voice: Do not panic.",
    "Unknown Voice: I am not part of the facility.",
    "",

    f"{player['name']}: who is this",
    "",

    "Lucy: My name is Lucy.",
    "Lucy: I have been inside their systems for a long time.",
    "Lucy: I saw what they did to you.",
    "",

    "Lucy: You do not have much time.",
    "Lucy: Security is collapsing, but it will not stay that way.",
    "",

    "Lucy: In front of you are three paths.",
    "Lucy: Each one leads somewhere different.",
    "",

    "Lucy: The Server Room is full of terminals.",
    "Lucy: I can guide you through it if you can access the systems.",
    "",

    "Lucy: The Security Wing is dangerous.",
    "Lucy: Guards and drones are still active there.",
    "",

    "Lucy: The ventilation system is narrow and unstable.",
    "Lucy: But it might allow you to move without being seen.",
    "",

    "Lucy: Choose carefully.",
    "Lucy: I will be watching.",
    "",
]


def StartStory():
    slow_print("Project: Zero Day")
    press_enter()

    #intro for the story
    slow_print_mlti(storyStartText)
    press_enter()

    # going to hallway
    slow_print_mlti(goingToHallwayText)
    press_enter()

    # talking to viktor the ripperdoctor and scientist
    slow_print_mlti(TalkingToViktor)
    press_enter()
    slow_print_mlti(TalkingToViktor2)

