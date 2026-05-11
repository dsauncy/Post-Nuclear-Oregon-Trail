'''POST-NUCLEAR OREGON TRAIL'''

'''
TODOLIST:

Important shit:
    playpogs()
        seems functional; implement advantage for pog champ vocation
    trade()

Broad shit:
    Broad Story
    Throughout, clues should be given that contextualize the past as a consequence of humanity's
    natural inclination toward war and violence.  Constant notes should instill the player with
    optimism and determination to get to Roseburg for the sake of continuing the human race's
    legacy etc. etc.

    Plot Twist
    Roseburg is already inhabited and they are unwilling to let anyone else in.  The player must
    choose to either continue the journey West, which is a doomed continuation of the game that
    concludes at the coast, or Take Roseburg By Force.

    Taking Roseburg
    The size of the player's army will be determined by how many days are left before the
    radation reaches the player.  Every day brings more people to Roseburg, but not everyone
    will necessarily join the player.  Ultimately there will be some kind of game or something
    that is the battle for Roseburg.

    Ending (plot)
    Well now the player must figure out if it was worth it to MURDER SO MANY PEOPLE JUST LIKE
    THE WARBRINGERS WHO CAME BEFORE

    Secondary Idea
    Each playthrough should generate one or maybe two stories that are
    conveyed in real time based on player interaction.  The Broad Story is self contained,
    just information being revealed over time, but the Secondary Idea are resolved by
    player interaction and choice.  For example, by random chance, Story 6 is rolled and
    initiated, and begins with the player coming upon a small child in the road.  If
    they adopt it, they have to care for it and have another mouth to feed, and this may
    lead to consequences of its real parents coming for the child with the intent to
    kill you, or perhaps the child is kidnapped by robots and that leads to a thing,
    perhaps even like a secondary part of the trail that isn't otherwise available
    to players who didn't generate / choose this story path.  These can almost all
    be implemented after the game is complete, however.

Finnicky shit:
    Weight should be calculated for the purpose of going over bridges.  Bridges should have a weight range like
    river depth, but for weight.  Bridge toll guy might have a threshold where he's like you ain't going over this
    bridge, son.  Bridge collapses if check fails.

    When gambling pogs, player has a chance of obtaining a special pog

    There should be a catalogue of special pogs!

    Exhaustion system needs overhauled
        +Exhaustion should be replaced by energy, something that starts high and drops
        over time
        +Forts should restore energy
            +Resting at a Fort should restore all energy, or maybe 50% or something significant
        +Waiting a day for conditions to improve at rivers should also restore energy

    Things that should kill pawns don't seem to be killing pawns

    Sometimes the color variable is passed as part of the string

    Lots of times there is some event that occurs that just reads 1) Continue

    Implement mutant attack during hunts

    Figure out what Slammers do besides enable gambling

    Currently player must flip slammer to see who goes first; find some way to allow the opponent to do this also?

    Radier vocation should allow one to rob the General Store
'''

import random
from random import randint
import os
import time
import textwrap

# setup variable
p0vocation = ''
storename = 'Matt\'s General Store'
month = ''
date = 0 # number of days since earliest possible date (March 2030)
day = 1
pace = 15
pawns = 4
totalmeat = 0
stoppeddaysleft = 0 # for when the wagon is stopped for a certain amount of days, acts as a timer
difficulty = 1 # 1 for first leg, 2 for second leg, 3 for third
pacedef = 'Standard' # string naming the type of pace
meals = 0 # what is this for, why is this here?
weatherdef = 'Pleasant' # string for naming the type of weather
rationdef = 'Standard' # string for naming the type of daily food consumption
seasondef = '' # string for naming the type of season
messagelog = '' # string for daily message log (not yet implemented)
river_failure_log = '' # string for message returned after failing a river crossing
lastprint = '' # string used for settings()
score = 0
pawncurrent = 3 # Not sure what this does, why is it even here?
toxenhealth = 100
gas = .30 # global animation speed
gasdef = 'Standard'
riverdepth = 0.0
riverdepthestimatehigh = 0.0
riverdepthestimatelow = 0.0
bridgestrength = 0.0
bridgestrengthestimatelow = 0.0
bridgestrengthestimatehigh = 0.0
riverconditions = ''
nothinghappenedmessage = ''
journey_date_start = ''
dateyear = 2030
datemonth = ''
dateday = 1 # for what day of the month it is (months are only 30 days long)
journal = [] # journal is a list; each list will contain a generated string containing (date) and journal entry
current_entry = 0
par = 0 # for disc golf
distance_to_basket = 0.00 # for disc golf
actual_throw = 0.00 # for disc golf
totalstrokes = 0 # for disc golf
strokecount = 0 # for disc golf
powerlevel = 0 # for disc golf
obstaclerate = 1 # increase to increase rate of obstacle occurance
weight = 0
tox1weight = randint(1100,2200)
tox2weight = randint(1100,2200)
landmarkcount = 0
foodate = 0



# Color variables
# the following include escape clauses so make sure they're only used in f'formatted'
# strings.
A = '\033[94m' # Blue
Y = '\033[93m' # Yellow
R = '\033[91m' # Red
G = '\033[92m' # Green
W = '\033[97m' # White
B = '\033[38;2;165;42;42m' # Brown
D = '\033[0m' # default (usually white)

# Triggers
starthunt = True # for displaying a help thing when first hunting
youdonothaveenoughpogs = False # message saying not enough pogs
needtwotoxen = False # prevents player from leaving without at least 2 toxen
inventory_initiated = False
outoffood = False # message saying player is out of food
stopped = False # condition for when the wagon must be stopped (not enough toxen, broken down wagon, etc)
stoppedmessage = '' # displays a message for reason why stopped
atlandmark = False # checks for if the player `has` arrived at the landmark
landmark_initialize = True # makes an announcement for the first time the player arrives at a landmark
cannibal = False # cannot trade in towns if player is a cannibal
recursioncheck = False # makes sure player does not get stuck in an infinite recursion loop
returning = False # for returning to wagon with food when voluntarilly ending hunting
nothinghappen = False
incolor = 'color' # should just have been binary but I fucked up
randomstart = False
traderprices = False # if trade is happening between landmarks or at landmarks with no general store
hascat = False
ghostcatvengeance = False # for if the player kills their cat
hashunted = False

# main loop variables
beginloop = True
loopinterrupt = False

# a list containing many first-names for random naming purposes, and random adjectives
firstnames = ['Tony', 'Megan', 'Sal', 'Avery', 'Fiona', 'Raul', 'Leila', 'Dante', 'Nora', 'Gavin', 'Haley', 'Diego', 'Sadie', 'Javier', 'Diana', 'Milo', 'Sasha', 'Ramon', 'Elise', 'Marcel', 'Brielle', 'Ismael', 'Gemma', 'Trevor', 'Layla', 'Mateo', 'Maya', 'Fabian', 'Lila', 'Hector', 'Lucia', 'Rocco', 'Luna', 'Kai', 'Ivy', 'Joaquin', 'Nina', 'Alec', 'Bianca', 'Lorenzo', 'Zara', 'Enzo', 'Clara', 'Luca', 'Elena', 'Orlando', 'Aria', 'Adrian', 'Eva', 'Dario', 'Rosa', 'Bruno', 'Cora', 'Xavier', 'Leah', 'Cruz', 'Isla', 'Julius', 'Ada', 'Marco', 'Giselle', 'Emilio', 'Aurora', 'Jasper', 'Iris', 'Miguel', 'Vera', 'Fernando', 'Lydia', 'Maximilian', 'Jade', 'Andres', 'Sienna', 'Carmelo', 'Hazel', 'Antonio', 'Camila', 'Leon', 'Stella', 'Raphael', 'Lola', 'Angelo', 'Eloise', 'Salvador', 'Phoebe', 'Santiago', 'Piper', 'Felipe', 'Celeste', 'Esteban', 'Delilah', 'Rodrigo', 'Imogen', 'Victor', 'Penelope', 'Vincent', 'Esme', 'Luciano', 'Felicity', 'Nico', 'Anastasia', 'Sofia', 'Estevan', 'Isabel', 'Mariano', 'Valentina', 'Rafael', 'Carolina', 'Nicolas', 'Luciana', 'Eduardo', 'Alessandra', 'Luis', 'Emilia', 'Valeria', 'Gabriela', 'Matias', 'Angelica', 'Lorena', 'Alejandro', 'Catalina', 'Marisol', 'Carlos', 'Isabella', 'Pablo', 'Juan', 'Francisco', 'Jose', 'Juliana', 'Manuel', 'Marina', 'Gustavo', 'Roberto', 'Luz', 'Pedro', 'Daniela', 'Raul', 'Natalia', 'Mario', 'Ana', 'Ricardo', 'Paula', 'Beatriz', 'Alberto', 'Carmen', 'Julio', 'Teresa', 'Mauricio', 'Rosa', 'Laura', 'Marcos', 'Maria', 'Enrique', 'Adriana', 'Raquel', 'Jorge', 'Pilar', 'Alonso', 'Dolores', 'Ignacio', 'Rocio', 'Sara', 'Patricia', 'Alicia', 'David', 'Nuria', 'Blanca', 'Ines', 'Daniel', 'Sonia', 'Pedro', 'Nerea', 'Angela', 'Alejandro', 'Raquel', 'Amparo', 'Mercedes', 'Ruben', 'Sandra', 'Alvaro', 'Ana', 'Sergio', 'Marta', 'Silvia', 'Gonzalo', 'Celia', 'Jesus', 'Elisa', 'Victor', 'Joaquin', 'Cristina', 'Leticia', 'Angel', 'Carlos']
lastnames = ['Smith', 'Johnson', 'Williams', 'Jones', 'Brown', 'Davis', 'Miller', 'Wilson', 'Moore', 'Taylor', 'Anderson', 'Thomas', 'Jackson', 'White', 'Harris', 'Martin', 'Thompson', 'Garcia', 'Martinez', 'Robinson', 'Clark', 'Rodriguez', 'Lewis', 'Lee', 'Walker', 'Hall', 'Allen', 'Young', 'Hernandez', 'King', 'Wright', 'Lopez', 'Hill', 'Scott', 'Green', 'Adams', 'Baker', 'Gonzalez', 'Nelson', 'Carter', 'Mitchell', 'Perez', 'Roberts', 'Turner', 'Phillips', 'Campbell', 'Parker', 'Evans', 'Edwards', 'Collins', 'Stewart', 'Sanchez', 'Morris', 'Rogers', 'Reed', 'Cook', 'Morgan', 'Bell', 'Murphy', 'Bailey', 'Rivera', 'Cooper', 'Richardson', 'Cox', 'Howard', 'Ward', 'Torres', 'Peterson', 'Gray', 'Ramirez', 'James', 'Watson', 'Brooks', 'Kelly', 'Sanders', 'Price', 'Bennett', 'Wood', 'Barnes', 'Ross', 'Henderson', 'Coleman', 'Jenkins', 'Perry', 'Powell', 'Long', 'Patterson', 'Hughes', 'Flores', 'Washington', 'Butler', 'Simmons', 'Foster', 'Gonzales', 'Bryant', 'Alexander', 'Russell', 'Griffin', 'Diaz', 'Hayes', 'Myers', 'Ford', 'Hamilton', 'Graham', 'Sullivan', 'Wallace', 'Woods', 'Cole', 'West', 'Jordan', 'Owens', 'Reynolds', 'Fisher', 'Ellis', 'Harrison', 'Gibson', 'McDonald', 'Cruz', 'Marshall', 'Ortiz', 'Gomez', 'Murray', 'Freeman', 'Wells', 'Webb', 'Simpson', 'Stevens', 'Tucker', 'Porter', 'Hunter', 'Hicks', 'Crawford', 'Henry', 'Boyd', 'Mason', 'Morales', 'Kennedy', 'Warren', 'Dixon', 'Ramos', 'Reyes', 'Burns', 'Gordon', 'Shaw', 'Holmes', 'Rice', 'Robertson', 'Hunt', 'Black', 'Daniels', 'Palmer', 'Mills', 'Nichols', 'Grant', 'Knight', 'Ferguson', 'Rose', 'Stone', 'Hawkins', 'Dunn', 'Perkins', 'Hudson', 'Spencer', 'Gardner', 'Stephens', 'Payne', 'Pierce', 'Berry', 'Matthews', 'Arnold', 'Wagner', 'Willis', 'Ray', 'Watkins', 'Olson', 'Carroll', 'Duncan', 'Snyder', 'Hart', 'Cunningham', 'Bradley', 'Lane', 'Andrews', 'Ruiz', 'Harper', 'Fox', 'Riley', 'Armstrong', 'Carpenter', 'Weaver', 'Greene', 'Lawrence', 'Elliott', 'Chavez', 'Sims', 'Austin', 'Peters', 'Kelley', 'Franklin', 'Lawson', 'Fields', 'Gutierrez', 'Ryan', 'Schmidt', 'Carr', 'Vasquez', 'Castillo', 'Wheeler', 'Chapman', 'Oliver', 'Montgomery', 'Richards', 'Williamson', 'Johnston', 'Banks', 'Meyer', 'Bishop', 'McCoy', 'Howell', 'Alvarez', 'Morrison', 'Hansen', 'Fernandez', 'Garza', 'Harvey', 'Little', 'Burton', 'Stanley', 'Nguyen', 'George', 'Jacobs', 'Reid', 'Kim', 'Fuller', 'Lynch', 'Dean', 'Gilbert', 'Garrett', 'Romero', 'Welch', 'Larson', 'Frazier', 'Burke', 'Hanson', 'Day', 'Mendoza', 'Moreno', 'Bowman', 'Medina', 'Fowler', 'Brewer', 'Hoffman', 'Carlson', 'Silva', 'Pearson', 'Holland', 'Douglas', 'Fleming', 'Jensen', 'Vargas', 'Byrd', 'Davidson', 'Hopkins', 'May', 'Terry', 'Herrera', 'Wade', 'Soto', 'Walters', 'Curtis', 'Neal', 'Caldwell', 'Lowe', 'Jennings', 'Barnett', 'Graves', 'Jimenez', 'Horton', 'Shelton', 'Barrett', 'Obrien', 'Castro', 'Sutton', 'Gregory', 'McKinney', 'Lucas', 'Miles', 'Craig', 'Rodriquez', 'Chambers', 'Holt', 'Lambert', 'Fletcher', 'Watts', 'Bates', 'Hale', 'Rhodes', 'Pena', 'Beck', 'Newman', 'Haynes', 'McDaniel', 'Mendez', 'Bush', 'Vaughn', 'Parks', 'Dawson', 'Santiago', 'Norris', 'Hardy', 'Love', 'Steele', 'Curry', 'Powers', 'Schultz', 'Barker']
nicknames = ['"Blitz"', '"Joker"', '"Spike"', '"Cobra"', '"Tank"', '"Rogue"', '"Hawk"', '"Rebel"', '"Storm"', '"Vortex"', '"Dynamo"', '"Striker"', '"Saber"', '"Gunner"', '"Vandal"', '"Machete"', '"Sphinx"', '"Tiger"', '"Hunter"', '"Gizmo"', '"Brawler"', '"Zephyr"', '"Scorpion"', '"Jaguar"', '"Thunderbolt"', '"Mad Dog"', '"Banshee"', '"Firebrand"', '"Slayer"', '"Wolverine"']
adjectives = ['courageous', 'kind-hearted', 'ambitious', 'intelligent', 'compassionate', 'creative', 'energetic', 'wise', 'empathetic', 'determined', 'confident', 'generous', 'resourceful', 'charismatic', 'optimistic', 'humble', 'tenacious', 'adaptable', 'reliable', 'independent', 'enthusiastic', 'resilient', 'caring', 'versatile', 'patient', 'insightful', 'loyal', 'thoughtful', 'innovative', 'courageous', 'honest', 'respectful', 'considerate', 'modest', 'versatile', 'dynamic', 'ambitious', 'sincere', 'genuine', 'perceptive', 'diligent', 'hardworking', 'friendly', 'sociable', 'diplomatic', 'tactful', 'inspiring', 'motivated', 'open-minded', 'enthusiastic', 'focused', 'patient', 'persistent', 'supportive', 'trustworthy', 'rational', 'logical', 'intuitive', 'observant', 'creative', 'imaginative', 'innovative', 'adaptable', 'flexible', 'confident', 'assertive', 'courageous', 'brave', 'optimistic', 'positive', 'cheerful', 'spirited', 'cheerful', 'joyful', 'gracious', 'grateful', 'decisive', 'discerning', 'meticulous', 'perfectionist', 'organized', 'efficient', 'disciplined', 'self-disciplined', 'punctual', 'reliable', 'responsible', 'trustworthy', 'dependable', 'humble', 'respectful', 'polite', 'courteous', 'kind-hearted', 'empathetic', 'compassionate', 'understanding', 'supportive', 'encouraging', 'loving']

# List of adjectives describing appearance
appearance = ['a kind looking', 'a tall', 'a short', 'a slender', 'a muscular', 'a curly-haired', 'a bald', 'an elegant', 
                'a scruffy', 'a charming', 'a graceful', 'a stoic', 'a mysterious looking', 'a quirky', 'a grumpy', 
                'an exhausted', 'a cheerful', 'a nervous', 'a fashionable', 'a dapper', 'a ragged', 'a pierced', 'a tattooed']

# List of nouns describing clothing and accessories
nouns = [
    'man', 'woman', 'person', 'individual', 'gentleman', 'lady', 'child', 'elder', 'teenager', 
    'villager', 'resident', 'hipster', 'clown', 'pirate', 'goth', 
    'businessperson', 'teacher', 'doctor', 'artist'
]

# List of additional descriptors
extras = [
    'wearing a top hat', 'wearing a scarf', 'with a strange growth protruding from their neck', 
    'holding a bouquet of flowers', 'carrying a leather satchel', 'carrying an umbrella', 
    'with a pet parrot on their shoulder', 'with a noticeable limp', 'with a friendly smile', 
    'with a stern expression', 'in tattered clothes', 'with a backpack', 'with a walking stick', 
    'sporting a monocle', 'with a prosthetic limb', 'in a wheelchair', 'with a bandaged arm', 
    'covered in glitter', 'wearing sunglasses', 'with a beard and mustache', 'with a nose ring', 
    'with a contagious laugh', 'covered in tattoos', 'in a stylish hat', 'with a mysterious aura', 
    'in a fancy suit', 'wearing a flowy dress', 'with a mischievous grin', 'with a distinctive laugh', 
    'in a hoodie and jeans', 'with a skateboard', 'with a piercing gaze', 'with a confident stride', 
    'sporting a colorful wig', 'with a retro vibe', 'wearing mismatched socks', 'with a twinkle in their eye', 
    'with a charming accent', 'in an elegant gown', 'with a laid-back attitude', 'with a contagious enthusiasm', 
    'in a lab coat', 'with a rugged appearance', 'wearing a statement necklace', 'with a subtle charm', 
    'in a tailored suit', 'with a captivating presence', 'with a hearty laugh', 'in a cozy sweater', 
    'with a steampunk aesthetic', 'wearing a feather boa', 'with a rebellious streak', 'with a gentle demeanor', 
    'in a sharp blazer', 'with a playful spirit', 'in a vintage outfit', 'with an air of mystery', 
    'with a dazzling smile', 'wearing a beanie', 'with an infectious energy', 'in a chic outfit', 
    'with a distinctive style', 'sporting a classic look', 'with a confident demeanor', 'with an artistic flair', 
    'wearing a statement hat', 'with a radiant smile', 'with a magnetic personality', 'in a relaxed ensemble', 
    'with a vibrant personality', 'sporting a bohemian style', 'with a whimsical charm', 'in a timeless outfit'
]

# Generate a list of about a hundred randomly generated strings describing people
people_descriptions = []
for _ in range(100):
    description = random.choice(appearance) + ' ' + random.choice(nouns)
    if random.random() < 0.5:
        description += ', ' + random.choice(extras)
    people_descriptions.append(description)

catnames = ['Meowzelbub', 'Whiskers', 'Mittens', 'Fluffy', 'Tiger', 'Shadow', 'Smokey', 'Oreo', 'Simba', 'Luna', 'Max', 'Chloe', 'Charlie', 'Lucy', 'Oliver', 'Bella', 'Leo', 'Milo', 'Socks', 'Cleo', 'Felix', 'Ginger', 'Misty', 'Sylvester', 'Spike', 'Princess', 'Muffin', 'Boots', 'Coco', 'Kitty', 'Garfield', 'Mittens', 'Snowball', 'Tigger', 'Angel', 'Pumpkin', 'Pepper', 'Jasper', 'Misty', 'Salem', 'Midnight', 'Mickey', 'Shadow', 'Toby', 'Smokey', 'Buddy', 'Oscar', 'Rocky', 'Missy', 'Whiskey', 'Peanut', 'Cinnamon', 'Sassy', 'Bandit', 'Ruby', 'Loki', 'Zeus', 'Thor', 'Nala', 'Mochi', 'Mochi', 'Cookie', 'Rusty', 'Ziggy', 'Callie', 'Dusty', 'Sasha', 'Boo', 'Cali', 'Daisy', 'Gizmo', 'Gracie', 'Hunter', 'Jack', 'Lola', 'Mango', 'Minnie', 'Patches', 'Sunny', 'Zoe', 'Apollo', 'Casper', 'Fiona', 'Jasmine', 'Misty', 'Muffin', 'Rosie', 'Scout', 'Sunny', 'Sylvester', 'Willow', 'Whiskers', 'Biscuit', 'Cleo', 'Lily', 'Peaches', 'Pixie']
cattitles = [', the Mouseslayer', ', the Nap King', ', the Purr Master', ', the Feline Overlord', ', the Fluffy Conqueror', ', the Pawed Protector', ', the Whisker Whisperer', ', the Royal Scratcher', ', the Meow Maestro', ', the Velvet Assassin', ', the Tail Twitcher', ', the Whisker Wiggler', ', the Catnip Connoisseur', ', the Litter Box Lord', ', the Pounce Prince', ', the Kibble King', ', the Hairball Harbinger', ', the Lurking Leaper', ', the Cuddle Commander', ', the Playful Prowler', ', the Furry Fury', ', the Stealth Stalker', ', the Kneading Knight', ', the Sunbeam Seeker', ', the Tuna Tamer', ', the Feline Fashionista', ', the Fuzzy Footed', ', the Dreaming Duchess', ', the Treat Tyrant', ', the Window Watcher', ', the Catnip Crusader', ', the Mischief Maker', ', the Snuggle Specialist', ', the Furball Fighter', ', the Kitty Kingpin', ', the Litter Box Lurker', ', the Naptime Navigator', ', the Feather Frenzy', ', the Whiskered Warrior', ', the Paw Protector', ', the Tail Twitcher', ', the Kibble Keeper', ', the Purring Poet', ', the Squirrel Stalker', ', the Mouse Master', ', the Purrfect Pouncer', ', the Yarn Yanker', ', the Kitty Keeper', ', the Biscuit Baker', ', the Paw Prince', ', the Feline Philosopher', ', the Treat Taster', ', the Toy Tugger', ', the Lap Lurker', ', the Snuggle Seeker', ', the Fluffy Fury', ', the Furry Friend', ', the Litter Box Legend', ', the Window Watcher', ', the Tuna Tracker', ', the Mouse Marauder', ', the Yarn Yanker', ', the Feline Flirt', ', the Whisker Waggler', ', the Scratching Sensation', ', the Catnip Champion', ', the Tuna Tsar', ', the Pawsome Prowler', ', the Dreaming Duke', ', the Kneading Knight', ', the Window Warrior', ', the Kitten King', ', the Furry Flirt', ', the Naptime Ninja', ', the Cuddly Conqueror', ', the Purrfect Purrer', ', the Whiskered Wonder', ', the Feline Frolicker', ', the Feather Fighter', ', the Dreamy Duchess', ', the Cuddle Crusader', ', the Pouncing Prince', ', the Meow Master', ', the Tuna Taster', ', the Squirrel Sleuth', ', the Purrfect Poet', ', the Snuggle Savant', ', the Feather Fencer', ', the Fuzzy Feline', ', the Kibble Kisser', ', the Naptime Napper', ', the Tail Twirler', ', the Sunbeam Snuggler', ', the Dreamy Duke', ', the Kitty Kisser', ', the Tummy Tickler', ', the Window Watcher', ', the Fluffy Fanatic', ', the Feather Fetcher', ', the Dreaming Diva', ', the Kibble Keeper', ', the Cuddle Czar', ', the Naptime Nibbler', ', the Meow Maven', ', the Catnip Conqueror', ', the Feather Flapper', ', the Litter Box Lurker', ', the Cuddly Caperer', ', the Purrfect Pouncer', ', the Whisker Warrior']
kittentitles = [", the Purrmeister", ", the Tiny", ", the Fluffy", ", the Cuddly", ", the Playful", ", the Curious", ", the Adorable", ", the Sweet", ", the Little Explorer", ", the Mischievous", ", the Snuggly", ", the Precious", ", the Little Rascal", ", the Silly", ", the Fuzzy", ", the Lovable", ", the Whisker Wiggler", ", the Pounce Master", ", the Cute and Cuddly", ", the Teeny Tiny", ", the Petite", ", the Tiny Tornado", ", the Pocket-sized", ", the Little Charmer", ", the Little Rascal", ", the Dainty", ", the Little Lion", ", the Mini Marvel", ", the Small Wonder", ", the Little Dynamo", ", the Tiny Tiger", ", the Itty Bitty", ", the Little Furball", ", the Petite Pouncer", ", the Pocket Pouncer", ", the Wee One", ", the Little Leaper", ", the Teeny Explorer", ", the Small Adventurer", ", the Mini Meower", ", the Diminutive Dasher", ", the Little Fluffball", ", the Little Ball of Energy", ", the Little Skipper", ", the Teeny Tinkerer", ", the Small Squeaker", ", the Petite Purrer", ", the Mini Mouser", ", the Little Lap Warmer"]
catbreeds = ['Black', 'White', 'Tabby', 'Calico', 'Orange', 'Gray', 'Tuxedo', 'Siamese', 'Persian', 'Tortoiseshell', 'Russian Blue', 'Maine Coon', 'Sphynx', 'Ragdoll', 'British Shorthair', 'Scottish Fold', 'Bengal', 'Manx', 'Norwegian Forest', 'Bombay']
randomlargeobjects = ['a mudslide', 'a collapsed overpass', 'debris from a landslide', 'a rockslide blocking the path', 'a fallen tree due to a storm', 'abandoned vehicles from a previous disaster', 'a landslide caused by seismic activity', 'barbed wire fencing blocking the way', 'a long line of wrecked train cars', 'a collapsed tunnel', 'a barricade of abandoned shipping containers', 'a sinkhole swallowing part of the trail', 'a crashed helicopter', 'overgrown vegetation', 'an abandoned military checkpoint with barriers', 'a collapsed structure', 'a chemical spill contaminating the area', 'a barricade of abandoned shopping carts', 'a pile of debris from a demolished building', 'a section of the trail submerged due to flooding']

randomcar_mileage = randint(50000,350000)
randomcar_year = randint(1970,2000)
randomcar_make = [
    "Chevrolet", "Ford", "Dodge", "Plymouth", "Pontiac",
    "Buick", "Oldsmobile", "Chrysler", "Mercury", "Lincoln",
    "Cadillac", "GMC", "AMC", "Jeep", "Toyota", "Honda",
    "Nissan", "Mazda", "Volkswagen", "Subaru", "Volvo"
]

randomcar_color = [
    "red", "blue", "green", "black", "white",
    "silver", "yellow", "brown", "orange", "gold"
]

randomcar_body_style = ["two-door", "four-door"]

randomcar_engine_type = [
    "V8 gasoline", "V6 gasoline", "inline-4 gasoline", "diesel",
    "electric motor", "hybrid", "rotary engine"
]

randomcar_transmission = ["automatic", "manual"]

randomcar_interior_features = [
    "air conditioning", "power windows", "power locks",
    "leather seats", "cruise control", "AM/FM radio",
    "cassette player", "CD player", "tilt steering wheel",
    "wood grain trim"
]

randomcar_accessories = [
    "spoiler", "chrome wheels", "fog lights", "roof rack",
    "stripes", "hood scoop", "lift kit", "roll bar", "flaming skull decal",
    "rusty steel bumpers", "spiked hubcaps", "barbed wire roof rack",
    "Mad Max-style exhaust pipes", "bullet hole decals", "chain-link grille guard",
    "molotov cocktail holder", "skull-shaped shift knob", "zombie-proof windows",
    "camouflage paint", "radioactive hazard sticker", "survival gear storage box",
    "gas mask holder", "biohazard symbol decal", "wasteland map dashboard cover"
]

# generates a random name
# has a 10% chance of generating someone with a nickname for a first name
def generate_name():
    n = roll(10)
    if n == 1:
        x = random.choice(nicknames) + ' ' + random.choice(lastnames)
    else:
        x = random.choice(firstnames) + ' ' + random.choice(lastnames)
    return x
# generates weight for a pawn
def generate_weight():
    n = roll(6)
    if n == 1: # skinny range
        return random.uniform(95.00,120.00)
    elif n == 2 or n == 3 or n == 4 or n == 5: # normal range
        return random.uniform(120.00,215.00)
    elif n == 6: # big boi range
        return random.uniform(215.00,280.00)

def roll(n, d = 0): # rolling a dice. n is max, d is difficulty subtraction
    x = randint(1,(n - d))
    if x < 1:
        x = 1
    return x

def roll_scaled(): # percent roll, based on difficulty of play
    roll = randint(1, 100)
    if difficulty == 1:
        if roll >= 25:
            return True
        else:
            return False
    if difficulty == 2:
        if roll >= 35:
            return True
        else:
            return False
    if difficulty == 3:
        if roll >= 55:
            return True
        else:
            return False

def clr():
    os.system('cls' if os.name == 'nt' else 'clear')
    
# default cat setup
class Cat:
    def __init__(self, name='Meowzelbub', title='', breed='', age=0, weight=0.00, iskitten=False, eat=0, kills = 0, dateacquired = 0):
        self.name = name
        self.title = title
        self.breed = breed
        self.age = age
        self.weight = weight
        self.iskitten = iskitten
        self.eat = eat
        self.kills = kills
        self.dateacquired = dateacquired

# generates cat, names it, titles it, all the cat stuff
def generate_cat():
    global hascat
    age = random.randint(0, 15)  # Random age between 0 and 15 years
    iskitten = age <= 1
    if iskitten:
        n = roll(10)
        if n == 1:
            title = random.choice(kittentitles)
        else:
            title = ''
        name = random.choice(catnames) + '' + title
        weight = round(random.uniform(1, 5), 2)
    else:
        n = roll(10)
        if n == 1:
            title = random.choice(cattitles)
        else:
            title = ''
        name = random.choice(catnames) + '' + title
        weight = round(random.uniform(6, 15), 2)
    breed = random.choice(catbreeds)
    eat = weight * 0.10
    dateacquired = day
    hascat = True
    return Cat(name, title, breed, age, weight, iskitten, eat, dateacquired)

# the animal pen!  Currently only accounts for cats
def animals():
    global inventory, partycat, ghostcat, ghostcatvengeance, hascat
    clr()
    if hascat == False:
        print('''You do not have any cats.
              
              1) Continue''')
        choice = prompt_int()
        if choice == 1:
            return
    elif hascat == True:
        print(f'''
        Name: {partycat.name}
        Breed: {partycat.breed}
        Age: about {partycat.age} years old
        Weight: {partycat.weight:.2f} lbs

        {partycat.name} has slain {partycat.kills} creatures so far.
        {partycat.name} joined your party about {day - partycat.dateacquired} days ago.

        Having a cat in your party grants you a bonus to mechanical related
        events, and from your food stores they will eat about 10% of their
        body weight per day.

        ''')
        print(f'''
        1) Continue
        2) Release {partycat.name} into the wild
        3) Kill and butcher {partycat.name}''')
        choice = prompt_int()
        if choice == 1:
            return
        elif choice == 2:
            return # TODO: release the cat into the wild
        elif choice == 3:
            print(f'''If you butcher {partycat.name} you'll get about {partycat.weight * .75} lbs of good meat from it.
                  
                  Butcher {partycat.name}?
                  
                  1) Proceed
                  2) Do not butcher the cat''')
            choice = prompt_int()
            if choice == 1:
                inventory['food'] += (partycat.weight * .75)
                ghostcat = partycat
                ghostcatvengeance = True
                print(f'''
                      You butcher {partycat.name}.  You feel a great sadness.
                      
                      1) Return to trail.''')
                choice = prompt_int()
                if choice == 1:
                    clr()
                    time.sleep(randint(1,2))
                    x = randint(1,10)
                    y = randint(1, 10)
                    print(y * '\n', end='')
                    print(x * ' ', end='')
                    print(random.choice(['''you do not sleep that night''', '''something feels different''', f'''is that you, {partycat.name}?''', '''you no longer feel safe''', '''your party members detest you''', '''what have we done?''', '''you feel a presense''']))
                    time.sleep(gas * 1.75)
                    hascat = False
                    partycat = Cat
                    return
        
# default pawn setup
class Pawn:
    def __init__(self, name = 'John Smith', weight = 0.00, cond = 'Healthy', issick = False, ishungry = False, mourn = False, hunger = 0, exhaustion = 0, sickness = 0, isstarving = False, isdying = False, ismissing = False, isdead = False, causeofdeath = ''):
        self.name = name
        self.weight = weight
        self.cond = cond
        self.exhaustion = exhaustion
        self.issick = issick
        self.sickness = sickness
        self.ishungry = ishungry
        self.hunger = hunger
        self.isstarving = isstarving
        self.isdying = isdying
        self.ismissing = ismissing
        self.isdead = isdead
        self.causeofdeath = causeofdeath
        self.mourn = mourn

pawns = 4
pawn0 = Pawn()
pawn0.name = generate_name()
pawn0.weight = generate_weight()

pawn1 = Pawn()
pawn1.name = generate_name()
pawn1.weight = generate_weight()

pawn2 = Pawn()
pawn2.name = generate_name()
pawn2.weight = generate_weight()

pawn3 = Pawn()
pawn3.name = generate_name()
pawn3.weight = generate_weight()

pawn4 = Pawn()
pawn4.name = generate_name()
pawn4.weight = generate_weight()

# default wagon setup
class Wagon:
    def __init__(self, year=1970, make='Dodge', color='brown', body_style='two-door', engine_type='who fucking knows', transmission='automatic', mileage=100000, interior_features=None, accessories=None, condition=100):
        self.year = year
        self.make = make
        self.color = color
        self.body_style = body_style
        self.engine_type = engine_type
        self.transmission = transmission
        self.mileage = mileage
        self.interior_features = interior_features if interior_features is not None else []
        self.accessories = accessories if accessories is not None else []
        self.condition = condition

def generate_wagon():
    make = random.choice(randomcar_make)
    color = random.choice(randomcar_color)
    body_style = random.choice(randomcar_body_style)
    engine_type = random.choice(randomcar_engine_type)
    transmission = random.choice(randomcar_transmission)
    interior_features = random.sample(randomcar_interior_features, random.randint(1, 5))
    accessories = random.sample(randomcar_accessories, random.randint(1, 5))
    year = randint(1970, 2000)
    mileage = randint(50000, 350000)
    
    # Use keyword arguments to pass attributes to the Wagon constructor
    return Wagon(
        year=year,
        make=make,
        color=color,
        body_style=body_style,
        engine_type=engine_type,
        transmission=transmission,
        mileage=mileage,
        interior_features=interior_features,
        accessories=accessories
    )

# Generate a random wagon instance
wagon = generate_wagon()

pawndic = {
    1: pawn1,
    2: pawn2,
    3: pawn3,
    4: pawn4
}

# inventory intialization
inventory = {
    'pogs': 0,
    'slammers': 0,
    'food': 0,
    'toxen': 0,
    'rounds': 0,
    'iodine': 0,
    'medikits': 0,
    'spare parts': 0
}

 # default prices for Matt's General Store
storeinventory = {
    'food': .30,
    'toxen': 30,
    'rounds': 3,
    'iodine': 15,
    'medikits': 15,
    'spare parts': 15
}

# trait dictionary, if trait = true, then print 'Trait' etc.
trait = {
    'Agrarian Wisdom': False,
    'Keen Senses': False,
    'Mechanical Aptitude': False,
    'Keen Senses': False,
    'Raider\'s Ethos': False,
    'Expert Appraiser': False,
    'Physician': False,
    'Expert Hunter': False
}

# THIS SECTION IS FOR DRAWINGS AND ANIMATION
animated_tox_graze1 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
 ''  ||--w||    ''  ||--w||    (__,-.______,-._|
     ''   ''        ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze2 = f'''
                                      _____
                                     (     )
               (__)                 (_______)
(__)------'/   (..)------'/     ___/,__|____\\__
(..) ||--w||    ''  ||--w||    (__,-.______,-._|
 ''  ''   ''        ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze3 = f'''
                                      _____
                                     (     )
               (__)                 (_______)
(__)------'/   (..)------'/     ___/,__|____\\__
(..) ||--w||    ''  ||--w||    (__,-.______,-._|
 !!  ''   ''        ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze4 = f'''
                                      _____
                                     (     )
                                    (_______)
(__)------'/   (__)------'/     ___/,__|____\\__
(..) ||--w||   (..) ||--w||    (__,-.______,-._|
 ''  ''   ''    ''  ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze5 = f'''
                                      _____
                                     (     )
                                    (_______)
(__)------'/   (__)------'/     ___/,__|____\\__
(..) ||--w||   (..) ||--w||    (__,-.______,-._|
 !!  ''   ''    ''  ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze6 = f'''
                                      _____
                                     (     )
                                    (_______)
(__)------'/   (__)------'/     ___/,__|____\\__
(--) ||--w||   (..) ||--w||    (__,-.______,-._|
 !!  ''   ''    ''  ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze7 = f'''
                                      _____
                                     (     )
                                    (_______)
(__)------'/   (__)------'/     ___/,__|____\\__
(..) ||--w||   (--) ||--w||    (__,-.______,-._|
 ''  ''   ''    !!  ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze8 = f'''
                                      _____
                                     (     )
                                    (_______)
(__)------'/   (__)------'/     ___/,__|____\\__
(..) ||--w||   (--) ||--w||    (__,-.______,-._|
 ''  ''   ''    ''  ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze9 = f'''
                                      _____
                                     (     )
                                    (_______)
(__)------'/   (__)------'/     ___/,__|____\\__
(..) ||--w||   (..) ||--w||    (__,-.______,-._|
 ''  ''   ''    ''  ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze10 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(--)------'/   (..)------'/     ___/,__|____\\__
 ``  ||--w||    ''  ||--w||    (__,-.______,-._|
     ''   ''        ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze11 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (--)------'/     ___/,__|____\\__
 ``  ||--w||    ''  ||--w||    (__,-.______,-._|
     ''   ''        ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze12 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(--)------'/   (..)------'/     ___/,__|____\\__
 ''  ||--w||    ``  ||--w||    (__,-.______,-._|
     ''   ''        ''   ''       ` '      ` '
            Advancing the day...
     '''
animated_tox_graze13 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (--)------'/     ___/,__|____\\__
 ''  ||--w||    ``  ||--w||    (__,-.______,-._|
     ''   ''        ''   ''       ` '      ` '
            Advancing the day...
     '''



animated_tox_frame1 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
 ''  ||--w||    ''  ||--w||    (__,-.______,-._|
     ''   ''        ''   ''       ` '      ` '
            Advancing the day...
     '''

animated_tox_frame2 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
 ''  /\\--w/\\    ''  /\\--w/\\    (__.-,______.-,_|
    '  ' '  '      '  '  ' '      ' '      ' `
            Advancing the day...
     '''

animated_bridge_cross1 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
 ''  ||--w||    ''  ||--w||    (__,-.______,-._|
     ''   ''        ''   ''       ` '      ` '
{B}][][][][][][][][][][][][][][][][][][][][][][][][][][{D}
                 Crossing the bridge...
     '''

animated_bridge_cross2 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
 ''  /\\--w/\\    ''  /\\--w/\\    (__.-,______.-,_|
    '  ' '  '      '  '  ' '      ' '      ' `
{B}[][][][][][][][][][][][][][][][][][][][][][][][][][]{D}
                 Crossing the bridge...
     '''

animated_ford_frame0 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
 ''  /\\--w/\\    ''  /\\--w/\\    (__.-,______.-,_|
    '  ' '  '      '  '  ' '      ' '      ' `
            Fording the river...
     '''

animated_ford_frame1 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
 ''  ||--w||    ''  ||--w||    (__,-.______,-._|
     ''   ''        ''   ''       ` '      ` '
            Fording the river...
     '''

animated_ford_frame2 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
 ''  /\\--w/\\    ''  /\\--w/\\    (__.-,______.-,_|
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Fording the river...
     '''

animated_ford_frame3 =f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
 ''  ||--w||    ''  ||--w||    (__,-.______,-._|
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Fording the river...
     '''

animated_ford_frame4 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
{D}            Fording the river...
     '''

animated_ford_frame45 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(oo)------'/   (oo)------'/     ___/,__|____\\__
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Fording the river...
     '''

animated_ford_frame5 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Fording the river...
     '''

animated_ford_frame6 = f'''
                                      _____
                                     (     )
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Fording the river...
    '''

animated_ferry_frame2 = f'''

                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
{B}[][][][][][][][][][][][][][][][][][][]][][[][][][][]
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Ferrying across the river...
     '''

animated_ferry_frame1 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
{B}[][][][][][][][][][][][][][][][][][][]][][[][][][][]
[][][][][][][][][][][][][][][][][][][]][][[][][][][]
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Ferrying across the river...
     '''

animated_ferry_frame4 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
{B}[][][][][][][][][][][][][][][][][][][]][][[][][][][]
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Ferrying across the river...
     '''

animated_ferry_frame3 = f'''
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
{B}[][][][][][][][][][][][][][][][][][][]][][[][][][][]
[][][][][][][][][][][][][][][][][][][]][][[][][][][]
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Ferrying across the river...
     '''

animated_caulk_frame1 = f'''
                                      _____
                                     (     )
                                    (_______)
(__)           (__)             ___/,__|____\\__
(..)------'/   (..)------'/    {B}[][][][][][][][][]
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{B}[][][][][][][][][]{A}~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Floating across the river...
     '''

animated_caulk_frame2 = f'''
                                      
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{B}[][][][][][][][][]{A}~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{B}[][][][][][][][][]{A}~~~{D}
            Floating across the river...
     '''

animated_caulk_frame25 = f'''
                                      
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{B}[][][][][][][][][]{A}~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Floating across the river...
     '''

animated_caulk_frame3 = f'''
                                      
                                      _____
                                     (     )
(__)           (__)                 (_______)
(..)------'/   (..)------'/     ___/,__|____\\__
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Floating across the river...
     '''

animated_caulk_frame4 = f'''
                                      
                                     
                                      _____
(__)           (__)                  (     )
(..)------'/   (..)------'/         (_______)
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Floating across the river...
     '''

animated_caulk_frame5 = f'''
                                      
                                     
                                     
(__)           (__)                   _____
(..)------'/   (..)------'/          (     )
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Floating across the river...
     '''

animated_caulk_frame6 = f'''
                                      
                                     
                                     
(__)           (__)                   _____
(oo)------'/   (oo)------'/          (     )
{A}~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~{D}
            Floating across the river...
     '''
animation_disc_throw0 = f'''










'''

animation_disc_throw1 = f'''

                        POWER:   +-+     
          ._________.            | | 8
         /           \\           | | 7
        /         ____\\_         | | 6
       /         (______ )\\      | | 5
      (                 (  \\     | | 4
       \\              /_    \\    | | 3
        \\.__________./  \\    \\   | | 2
                         |    |  |+| 1
'''

animation_disc_throw2 = f'''

                        POWER:   +-+     
                                 | | 8
          ._________.            | | 7
         /           \\           | | 6
        /         ____\\_         | | 5
       /         (______ )\\      | | 4
      (                 (  \\     | | 3
       \\              /_    \\    |+| 2
        \\.__________./  \\    \\   |+| 1
'''

animation_disc_throw3 = f'''

                        POWER:   +-+     
                                 | | 8
          ._________.            | | 7
         /           \\           | | 6
        /         ____\\_         | | 5
       /         (______ )\\      | | 4
      (                 (  \\     |+| 3
       \\              /_    \\    |+| 2
        \\.__________./  \\    \\   |+| 1
'''

animation_disc_throw4 = f'''

                        POWER:   +-+     
                                 | | 8
                                 | | 7
          ._________.            | | 6
         /           \\           | | 5
        /         ____\\_         |+| 4
       /         (______ )\\      |+| 3
      (                 (  \\     |+| 2
       \\              /_    \\    |+| 1
'''

animation_disc_throw5 = f'''

                        POWER:   +-+     
                                 | | 8
                                 | | 7
          ._________.            | | 6
         /           \\           |+| 5
        /         ____\\_         |+| 4
       /         (______ )\\      |+| 3
      (                 (  \\     |+| 2
       \\              /_    \\    |+| 1
'''

animation_disc_throw6 = f'''

                        POWER:   +-+     
                                 | | 8
                                 | | 7
                                 |+| 6
          ._________.            |+| 5
         /           \\           |+| 4
        /         ____\\_         |+| 3
       /         (______ )\\      |+| 2
      (                 (  \\     |+| 1
'''

animation_disc_throw7 = f'''

                        POWER:   +-+     
                                 | | 8
                                 |+| 7
                                 |+| 6
          ._________.            |+| 5
         /           \\           |+| 4
        /         ____\\_         |+| 3
       /         (______ )\\      |+| 2
      (                 (  \\     |+| 1
'''

animation_disc_throw8 = f'''

                        POWER:   +-+     
                                 |+| 8
                                 |+| 7
                                 |+| 6
                                 |+| 5
          ._________.            |+| 4
         /           \\           |+| 3
        /          ___\\_         |+| 2
       /         (______ )       |+| 1
'''

basket_distance_400 = '''

               
                 _
                 T






'''

basket_distance_300 = '''

               
                 _
                {|}
                 |





'''

basket_distance_200 = '''

                 ___  
                {|||}
                {|||}
                 \\|/ 
                  |





'''

basket_distance_100 = '''

              ««««+»»»»
              {||{|}||}
              {||{|}||}
              {||{|}||}
               \\\\\\|///
               ±±±±±±±
                  |
                  |
                  |

'''

printmap = f'''
        {Y}Independence, MO{D}
                |
            (102 miles)
                |
        {A}Kansas River Crossing{D}
                |
            (83 miles)
                |
        {A}Big Blue River Crossing{D}
                |
            (119 miles)
                |
          {B}Fort Kearney{D}
                |
            (250 miles)
                |
          {G}Chimney Rock{D}
                |
            (86 miles)
                |
            {B}Fort Laramie{D}
                |
            (190 miles)
                |
         {G}Independence Rock{D}
                |
            (102 miles)
                |
            {Y}South Pass{D}
            /       \\
    (57 miles)  (125 miles)
        |            |
    {A}Green River{D}  {B}Fort Bridger{D}
        |            |
    (144 miles) (162 miles)
           \\       /
          {G}Soda Springs{D}
              |
          (57 miles)
              |
          {B}Fort Hall{D}
              |
          (182 miles)
              |
     {A}Snake River Crossing{D}
              |
          (114 miles)
              |
          {B}Fort Boise{D}
              |
          (160 miles)
              |
          {G}Blue Mountains{D}
           /          \\
    (55 miles)         /
        |        (125 miles)
{B}Fort Walla Walla{D}     /
        |           /
    (120 miles)    /
         \\        /
         {Y}The Dalles{D}
        /          \\
    (100 miles) {A}Columbia River{D}
{G}Barlow Trail Road{D} (86 miles)
        |            |
        |         {Y}Portland{D}
    (100 miles)     /
         \\    (50 miles)
          \\      /
    {G}Williamette Valley{D}
            |
        (250 miles)
            |
         {Y}Roseburg{D}
'''




# this was code to generate whether there would be grass or a T representing the basket, but it's unfinished
# '''i = 'T'
# xdg50 = print(f'{w}i{d}' if distance_to_basket < 50 else print('.'))'''
          
def disc_throw_animation(distance): # CURRENT PROBLEM: animation is supposed to show flag position relative to 
                                    # disc but it kind of does but doesn't?  Like it's supposed to kind of
                                    # indicate when the player overshoots the basket but it kinda doesn't?
    o = '{|}'
    distancethrown = 0
    # clr()
    n = 7.5
    l = int(round(distance / n))
    s = ''
    w = 'disc'
    while True:
        clr()
        s += ' '
        n += 7.5
        distancethrown = n - 7.5
        print(f''' don't know what's up with the basket in the animation!
              {distancethrown:.2f} yds.
                
          o ,{s}{w}
         /V'  {' ' * l}{o}
    o    / \\..v..........v...........v....v.....v......v..........
  .        .         .         .         .         .         .
        ''')
        time.sleep(gas * .2)
        if n >= distance:
            time.sleep(1)
            break

def animate_frames_stopped():
    clr()
    print(animated_tox_frame1)
    time.sleep(gas * 3)

def animate_frames_moving():
    clr()
    print(animated_tox_frame1)
    time.sleep(gas)
    clr()
    print(animated_tox_frame2)
    time.sleep(gas)
    clr()
    print(animated_tox_frame1)
    time.sleep(gas)
    clr()
    print(animated_tox_frame2)
    time.sleep(gas)
    clr()
    print(animated_tox_frame1)
    time.sleep(gas)
    clr()
    print(animated_tox_frame2)
    time.sleep(gas)
    clr()
    print(animated_tox_frame1)
    time.sleep(gas)
    clr()
    print(animated_tox_frame2)

def animate_graze():
    clr()
    print(animated_tox_graze1)
    time.sleep(gas)
    clr()
    print(animated_tox_graze2)
    time.sleep(gas)
    clr()
    print(animated_tox_graze3)
    time.sleep(gas)
    clr()
    print(animated_tox_graze4)
    time.sleep(gas)
    clr()
    print(animated_tox_graze5)
    time.sleep(gas)
    clr()
    print(animated_tox_graze6)
    time.sleep(gas)
    clr()
    print(animated_tox_graze7)
    time.sleep(gas)
    clr()
    print(animated_tox_graze8)
    time.sleep(gas)
    clr()
    print(animated_tox_graze9)
    time.sleep(gas)
    clr()
    print(animated_tox_graze10)
    time.sleep(gas)
    clr()
    print(animated_tox_graze11)
    time.sleep(gas)
    clr()
    print(animated_tox_graze12)
    time.sleep(gas)
    clr()
    print(animated_tox_graze13)
    time.sleep(gas)

def animate_bridge_crossing():
    clr()
    print(animated_bridge_cross1)
    time.sleep(gas)
    clr()
    print(animated_bridge_cross2)
    time.sleep(gas)
    clr()
    print(animated_bridge_cross1)
    time.sleep(gas)
    clr()
    print(animated_bridge_cross2)
    time.sleep(gas)
    clr()
    print(animated_bridge_cross1)
    time.sleep(gas)
    clr()
    print(animated_bridge_cross2)
    time.sleep(gas)
    clr()
    print(animated_bridge_cross1)
    time.sleep(gas)
    clr()
    print(animated_bridge_cross2)
    time.sleep(gas * 2)

def animate_ford_success():
    clr()
    print(animated_ford_frame1)
    time.sleep(gas)
    clr()
    print(animated_ford_frame2)
    time.sleep(gas)
    clr()
    print(animated_ford_frame3)
    time.sleep(gas)
    clr()
    print(animated_ford_frame2)
    time.sleep(gas)
    clr()
    print(animated_ford_frame3)
    time.sleep(gas)
    clr()
    print(animated_ford_frame2)
    time.sleep(gas)
    clr()
    print(animated_ford_frame4)
    time.sleep(gas * 6)
    clr()
    print(animated_ford_frame2)
    time.sleep(gas)
    clr()
    print(animated_ford_frame3)
    time.sleep(gas)
    clr()
    print(animated_ford_frame2)
    time.sleep(gas)
    clr()
    print(animated_ford_frame1)
    time.sleep(gas)
    clr()
    print(animated_ford_frame0)
    time.sleep(gas)

def animate_ford_failure():
    clr()
    print(animated_ford_frame1)
    time.sleep(gas)
    clr()
    print(animated_ford_frame2)
    time.sleep(gas)
    clr()
    print(animated_ford_frame3)
    time.sleep(gas)
    clr()
    print(animated_ford_frame2)
    time.sleep(gas)
    clr()
    print(animated_ford_frame3)
    time.sleep(gas)
    clr()
    print(animated_ford_frame2)
    time.sleep(gas)
    clr()
    print(animated_ford_frame4)
    time.sleep(gas * 4)
    clr()
    print(animated_ford_frame45)
    time.sleep(0.25)
    clr()
    print(animated_ford_frame5)
    time.sleep(gas * 4)
    clr()
    print(animated_ford_frame6)
    time.sleep(gas * 2)
    clr()
    print(animated_ford_frame6)
    time.sleep(gas)

def animate_caulk_success():
    clr()
    print(animated_caulk_frame1)
    time.sleep(gas * 2)
    clr()
    print(animated_caulk_frame2)
    time.sleep(gas)
    clr()
    print(animated_caulk_frame25)
    time.sleep(gas)
    clr()
    print(animated_caulk_frame1)
    time.sleep(gas * 2)
    clr()
    print(animated_caulk_frame2)
    time.sleep(gas)
    clr()
    print(animated_caulk_frame25)
    time.sleep(gas)
    clr()
    print(animated_caulk_frame1)
    time.sleep(gas * 2)

def animate_caulk_failure():
    clr()
    print(animated_caulk_frame1)
    time.sleep(gas * 2)
    clr()
    print(animated_caulk_frame2)
    time.sleep(gas)
    clr()
    print(animated_caulk_frame25)
    time.sleep(gas)
    clr()
    print(animated_caulk_frame1)
    time.sleep(gas)
    clr()
    print(animated_caulk_frame2)
    time.sleep(gas)
    clr()
    print(animated_caulk_frame25)
    time.sleep(gas)
    clr()
    print(animated_caulk_frame3)
    time.sleep(gas * 2)
    clr()
    print(animated_caulk_frame4)
    time.sleep(gas * 2)
    clr()
    print(animated_caulk_frame5)
    time.sleep(gas * 3)
    clr()
    print(animated_caulk_frame6)
    time.sleep(gas * 2)

def animate_ferry_success():
    clr()
    print(animated_ferry_frame1)
    time.sleep(gas)
    clr()
    print(animated_ferry_frame2)
    time.sleep(gas)
    clr()
    print(animated_ferry_frame3)
    time.sleep(gas)
    clr()
    print(animated_ferry_frame4)
    time.sleep(gas)
    clr()
    print(animated_ferry_frame1)
    time.sleep(gas)
    clr()
    print(animated_ferry_frame2)
    time.sleep(gas)
    clr()
    print(animated_ferry_frame3)
    time.sleep(gas)
    clr()
    print(animated_ferry_frame4)
    time.sleep(gas)

def montage():
    animate_frames_moving()
    animate_caulk_failure()
    animate_ferry_success()
    animate_frames_moving()
    animate_ford_failure()
    animate_bridge_crossing()
    animate_frames_moving()
    animate_ford_success()
    animate_frames_moving()
    animate_caulk_success()
    animate_frames_stopped()
    animate_graze()
    animate_frames_moving()
    animate_graze()
    animate_graze()

#####################################################################################################################################
########################################################## DISCGOLF!!! ##############################################################

def discgolf_generate():
    global par, distance_to_basket
    distance_to_basket = float(randint(200,600))
    if distance_to_basket < 400:
        par = 3
    elif distance_to_basket >= 400 and distance_to_basket < 500:
        par = 4
    elif distance_to_basket >= 500:
        par = 5
    
def discgolf():
    global beginloop, strokecount, distance_to_basket, actual_throw, powerlevel, totalstrokes
    global basket_distance_100, basket_distance_200, basket_distance_300, basket_distance_400
    global animation_disc_throw1, animation_disc_throw2, animation_disc_throw3, animation_disc_throw4, animation_disc_throw5, animation_disc_throw6, animation_disc_throw7, animation_disc_throw8
    clr()
    if beginloop == True:
        print(f'''Disc Golf!
              
        Your total score for the trail so far is {totalstrokes}
            
        1) Play Disc Golf
        2) Return to the trail''')
        choice = prompt_int()
        if choice == 2:
            return
        else:
            discgolf_generate()
            strokecount = 1
            beginloop = False
            discgolf()
    distance_to_basket = abs(distance_to_basket)
    if distance_to_basket < 10:
        clr()
        beginloop = True
        totalstrokes += (strokecount - 1) -  par
        print(f'''You made it!
              
              That was a par {par} course, and took you {strokecount - 1} strokes.

              Your total score for the trail so far is {totalstrokes}

              1) Another round
              2) Return to the trail
              ''')
        choice = prompt_int()
        if choice == 1:
            discgolf()
        elif choice == 2:
            return
        
    print(f'''
    Stroke: {strokecount}
    Distance to basket: {distance_to_basket:.2f} yds.
    Last throw: {actual_throw:.2f} yds at power level {powerlevel}
    ''')
    if distance_to_basket >= 400:
        basket_ascii = basket_distance_400
    elif distance_to_basket >= 300:
        basket_ascii = basket_distance_300
    elif distance_to_basket >= 200:
        basket_ascii = basket_distance_200
    else:
        basket_ascii = basket_distance_100
    print(basket_ascii)
    print(animation_disc_throw1)
    print(f'''
    Set throw strength (1 to 8):''')
    choice = prompt_int()
    if choice == 1:
        clr()
        throw_power = 10
        powerlevel = 1
        print(f'''
    Stroke: {strokecount}
    Distance to basket: {distance_to_basket:.2f} yds.

    ''')
        print(basket_ascii)
        print(animation_disc_throw1)
        print(f'''
        1) Throw
        ''')
        choice = prompt_int()
        if choice == 1:
            throw_power_low = throw_power * 0.8
            throw_power_high = throw_power * 1.2
            actual_throw = random.uniform(throw_power_low, throw_power_high)
            distance_to_basket -= actual_throw
            strokecount += 1
            disc_throw_animation(actual_throw)
            time.sleep(gas * 3)
            discgolf()
    elif choice == 2:
        clr()
        throw_power = 20
        powerlevel = 2
        print(f'''
    Stroke: {strokecount}
    Distance to basket: {distance_to_basket:.2f} yds.

    ''')
        print(basket_ascii)
        print(animation_disc_throw2)
        print(f'''
        1) Throw''')
        choice = prompt_int()
        if choice == 1:
            throw_power_low = throw_power * 0.75
            throw_power_high = throw_power * 1.2
            actual_throw = random.uniform(throw_power_low, throw_power_high)
            distance_to_basket -= actual_throw
            strokecount += 1
            disc_throw_animation(actual_throw)
            time.sleep(gas * 3)
            discgolf()
    elif choice == 3:
        clr()
        throw_power = 30
        powerlevel = 3
        print(f'''
    Stroke: {strokecount}
    Distance to basket: {distance_to_basket:.2f} yds.

    ''')
        print(basket_ascii)
        print(animation_disc_throw3)
        print(f'''
            1) Throw''')
        choice = prompt_int()
        if choice == 1:
            throw_power_low = throw_power * 0.75
            throw_power_high = throw_power * 1.2
            actual_throw = random.uniform(throw_power_low, throw_power_high)
            distance_to_basket -= actual_throw
            strokecount += 1
            disc_throw_animation(actual_throw)
            time.sleep(gas * 3)
            discgolf()
    elif choice == 4:
        powerlevel = 4
        clr()
        throw_power = 50
        print(f'''
    Stroke: {strokecount}
    Distance to basket: {distance_to_basket:.2f} yds.

    ''')
        print(basket_ascii)
        print(animation_disc_throw4)
        print(f'''
            1) Throw''')
        choice = prompt_int()
        if choice == 1:
            throw_power_low = throw_power * 0.75
            throw_power_high = throw_power * 1.2
            actual_throw = random.uniform(throw_power_low, throw_power_high)
            distance_to_basket -= actual_throw
            strokecount += 1
            disc_throw_animation(actual_throw)
            time.sleep(gas * 3)
            discgolf()
    elif choice == 5:
        powerlevel = 5
        clr()
        throw_power = 90
        print(f'''
    Stroke: {strokecount}
    Distance to basket: {distance_to_basket:.2f} yds.

    ''')
        print(basket_ascii)
        print(animation_disc_throw5)
        print(f'''
            1) Throw''')
        choice = prompt_int()
        if choice == 1:
            throw_power_low = throw_power * 0.75
            throw_power_high = throw_power * 1.2
            actual_throw = random.uniform(throw_power_low, throw_power_high)
            distance_to_basket -= actual_throw
            strokecount += 1
            disc_throw_animation(actual_throw)
            time.sleep(gas * 3)
            discgolf()
    elif choice == 6:
        clr()
        throw_power = 140
        powerlevel = 6
        print(f'''
    Stroke: {strokecount}
    Distance to basket: {distance_to_basket:.2f} yds.

    ''')
        print(basket_ascii)
        print(animation_disc_throw6)
        print(f'''
        1) Throw''')
        choice = prompt_int()
        if choice == 1:
            throw_power_low = throw_power * 0.75
            throw_power_high = throw_power * 1.2
            actual_throw = random.uniform(throw_power_low, throw_power_high)
            distance_to_basket -= actual_throw
            strokecount += 1
            disc_throw_animation(actual_throw)
            time.sleep(gas * 3)
            discgolf()
    elif choice == 7:
        clr()
        throw_power = 230
        powerlevel = 7
        print(f'''
    Stroke: {strokecount}
    Distance to basket: {distance_to_basket:.2f} yds.

    ''')
        print(basket_ascii)
        print(animation_disc_throw7)
        print(f'''
            1) Throw''')
        choice = prompt_int()
        if choice == 1:
            throw_power_low = throw_power * 0.75
            throw_power_high = throw_power * 1.2
            actual_throw = random.uniform(throw_power_low, throw_power_high)
            distance_to_basket -= actual_throw
            strokecount += 1
            disc_throw_animation(actual_throw)
            time.sleep(gas * 3)
            discgolf()
    elif choice == 8:
        clr()
        throw_power = 370
        powerlevel = 8
        print(f'''
    Stroke: {strokecount}
    Distance to basket: {distance_to_basket:.2f} yds.

    ''')
        print(basket_ascii)
        print(animation_disc_throw8)
        print(f'''
            1) Throw''')
        choice = prompt_int()
        if choice == 1:
            throw_power_low = throw_power * 0.75
            throw_power_high = throw_power * 1.2
            actual_throw = random.uniform(throw_power_low, throw_power_high)
            distance_to_basket -= actual_throw
            strokecount += 1
            disc_throw_animation(actual_throw)
            time.sleep(gas * 3)
            discgolf()

#####################################################################################################################################
###################################### END OF DISC GOLF #############################################################################

# these descriptions are to illustrate the environment en route to the destination; actual
# destination descriptions are triggered by the landmark function.
# These descriptions are for things like, how rocky the path is, some flavor, primarily
# they're a guidwe to set up pace and conditions variables.  They're chat-gpt generated
# and should be replaced later with not-Chat-GPT stuff and with an apocalyptic flair.
destinationdesc = {
    'Kansas River Crossing': '''Between Independence and Kansas River
    
Between Independence, Missouri, and the Kansas River in the early 1800s,
the geography of the region was defined by expansive prairies
interspersed with woodlands, rolling hills, and fertile river valleys.
The Kansas River served as a prominent feature, providing vital
transportation and fertile land for farming. Creeks, streams, and springs
dotted the landscape, offering essential water sources. The area supported
diverse wildlife and was inhabited by various Native American tribes,
influencing the cultural and ecological dynamics of the region. This vast
and diverse landscape played a significant role in shaping the patterns of
settlement, trade, and exploration during that era.
''',
    'Big Blue River Crossing': '''Between Kansas River and Big Blue River
    
The geographical terrain between the Big Blue River and the Kansas River during the early 1800s encompassed predominantly rolling prairies interspersed with occasional clusters of woodlands. The Big Blue River, a significant geographical landmark in the region, flowed through the landscape, contributing to the formation of fertile river valleys that supported agricultural activities and facilitated transportation. The relatively flat topography of the prairies, characterized by expansive grasslands and intermittent shrubbery, provided ample grazing grounds for bison and other wildlife. The Kansas River, with its meandering course, played a crucial role in the geographical and economic dynamics of the area, serving as a vital water source for indigenous communities and early settlers alike. The convergence of these natural features influenced the patterns of human settlement, trade routes, and interactions with indigenous populations during this historical epoch.
''',
    'Fort Kearney': '''Between Big Blue River and Fort Kearney

The geographical landscape between the Big Blue River and Fort Kearney in the early 1800s comprised vast stretches of rolling prairies punctuated by occasional clusters of woodlands and riverine corridors. The Big Blue River, a prominent geographical feature in the region, traversed the terrain, contributing to the formation of fertile valleys and facilitating transportation and trade. The prairie expanse, characterized by undulating grasslands and intermittent shrubbery, provided habitat for diverse flora and fauna, including bison herds that roamed the plains. Fort Kearney, strategically situated along the Platte River, served as a pivotal outpost for westward expansion and trade, offering a crucial resupply point for travelers journeying along the Oregon and California Trails. The convergence of natural features and human settlements in this geographical area influenced the patterns of exploration, migration, and commerce during this period of American history.
''',
    'Chimney Rock': '''Between Fort Kearney and Chimney Rock

The geographical region between Fort Kearney and Chimney Rock in the early 1800s comprised a transition from the relatively flat prairies to the beginning of the rugged terrain of the Rocky Mountains. The Platte River, a notable waterway in the area, meandered through expansive grasslands, providing a vital water source for travelers and wildlife. As travelers ventured westward, the landscape gradually transformed, with the emergence of low hills and rocky outcrops marking the approach to the iconic Chimney Rock formation. This area was characterized by sparse vegetation, with hardy grasses and shrubs adapted to the arid conditions. Chimney Rock itself, a towering natural spire rising from the plains, served as a prominent landmark and navigational point for pioneers making their way along the Oregon and California Trails. The terrain between Fort Kearney and Chimney Rock posed both challenges and opportunities for early settlers, shaping their experiences and influencing the course of westward expansion in the United States.
''',
    'Fort Laramie': '''Between Chimney Rock and Fort Laramie

The terrain between Chimney Rock and Fort Laramie during the early 1800s featured a transition from the relatively flat prairies to the more rugged landscapes of the Rocky Mountains. As travelers progressed westward along the Oregon and California Trails, they encountered rolling hills, intermittent streams, and scattered stands of timber. The North Platte River, flowing in a generally westerly direction, provided a crucial water source for both humans and livestock amid the arid surroundings. The region's topography became increasingly varied, with occasional bluffs and buttes punctuating the landscape. Fort Laramie, situated along the North Platte River, served as a significant trading post and military outpost, offering respite and provisions to weary travelers. This stretch of terrain presented both opportunities and challenges for pioneers, as they navigated the rugged terrain while striving to reach their destinations in the western territories.
''',
    'Independence Rock': '''Between Fort Laramie and Independence ROck

The stretch of land between Fort Laramie and Independence Rock during the early 1800s traversed diverse terrains, showcasing a blend of plains, valleys, and low-lying hills. As pioneers journeyed westward along the Oregon and California Trails, they encountered vast expanses of grasslands interspersed with occasional clusters of shrubs and small trees. The North Platte River continued to accompany travelers on their route, offering a vital water source amidst the arid landscape. Along this segment, travelers also passed through valleys carved by tributaries of the North Platte River, providing fertile ground for vegetation and potential camping sites. Independence Rock, a prominent granite outcropping rising from the surrounding plains, served as a notable landmark and resting place for travelers, offering shelter and a vantage point to survey the surrounding terrain. This portion of the journey presented pioneers with opportunities for rest and replenishment as they progressed towards their destinations in the western territories.
''',
    'South Pass': '''Between Independence Rock and South Pass

Between South Pass and Independence Rock, the terrain gradually transitioned from the relatively flat expanses of the Great Plains to more rugged and undulating landscapes characteristic of the Rocky Mountains' eastern foothills. Pioneers traveling along the Oregon and California Trails encountered rolling hills and intermittent streams as they traversed this region. The Sweetwater River, a prominent waterway, meandered through wide valleys, providing essential water sources for both humans and livestock. The landscape was dotted with occasional stands of trees, offering respite from the sun and wind. Independence Rock, a massive granite formation rising abruptly from the surrounding terrain, served as a significant landmark and resting point for travelers. Its imposing presence signaled progress on the journey westward and provided a memorable landmark in the otherwise expansive and featureless landscape.
''',
    'Green River': '''Between South Pass and Green River

Between South Pass and Green River, pioneers encountered a landscape marked by the expansive valleys and meandering waterways of the Sweetwater River basin. Rolling hills gradually gave way to more rugged terrain as travelers approached the Green River, a vital watercourse that cut through the region. The river, with its swift currents and rocky banks, posed both challenges and opportunities for travelers. Crossing points along the Green River were significant milestones on the journey westward, requiring careful navigation and coordination among wagon trains. The surrounding landscape featured sparse vegetation and occasional clusters of trees, offering limited resources for sustenance and shade. Despite the harsh conditions, the area provided a sense of progress for pioneers nearing the midpoint of their arduous trek across the western frontier.
''',
    'Soda Springs from Green River': '''Between Green River and Soda Springs

Between Soda Springs and Green River, travelers traversed a diverse landscape characterized by rugged terrain, natural springs, and sparse vegetation. Departing from the soothing thermal waters of Soda Springs, pioneers encountered arid plains and rolling hills dotted with sagebrush and scrub vegetation. The journey took them through narrow mountain passes and across shallow streams, where they navigated rocky terrain and steep inclines. As they approached Green River, the landscape transitioned to a more verdant environment, with the riverbanks providing vital water sources for humans and livestock alike. The region's natural beauty, marked by towering cliffs and expansive vistas, offered a brief respite from the challenges of the trail, while also serving as a reminder of the vastness and majesty of the American West.
''',
    'Fort Bridger': '''Between South Pass and Fort Bridger

Between Fort Bridger and South Pass, travelers navigated a stretch of the trail characterized by rugged terrain and expansive vistas. Departing from the fort, the trail led through mountainous terrain, with steep ascents and descents challenging both man and beast. As pioneers ascended into higher elevations, they encountered dense forests of pine and fir, providing some relief from the harsh elements but also presenting obstacles such as fallen trees and rocky terrain. The trail then descended into wide valleys, where travelers found respite in the form of grassy meadows and clear streams. Despite the scenic beauty of the surroundings, travelers remained vigilant for potential hazards such as inclement weather and encounters with indigenous peoples. As they approached South Pass, the landscape gradually opened up into vast expanses of rolling hills and open plains, offering a glimpse of the vastness that lay ahead on their journey westward.
''',
    'Soda Springs from Fort Bridger': '''Between Fort Bridger and Soda Springs

Between Soda Springs and Fort Bridger, travelers encountered a rugged and varied landscape marked by mountainous terrain, winding rivers, and sparse vegetation. Departing from the natural springs of Soda Springs, pioneers journeyed through narrow mountain passes and across rocky plateaus, navigating challenging terrain as they ascended and descended steep slopes. The route meandered alongside tranquil streams and through dense forests, providing both obstacles and resources for weary travelers. As they approached Fort Bridger, the terrain gradually leveled out, offering expansive views of the surrounding valleys and distant mountain ranges. Despite the hardships of the journey, travelers found solace in the natural beauty of the landscape and the promise of safety and resupply awaiting them at the fort.
''',
    'Fort Hall': '''Between Fort Bridger and Fort Hall

Between Fort Bridger and Fort Hall, pioneers traversed a rugged and arduous stretch of the trail marked by diverse terrain and challenging conditions. Departing from Fort Bridger, travelers faced steep mountain passes and narrow valleys as they navigated through the Rocky Mountains. The trail meandered through dense forests, where dense foliage and rocky outcrops posed obstacles to progress. As travelers descended from the mountains, they encountered vast stretches of high desert characterized by sparse vegetation and extreme temperatures. Water sources were scarce, and travelers relied on strategically placed springs and streams for replenishment. The trail then led through rugged canyons and across dry riverbeds, presenting further challenges to wagons and livestock. Despite the harsh conditions, the route offered breathtaking views of towering peaks and expansive vistas. Finally, as pioneers approached Fort Hall, the landscape transitioned to rolling plains dotted with sagebrush and occasional stands of cottonwood trees, signaling their arrival at a vital trading post on the Oregon Trail.
''',
    'Snake River Crossing': '''Between Fort Hall and Snake River

Between Fort Hall and Snake River, pioneers traversed a relatively flat yet challenging terrain marked by arid landscapes and the formidable obstacle of the Snake River. Departing from Fort Hall, travelers ventured across expansive prairies and open grasslands, where the absence of natural shade and limited water sources posed significant challenges. The trail followed a meandering course through vast sagebrush flats, occasionally interrupted by rugged terrain and steep ravines. Upon reaching the Snake River, pioneers encountered a formidable barrier, with its swift currents and steep banks making fording treacherous. Many travelers opted to raft or ferry their wagons and belongings across the river, while others sought out shallower crossings during low water seasons. Despite the obstacles, the route offered stunning views of the Snake River's winding path through rugged canyons and towering bluffs. After safely crossing the river, pioneers continued their journey through the rolling hills and grasslands of the Snake River Plain, pressing onward toward their destination on the Oregon Trail.
''',
    'Fort Boise': '''Between Snake River and Fort Boise

Between Snake River and Fort Boise, pioneers traversed a diverse landscape characterized by rugged terrain, river crossings, and expansive prairies. Departing from the Snake River, travelers navigated through rolling hills and grasslands, encountering occasional patches of dense vegetation along the way. The journey often involved crossing smaller rivers and streams, which required careful navigation to avoid hazardous currents and steep banks. As pioneers advanced further westward, they approached the Boise River, a significant waterway that provided a vital lifeline for both travelers and local wildlife. Crossing the Boise River presented its own set of challenges, with travelers relying on makeshift rafts or ferries to transport wagons and supplies across its swift currents. After successfully navigating the river, travelers continued their journey across the open plains and semi-arid landscapes that characterized the region surrounding Fort Boise. The area's sparse vegetation and arid climate posed additional challenges, requiring pioneers to carefully manage their water and food supplies as they made their way toward their final destination on the Oregon Trail.
''',
    'Blue Mountains': '''Between Fort Boise and Blue Mountains

Between Fort Boise and the Blue Mountains, pioneers traversed a varied landscape that transitioned from the arid plains of the Snake River Valley to the rugged terrain of the mountainous region. Departing from Fort Boise, travelers faced the daunting task of crossing vast expanses of open terrain, characterized by sparse vegetation and occasional rock formations. The journey involved navigating through narrow valleys and winding trails as they ascended into higher elevations towards the Blue Mountains. Along the route, travelers encountered diverse wildlife and natural features, including rivers, streams, and dense forests. The ascent into the Blue Mountains posed significant challenges, with steep inclines and rugged terrain testing the endurance of both pioneers and their livestock. As they climbed higher, travelers were rewarded with panoramic views of the surrounding landscape, offering glimpses of the distant peaks that marked their progress along the Oregon Trail. Despite the rugged terrain, the journey through the Blue Mountains provided opportunities for respite and reflection, as pioneers paused to rest and replenish their supplies before continuing their westward trek toward the final leg of their journey.
''',
    'Fort Walla Walla': '''Between Blue Mountains and Fort Walla Walla

Between the Blue Mountains and Fort Walla Walla, travelers traversed a region marked by a transition from mountainous terrain to more open valleys and plains. Departing from the rugged landscape of the Blue Mountains, pioneers descended into lower elevations, where the terrain gradually leveled out into rolling hills and wide valleys. The journey took them through stretches of grassland and shrub-steppe, with occasional stands of trees along riverbanks and streams. Travelers encountered several water sources, including rivers and creeks, which provided vital resources for drinking water and irrigation. As they moved westward, pioneers navigated through a mix of natural landscapes and open spaces, with panoramic views of the surrounding countryside. The region was inhabited by diverse wildlife, including deer, elk, and smaller mammals, which often provided opportunities for hunting and foraging. Despite the relatively milder terrain compared to the mountainous sections of the trail, travelers still faced challenges such as unpredictable weather, rough roads, and the need for careful navigation through unfamiliar territory. Along the way, they passed by landmarks such as river crossings and natural formations, each marking a milestone on their journey towards Fort Walla Walla and the final stages of their westward migration.
''',
    'The Dalles from Fort Walla Walla': '''Between Fort Walla Walla and The Dalles

Between Fort Walla Walla and The Dalles, travelers encountered a landscape characterized by the convergence of the Columbia River Gorge and the arid interior plateau. Departing from Fort Walla Walla, pioneers followed a route that led them along the banks of the Columbia River, navigating through the dramatic terrain of the gorge. The Columbia River, with its powerful currents and steep cliffs, presented both challenges and opportunities for travelers, serving as a vital waterway for transportation and a source of sustenance. As they journeyed westward, pioneers traversed a region marked by rugged terrain, towering rock formations, and dense forests clinging to the slopes of the gorge. The landscape transitioned from the semi-arid conditions of the plateau to the more temperate climate of the river valley, supporting a diverse array of plant and animal life. Travelers encountered a variety of natural features along the way, including waterfalls, rapids, and basalt cliffs, which added to the scenic beauty of the journey. Despite the awe-inspiring landscapes, travelers faced hazards such as treacherous river crossings, narrow trails carved into the cliffs, and the risk of encountering hostile indigenous tribes. Nevertheless, the route offered access to important resources such as fish from the river and game from the surrounding forests, providing sustenance for the journey ahead. As pioneers approached The Dalles, they were greeted by the sight of the Columbia River opening up into a broad expanse, marking the final stretch of their arduous journey along the Oregon Trail.
''',
    'The Dalles from Blue Mountains': '''Between Blue Mountains and The Dalles

Between the Blue Mountains and The Dalles, travelers encountered a landscape characterized by the transition from the rugged terrain of the mountain range to the more open valleys and plains along the Columbia River. Departing from the foothills of the Blue Mountains, pioneers descended into the lower elevations, navigating through narrow passes and winding canyons. The descent offered panoramic views of the surrounding countryside, with expansive vistas of rolling hills and distant mountain ranges. As they descended further, travelers entered the Columbia River Basin, where the terrain became less rugged and more conducive to travel. The landscape featured vast grasslands, punctuated by occasional stands of trees and clusters of shrubs. The Columbia River, flowing through the valley, served as a vital lifeline for travelers, providing both a route for navigation and a source of water for themselves and their livestock. Along the riverbanks, pioneers encountered fertile soil suitable for farming and grazing, offering opportunities for settlement and cultivation. Despite the relatively hospitable conditions, travelers still faced challenges such as unpredictable weather, rough terrain, and the need to navigate through narrow gorges and canyons carved by the river. Additionally, the presence of indigenous tribes in the area added to the complexity of the journey, requiring caution and diplomacy on the part of the pioneers. Nevertheless, the route offered access to important resources such as fresh water, game, and edible plants, which helped sustain travelers on their journey westward. As pioneers approached The Dalles, they were greeted by the sight of the Columbia River widening into a broad expanse, signaling the end of their journey along the Oregon Trail and the beginning of a new chapter in the Oregon Country.
''',
    'Portland': '''Between The Dalles and Portland

Between The Dalles and Portland, travelers traversed a section of the Columbia River characterized by its broad and meandering course through the Columbia Gorge. Departing from The Dalles, pioneers continued their westward journey along the southern bank of the river, navigating through a landscape of rugged cliffs and towering basalt formations that define the gorge. The Columbia River, flowing swiftly between steep canyon walls, offered both challenges and opportunities for travelers. The terrain along this stretch of the trail varied from rocky slopes to dense forests, providing a mix of natural obstacles and resources for the journey. Travelers encountered numerous streams and waterfalls cascading down the cliffsides, offering sources of fresh water and opportunities for rest and replenishment. As they progressed downstream, the landscape gradually transitioned from the rocky confines of the gorge to more open valleys and plains. The terrain became less rugged, with rolling hills and fertile farmland lining the riverbanks. Pioneers passing through this region found themselves amidst a rich tapestry of natural beauty, with panoramic views of the Columbia River and the surrounding landscape. The journey was marked by the presence of dense forests teeming with wildlife, including deer, elk, and various species of birds. Along the river, travelers occasionally encountered Native American settlements and trading posts, where they could procure supplies and interact with local tribes. Despite the scenic beauty of the Columbia Gorge, travelers faced challenges such as unpredictable weather, treacherous rapids, and the need to navigate through narrow channels and rocky shoals. Nevertheless, the Columbia River provided a vital transportation corridor for pioneers making their way to the fertile lands of the Willamette Valley. As they approached Portland, pioneers were greeted by the sight of bustling riverfront settlements and the promise of new opportunities in the burgeoning city at the end of their long and arduous journey along the Oregon Trail.
''',
    'Barlow Trail Road': '''Between The Dalles and Barlow Trail Road

Between The Dalles and Barlow Trail Road, pioneers traversed a challenging yet pivotal segment of the Oregon Trail as they navigated through the rugged terrain of the Columbia River Gorge and ventured into the foothills of the Cascade Range. Departing from The Dalles, travelers followed the southern bank of the Columbia River, gradually ascending into the foothills surrounding Mount Hood. The landscape transitioned from the dramatic cliffs and basalt formations of the gorge to densely forested slopes and narrow valleys. Pioneers encountered steep inclines and winding trails as they made their way inland, facing the daunting task of traversing the rugged terrain of the Cascade foothills. The route presented numerous obstacles, including dense forests, rocky outcroppings, and swift-flowing streams, which tested the endurance and resourcefulness of travelers. Despite the challenges, the journey offered breathtaking views of the Columbia River below and the towering peaks of the Cascade Range in the distance. As pioneers ascended further into the mountains, they encountered dense stands of fir and pine trees, which provided both shade and shelter along the trail. The rugged beauty of the landscape was punctuated by occasional clearings and meadows, offering respite from the dense forest canopy and opportunities for camping and grazing livestock. Along the route, pioneers relied on their navigational skills and teamwork to overcome natural obstacles and hazards, forging ahead with determination and resilience. As they approached Barlow Trail Road, travelers faced the final stretch of their journey through the Cascade foothills, where the promise of reaching the fertile Willamette Valley awaited. The segment between The Dalles and Barlow Trail Road was characterized by its rugged beauty, challenging terrain, and the spirit of adventure that defined the Oregon Trail experience.
''',
    'Williamette Valley from Barlow Trail Road': '''Between Barlow Trail Road and Williamette Valley

The segment of the Oregon Trail from Barlow Trail Road to the Willamette Valley marked the final leg of the arduous journey for pioneers seeking new opportunities in the fertile lands of Oregon. Departing from the rugged terrain of the Cascade foothills, travelers descended into the verdant expanse of the Willamette Valley, a region renowned for its rich soil and favorable climate. The trail meandered through rolling hills and lush forests, offering glimpses of the majestic peaks of the Cascade Range to the east and the Coast Range to the west. As pioneers approached the Willamette Valley, they encountered vast expanses of open prairie dotted with oak groves and wildflowers, signaling the bountiful agricultural potential of the region. The fertile soil and mild climate of the valley provided ideal conditions for farming and settlement, attracting pioneers eager to establish homesteads and build communities. Along the trail, travelers passed through small settlements and trading posts, where they could rest, resupply, and receive assistance from local residents. As they neared their destination, pioneers were greeted by the sight of the Willamette River winding its way through the valley, serving as a vital lifeline for transportation and commerce. The journey culminated in the arrival at the Willamette Valley, where pioneers found fertile land awaiting cultivation and the promise of a new beginning in the Oregon Territory. The segment from Barlow Trail Road to the Willamette Valley epitomized the spirit of perseverance and hope that characterized the Oregon Trail experience, as pioneers forged ahead to realize their dreams of a better life in the Pacific Northwest.
''',
    'Williamette Valley from Portland': '''Between Portland and Williamette Valley

The stretch of land between the Willamette Valley and Portland marked the final leg of the Oregon Trail, where pioneers completed their journey to reach the bustling city on the banks of the Willamette River. Departing from the fertile farmlands and thriving settlements of the Willamette Valley, travelers followed a well-trodden path northwestward toward the bustling metropolis of Portland. The trail traversed gently rolling terrain and verdant countryside, offering travelers picturesque views of the surrounding landscape and glimpses of the mighty Willamette River flowing alongside. As pioneers approached Portland, they encountered signs of civilization, including farms, orchards, and small towns, signaling their proximity to the urban center. The trail converged with established roads and pathways leading into Portland, where pioneers encountered bustling streets lined with shops, taverns, and businesses catering to the needs of travelers and settlers alike. Upon reaching Portland, pioneers were greeted by the sight of bustling docks and warehouses bustling with activity, as ships laden with goods arrived from distant ports and riverboats ferried passengers and cargo along the Willamette River. The city bustled with commerce and industry, offering opportunities for trade, employment, and settlement to those who ventured westward. For pioneers who had endured the hardships of the Oregon Trail, reaching Portland represented the culmination of their journey and the realization of their dreams of a better life in the fertile lands of the Pacific Northwest.
''',
    'Roseburg': '''Between Williamette Valley and Roseburg

The journey between the fertile expanse of the Willamette Valley and the bustling town of Roseburg traversed diverse landscapes and terrain characteristic of the Pacific Northwest region. Departing from the verdant farmlands and settlements of the Willamette Valley, travelers embarked on a southward journey toward the town of Roseburg nestled along the Umpqua River. The trail led through rolling hills, dense forests, and winding river valleys, offering travelers a scenic route dotted with towering evergreen trees, meandering streams, and abundant wildlife. Along the way, pioneers encountered rugged terrain, challenging river crossings, and steep mountain passes as they navigated through the rugged wilderness of the Oregon Territory. Despite the obstacles, the trail provided opportunities for hunting, fishing, and foraging amidst the pristine natural beauty of the landscape. As travelers approached Roseburg, they were greeted by the sight of the Umpqua River meandering through fertile valleys and lush woodlands, signaling their arrival at the bustling town situated at the confluence of the North and South Umpqua Rivers. Roseburg offered weary pioneers respite and provisions, with its bustling streets lined with shops, inns, and trading posts catering to the needs of travelers and settlers alike. For pioneers bound for the fertile lands of the Willamette Valley, reaching Roseburg marked a significant milestone in their journey westward, as they continued their quest for new opportunities and a better life in the bountiful landscapes of the Oregon Territory.
'''
}

# guidebookdic contains all the entries from the oregon game's guidebook
guidebookdic = {
    'empty':
    '''just here so index maps to entries i.e. Alcove Spring below will be 1 and not 0''',

    'Alcove Spring':
    '''Between the Kansas and Big Blue River Crossings, you'll pass Alcove Spring, a
    popular camping site for emigrants on the trail.  Known for its picturesque
    vista and its sweet, cold water, Alcove Spring provides a tempting spot to stay
    and rest for several days, but emigrants would be wise to move on while the
    weather is good.''',

    'Animals of the Plains':
    '''The Great Plains boast a diverse wildlife population.  Among the animals that
    you may see on the plains are bison (also called 'buffalo'), whitetail deer,
    mule deer, pronghorn antelope, ground squirrels, prairie dogs, and jackrabbits.
    You may also see prairie chickens, ducks, and geese.  The hunting is pretty
    good, but the closer you get to the mountains, the drier it gets.  In the drier
    regions, wildlife is less plentiful.''',

    'Animals of the Mountains':
    '''Among the many animals that live in the mountains and valleys of the West are
    whitetail deer, mule deer, elk, moose, beavers, snowshoe hares, jackrabbits,
    squirrels, bighorn sheep, minks, otters, geese, and ducks.  There are also some
    large predators, such as bears and mountain lions.  these can pose a danger to
    careless travelers, so it's important always to have your rifle handy''',

    'Arapaho Indians':
    '''One of the American Indian tribes that live in the region along the Platte
    River is the Inuna-ina. better know as the Arapaho.  Like most other Plains
    tribes, they are a nomadic people.  Inuna-ina culture includes highly
    structured military societies, but most of their wars are fought with other
    Indian tribes, such as the Pawnee and the Shoshoni.  Their relations with the
    settles so far have been peaceful.''',

    'Bannock Indians':
    '''The Bannock Indians live along the Snake River in the southeastern part of the
    Oregon territory.  They're a small nomadic tribe but exercise considerable
    influence over their neighbors, the Shoshoni, with whom they are closely
    allied.  During the summer, they catch salmon in the Snake River and its
    tributaries, while in the fall they hunt buffalo.''',

    'Barlow Toll Road':
    '''Emigrants who don't want to raft down the Columbia River can take the Barlow
    Toll Road.  It was cut in 1845 by Samuel Barlow, who obtained a grant from the
    territorial legislature to charge a toll for its use.  Passing through rough,
    mountainous terrain, it runs from The Dalles to the Willamette Valley.  It's a
    difficult 90 miles, but many prefer it to rafting.''',

    'Bear Lake':
    '''Between Fort Bridger and Soda Springs, the Oregon Trail passes near Bear Lake.
    With a surface area of a little more than 100 square miles, it's one of the
    largest lakes you'll encounter on your journey to Oregon.  It's also one of the
    best sources of good drinking water in the region.  Near Bear Lake is the Bear
    River, which you'll follow for a short ways.''',

    'Big Blue River':
    '''The Big Blue River is a tributary to the Kansas River, which is in turn a
    tributary to the Missouri.  It's approximately 300 miles long.  Farther to the
    south and west is the Little Blue River, which links up with the Big Blue at
    Blue Rapids.  You'll cross the Big Blue north of the rapids, allowing you to
    avoid the Little Blue River altogether.''',

    'Blackfoot Indians':
    '''Although it's unlikely, you may encounter some Siksika Indians--Better known
    as Blackfoot--near Soda Springs, which is at the extreme southern fringe of
    their territory.  Unlike most of the other tribes on the trail, the Siksika
    have not had peaceful relations with emigrants, whom they consider to be
    trespassers.  The Siksika are the most powerful tribe of the Rocky Mountains
    region.''',

    'Blue Mountains':
    '''After you leave Fort Boise, you'll face another dry stretch of rugged land.
    But soon you'll see the Blue Mountains, so named because their slopes are
    covered with pine and fir trees, which give them a dark blue color.  At the
    Blue Mountains, the trail divides.  If you're low on supplies, head to Fort
    Walla Walla.  Otherwise, you should go straight to the Dalles.''',

    'Boise':
    '''Although near Fort Boise there is adequate moisture for many trees, this
    region is still quite dry overall.  In some areas it's like a desert!  Luckily,
    you'll have plenty of water as long as you stay close to the rivers. During the
    summer, it gets extremely hot.  The winters are equally harsh, and blizzards
    are not uncommon.  Don't be caught here during the winter!''',

    'Caulking':
    ''''Caulking is when you turn your wagon over and cover the bottom with pitch or
    tar to make it watertight.  Then you can pile your supplies on top and try to
    float them across a river.  It should only be attempted in water more than 2.5
    feet deep.  Even then, there's some risk that the wagon may sink or capsize, in
    which case you may lose some supplies.  There may even be some drownings.''',

    'Cheyenne Indians':
    '''The Tsistsista--better known as the Cheyenne--are a widely scattered American
    Indian people, some of whom live in the region surrounding Fort Laramie.  They
    have a nomadic culture, following the buffalo herds and living in easily moved
    tepees.  Until recently, they were in a long-standing war with the Kiowa, but
    peace has now been established.  So far relations with settlers have been good.''',

    'Chimney Rock':
    '''Chimney Rock is an important landmark on the Oregon Trail.  It's a spectacular
    natural formation of solid rock and can be seen from miles around.  In fact,
    you can see it for a whole day as you approach it and another whole day as you
    leave it behind.  If you don't see it at all within a week or so after leaving
    Fort Kearney, you've probably strayed too far off the trail.''',

    'Chinook Indians':
    '''The Chinook Indians live along the Columbia River.  Famous as traders, they
    travel widely across the Northwest, carrying goods back and forth between
    coastal peoples and those living in the mountains and Great Plains.  The
    Chinook language has therefore become the chief trading language of the region.
    Anyone who wants to succeed as a trader in the Oregon Territory had better
    learn Chinook.''',

    'Cholera':
    '''Cholera is caused by a bacterial infection of the small intestine, acquired
    from contaminated food or water.  Its symptoms include severe diarrhea,
    vomiting, muscle cramps, and weakness.  If left untreated, its victims quickly
    become dehydrated, go into a coma, and die.  It's vital that patients rest and
    replace the water and salt they've lost.  Recovery takes place within two to
    seven days.''',

    'Columbia River':
    '''The Columbia river is the largets, most imprtant river in the Northwest.  It
    starts up in Canada and passes through the Oregon Territory, flowing more than
    1,000 miles to the Pacific Ocean.  It has cut a deep gorge through the rugged
    Oregon countryside.  It also has many rapids, making navigation difficult.
    Rafting down the Columbia can be very dangerous!''',

    'The Dalles':
    '''The Dalles is the chief embarkation point for rafts heading down the Columbia
    River toward the Willamette Valley.  It was named by French fur-trappers, who
    likened the deep, stony river gorge to a huge gutter.  (In French, the word
    'dalles' can refer to 'gutters' or 'flagstones.') Emigrants to Oregon often
    stop here to rest and trade before rafting down the Columbia.''',

    'Diseases':
    '''Various types of disease are common threats on the trail, especially during
    the second half of the journey as supplies run low or travelers become
    exhausted.  Among these diseases are measles, cholera, dysentery, and typhoid.
    When members of your party fall ill, you would be wise to stop and rest for
    several days in order to aid their recovery.''',

    'Donner Party':
    '''In 1846, a wagon train captained by George Donner set off on the Oregon Trail.
    After South Pass, they turned southwest toward California.  But they were
    delayed in the Rockies and Great Salt Lake Desert and were blocked by winter
    snows in the Sierra Nevada.  Half of them died, and the survivors resorted to
    cannibalism.  To keep slow wagons moving, usually all you have to do is mention
    the Donner Party.''',

    'Dysentery':
    '''Dysentery is an inflammation of the intestines that can be caused by bacteria,
    internal parasites, or chemical poisons spread by contaminated food or water.
    Its symptoms include abdominal pain and severe diarrhea.  Death can result from
    dehydration or blood poisoning. Rest and good water are important for recovery,
    although it can recur chronically over a long period time.''',

    'Emigrant Springs':
    '''One of the most popular emigrant resting and camping spots in the Blue
    Mountains is Emigrant Springs.  With an ample supply of good water, a great
    many trees providing plenty of wood for campfires, and pleasing scenery,
    Emigrant Springs provides a brief though welcome relief form the rigors of the
    trail.''',
    
    'Ferry':
    '''At some rivers, there are large, flat rafts known as 'ferries' available to
    take your wagon across.  You'll have to pay the ferry-owner several dollars for
    the crossing.  It is, however one of the safest ways of crossing a river,
    especially if the water level is high. But it's not without some risk.  Like
    any boat or raft, a ferry can sink.''',

    'Fording':
    ''''Fording' a river means trying to pull your wagon through a shallow part of
    the river, with the oxen still attached.  It should only be attempted in
    slow-moving water less than two-and-a-half feet deep.  Even then, there's some
    risk of getting stuck, of the oxen losing their footing, or having your wagon
    swamped by water, in which case you may lose some supplies.''',

    'Fort Boise':
    '''Fort Boise was built by the Hudson's Bay Company in 1834 as a fur-trading
    outpost.  Its name comes from the French word "boise," meaning "wooded."
    That's because there are lots of trees here, unlike the dry region of the Snake
    River Plain to the east.  An important stop on the Oregon Trail, it stands on
    the banks of the Boise River, a tributary to the Snake River.''',

    'Fort Bridger':
    '''Fort Bridger is a U.S. army outpost, although it was founded in 1843 by fur
    trader and scout Jim Bridger as a trading post and way station.  It's an
    important stop along the Oregon Trail, where travelers can rest, buy supplies,
    and obtain information about the next stretch of the journey.  A little over
    100 miles to the southwest is the recent Mormon settlement of Salt Lake City.''',

    'Fort Hall':
    '''Fort Hall is an outpost on the banks of the Snake River.  It was originally a
    fur-trading post, founded by Nathaniel Wyeth in 1834.  Later it was bought by
    the Hudson's Bay Company.  Ever since it has served as an important stop along
    the Oregon Trail, where emigrants can rest and buy supplies.  Some travelers
    turn southwest at this point and head for California.''',

    'Fort Kearney':
    '''Fort Kearney is a U.S. Army post established in 1848 near the Platte River.
    It garrisons cavalry troops who protect settlers and travelers along the Oregon
    Trail.  It was named for Gen. Stephen Kearny (often spelled 'Kearney'), who
    died in 1848 after helping establish law and order in the region and serving in
    the Mexican War''',

    'Fort Laramie':
    '''Fort Laramie is a US Army post near the junction of the North Platte and
    Laramie Rivers.  Originally called Fort William, it was founded as a
    fur-trading post in 1834.  It was renamed for Jacques Laramie, a French trapper
    who worked in the region earlier in the century.  Fort Laramie is an important
    stop for resting and getting supplies along the trail.''',

    'Fort Walla Walla':
    '''Fort Walla Walla was established in 1818 as a fur-trading post at the juncture
    of the Columbia and Walla Walla Rivers.  It later became a military fort.
    Marcus Whitman worked as a medical missionary nearby from 1836 to 1847.  Walla
    Walla is the name of an American Indian tribe living in the region.  The Walla
    Wallas are close related to and allied with the Umatila.''',

    'Fur Trade':
    '''The Oregon country was opened up by fur trappers and traders.  Indians,
    British, French, Spanish, and Americans all took part in the northwest fur
    trade.  But it was the British and Americans who eventually laid claim to the
    Oregon country, and they divided it between themselves in 1846. The fur trade
    is still important to the region, but agriculture and the timber industry are
    gaining on it.''',

    'Grande Ronde':
    '''The Grand Ronde (French for 'great ring') is a river that runs roughly
    parallel to the Blue Mountains.  The Oregon Trail crosses through the Grande
    Ronde river valley just before the mountains.  The Grande Ronde valley is noted
    for its beauty and is greatly appreciated by emigrants as a sign that their
    long journey is nearing its end.''',

    'Great American Desert':
    '''Many people call the region that stretches out hundreds of miles to the west
    of the Big Blue River 'the Great American Desert.'  That's because it's a flat,
    dry region in which there isn't much growing except for grass.  Others,
    however, see all that grass as evidence that such crops as wheat may be grown
    here someday.  But for now hardly anyone wants to live here.''',

    'Green River':
    '''The Green River is a tributary to the Colorado River, flowing south from the
    Continental Divide along a twisted, rugged path.  It's estimated to be more
    than 700 miles in length.  It's navigable only at high water, and even then
    it's extremely dangerous.  But you must cross it before proceeding west on the
    Oregon Trail, so be very careful.''',

    'Independence, Missouri':
    '''The town of Independence in western Missouri is one of the chief starting
    points for folks setting off on the Oregon Trail.  Emigrants from the east
    often rendezvous here to form wagon trains.  They stock up on supplies, get
    information about the journey, and make important decisions--such as when to
    set off on the trail.''',

    'Independence Rock':
    '''Independence Rock is an important landmark and resting place along the Oregon
    Trail. It's a large natural formation, almost 200 feet tall, made of soft stone
    into which many travelers and traders have carved their names, initials, or
    brief messages.  It gets its name from the fact that, in order to stay on
    schedule, travelers try to reach it no later than July 4--Independence Day''',

    'Indian Reservations':
    '''Early on the trail, in the area of the Kansas River, you'll be passing through
    some Indian reservations.  The Indians who lived here belong to tribes that
    originally lived much farther to the east, but were forced by the government to
    move.  Among these tribes are the Lenni Lenape (Delaware), the Kaskaskia, the
    Kiwigapawa (Kickapoo, the Maumee (Miami), the Peoria, and the Shawunogi
    (Shawnee).''',

    'Kanaka Rapids':
    '''About halfway between Fort Hall and Fort Boise, you'll reach the Kanaka Rapids
    of the Snake River.  This is a popular spot with the local Indians for catching
    salmon.  It's also a common site for trading between emigrants and the Indians,
    who use salmon in their bartering.  Fresh salmon can taste mighty good,
    especially this far along the trail!''',

    'Kansas-Nebraska Climate':
    '''The Kansas-Nebraska region has a continental climate, with very hot summers
    and cold winters.  But the soil is quite fertile, and already some farmers are
    beginning to settle here, especially along the Kansas River, But the farther
    west you go, the fewer settlers you'll find.  Once you cross the Big Blue
    River, you'll be entering the so-called "Great American Desert"''',

    'Kansas River':
    '''The Kansas River is a tributary to the Missouri.  It is approximately 170
    miles long.  Its width and depth vary depending on the recent amount of snow
    melt.  Where the Oregon Trail crosses the Kansas River, the average width is
    620 feet and the usual depth in the middle is about 4 feet.  But be sure to
    check the conditions when you get there.''',

    'Laramie Climate':
    '''The farther west you travel, aling the North Platte River, the drier it gets.
    The region surrounding Fort Laramie has a near-desert climate with sparse
    vegetation, In the summer it's extremely hot, and in the winter the cold can be
    just as extreme.  It's important that you stay close to good sources of water.
    That's why the Oregon Trail follows rivers.''',

    'Laramie Mountains':
    '''After you leave Fort Laramie, you'll see the Laramie Mountains rising in the
    distance.  These are at the eastern edge of the Rocky Mountain system and are
    relatively low.  The mountains get much higher as you go farther west.  Still,
    the Laramie Mountains would be difficult to cross.  Luckily, the Oregon Trail
    cuts to the north, allowing you to go around them.''',

    'Laurel Hill':
    '''If you take the Barlow Toll Road, Laurel Hill will be your last major obstacle
    along the trail.  Although it's all downhill as you descend from the
    mountains,it's very steep and rugged for about four miles. Wagons are often
    damaged and sometimes people and oxen are killed.  The most hazardous section
    of the hill is known as 'The Chute,' which descends at a 60 degree angle, with
    loose rocks adding to the danger.''',

    'Malheur River':
    '''the area surrounding For Boise is very dry, and it's hard to find good water.
    The Malheur River, about fifteen miles from the fort, provides the first
    reliable source of safe drinking water since you crossed the Snake River.''',

    'Measles':
    '''Measles is a highly contagious disease that usually strikes children, although
    adults can get it if they've never had it before.  Its symptoms include fever,
    cold-like symptoms (such as sore throat), and a splotchy red rash.  If patients
    get good food and rest, they almost always recover in a few days.  If ignored,
    however, it can lead to pneumonia and death, especially among infants and the
    elderly.''',

    'Mount Hood':
    '''If you take the Barlow Toll Road, you'll be winding around the southern foot
    of Mount Hood.  One of the tallest mountains in the Oregon Territory--more
    than 10,000 feet in height--its snow-capped volcanic peak can be seen for many
    miles around.  It's less than fifty miles from the Willamette Valley.
    Emigrants use it as a landmark, telling them that their long journey is nearly
    complete.''',

    'Nez Perce & Cayuse Indians':
    '''There are many different American Indian tribes in the region surrounding Fort
    Boise.  Two of the largest are the Tsutpeli and the Waiilatpus, better known as
    the Nez Perce and the Cayuse.  Their major source of food is salmon, although
    they also hunt deer and gather roots and berries.  They are sworn enemies of
    the Shoshoni.  Be careful not to get involved in any disputes between different
    tribes!''',

    'Oregon City':
    '''Oregon City is the capital and one of the largest towns of the Oregon
    territory.  It sits that the end of the Barlow Toll Road at the north end of
    the Willamette Valley, just south from where the Willamette flows into the
    Columbia.  Many emigrants settle within a few miles of Oregon City, though
    others head for less crowded unclaimed land farther south.''',

    'Oregon Territory':
    '''If you're on the trail betweenn Soda Springs and Fort Hall, you're already in
    the Oregon Territory.  The bill establishing the Oregon Territory was passed by
    Congress and signed by President Polk in 1848.  But you still have a long way
    to go before you reach your final destination, the fertile Willamette Valley.
    In fact, some of the most difficult country still lies ahead.''',

    'Parting-of-the-Ways':
    '''Shortly after South Pass, you'll reach a place that has come to be known as
    'Parting-of-the-Ways.'  This is where the Sublette Cutoff, which leads south to
    Fort Bridger, separates from the main route of the Oregon Trail.  You'll have
    to decide whether to take the Cutoff to Fort Bridger, where you can buy
    supplies, or to take the shorter main route.''',

    'Pawnee Indians':
    '''Many of the American Indians in the area surrounding Fort Kearney and along
    the Platte River are Chahiksichahiks, a Plains tribe better known as the
    Pawnee.  They live in villages consisting of dome-shaped earth lodges, although
    on buffalo hunts they use tepees.  Relations between the Pawnee and emigrants
    are peaceful.  In fact, many Pawnee serve the army as scouts.''',

    'Plains Indians':
    '''For about the first half of the trail, most if the American Indians you may
    encounter will be Plains Indians, who live very differently than eastern
    Indians.  They're generally migratory and rely heavily upon buffalo for food
    and clothing.  Among the Plains tribes that you may meet along the first half
    of the trail are the Pawnee, the Arapaho, the Cheyenne, and the Sioux.''',

    'Platte River':
    '''After leaving Fort Kearney, you'll travel along the Platte River for quite a
    ways.  This will help keep you on the trail as well as provide you with a
    reliable source of good water.  About 60 miles west of Fort Kearney, the Platte
    River splits in two, into the North Platte and the South Platte.  The trail
    then follows the North Platte in to Chimney Rock and beyond.''',

    'Quicksand':
    '''Quicksand is an occasional hazard along the Oregon Trail, particularly in the
    vicinity near the Snake River about a hundred miles southeast of Fort Boise.
    Be especially careful after heavy rains, which is when pools of quicksand are
    most likely to form.  If you get caught in quicksand, try not to struggle
    (which can make you sink faster), but call for help.''',

    'River Crossings':
    '''You'll have many rivers to cross on your way to Oregon.  You can always choose
    to ford a river--that is, to pull your wagon across a shallow part--or caulk
    your wagon and float it across.  At some rivers you can also choose to pay to
    take a ferry across or to hire an Indian guide to help.  Be sure to consider a
    river's present conditions before deciding how to cross.''',

    'Rocky Mountains':
    '''The Rocky Mountains make up the largest, longest mountain system in the United
    States.  In fact, one might think of them as being the 'backbone' of the North
    American continent.  They are very high and extremely rugged.  If it weren't
    for a few valleys, such as South Pass, it would be almost impossible for wagons
    to pass through them.''',

    'Santa Fe Trail Junction':
    '''About two-thirds of the way between Independence, Missouri and the Kansas
    River Crossing, you'll pass the point where the Santa Fe Trail splits from the
    Oregon Trail.  Emigrants who wish to go to the New Mexico Territory should take
    the Santa Fe Trail, which continues off to the southwest.''',

    'Scotts Bluff':
    '''A little over twenty miles west of Chimney Rock, you'll pass Scotts Bluff, a
    large natural formation near the south banks of the North Platte River.  Its
    high, steep, rocky cliffs, reminiscent of a gigantic fort, inspire great wonder
    among emigrants to Oregon.''',

    'Shoshoni Indians':
    '''You may encounter Shoshoni Indians (who call themselves Nomo) bear
    Independence Rock and beyond.  They are a nomadic people who live on wild
    seeds, insects and the mammals of the region--rabbits, insects, pronghorn, and
    sometimes buffalo. Their relationships with emigrants so far have been
    peaceful. Sacajawea, who was a guide for Lewis and Clark, was a Shoshoni woman.''',

    'Sioux (Lakota) Indians':
    '''The Lakota Indians are better known as the 'Sioux'--a French term based on an
    Ojibwa word that's insulting to the Lakota.  They are one of the largest
    American Indian tribes of the northern plains.  They inhabit a vast territory
    stretching from Minnesota west to the Rockies and south o the Platte River.
    While traveling to Oregon, you may see their hunting parties in pursuit of
    buffalo.''',

    'Snakebites':
    '''Rattlesnakes are common along the Oregon Trail, especially in the mountains
    and along the Snake River.  If you see or hear a rattler, keep your distance!
    A snakebite is cause for serious concern.  If anyone in your party is bitten by
    a snake, they will become very sick and may well die unless they recieve
    adequate care, including plenty of rest.''',

    'Snake River':
    '''After leaving Fort Hall, the trail follows the Snake River for hundreds of
    miles.  The Snake River gets its name from the way it twists and turns through
    this ruffed country, sometimes through steep gorges.  But the trail is fairly
    flat (through dry and desolate) near the river, which makes wagon travel
    possible.  Crossing the Snake River, however, can be dangerous.''',

    'Soda Springs':
    '''Soda Springs is an important landmark and stopping-off point along the trail.
    It gets its name from the alkaline (sodium) mineral springs you find there.
    Some travelers separate from the Oregon Trail at this point and head southwest
    for California.  Others wait until they get to Fort Hall before going on the
    "California Trail."''',

    'South Pass':
    '''South Pass is a valley that cuts through the Rocky Mountains at their highest
    point, the Continental Divide.  It marks the halfway point on your journey to
    Oregon.  After South Pass, the trail splits.  If you're short on supplies, you
    should head to Fort Bridger.  But if you don't need supplies, you may want to
    take the shorter route and go directly to the Green River.''',

    'Sweetwater River':
    '''The Oregon Trail follows the Sweetwater River southwest from Independence Rock
    to South Pass.  About 175 miles long, the Sweetwater River is a tributary to
    the North Platte River.  In this hot, dry country, life depends upon the
    rivers.  It's very important that travelers stay close to the Sweetwater at
    this point along the trail.''',

    'Typhoid':
    '''Tpyhoid is a serious disease caused by a bacterial infection of the
    bloodstream.  It's usually spread by contaminated food or water.  Early
    symptoms include fever, headache, and weakness, later followed by a red rash.
    Often there's also diarrhea, nose bleeding, and coughing.  Good food, water,
    and rest help in recovery, which may take several weeks.  Untreated, it can
    lead to massive organ failure and death.''',

    'Umatila Indians':
    '''The Umatila Indians, who live in the region of the Blue Mountains, are related
    to the Nez Perce and the Cayuse and, like them, have a culture based on salmon
    fishing.  So far their relations with emigrants coming to settle in the Oregon
    country have been good.  Some are worried, however, that this may not last as
    settlers continue to flood into Oregon.''',

    'Wagon Tongue':
    '''The wagon tongue is a wooden beam that extends from the front of the wagon to
    which the oxen harness assembly is attached.  In other words, it connects the
    wagon to the oxen that pull it.  If the wagon tongue breaks, you have to repair
    or replace it before you can continue on the trail.''',

    'Wasatch Mountains':
    '''The region between the Green River and Fort Hall is extremely rugged and
    difficult to cross.  The Wasatch Mountains account for much of this riggednes.
    A branch of the Rocky Mountans, the Wasatch Mountains run south about 250 miles
    from near Soda Springs down to the area of the Great Salt Lake.''',

    'Waterfalls':
    '''As you follow the Snake River through the southeastern Oregon Territory,
    you'll see many waterfalls--some of them quite spectacular!  It's because of
    these waterfalls that you can't simply get on araft and float all of the way
    down the Snake River to the Columbia.  Among the more scenic falls are the
    American Falls, the Shoshoni Falls, and the Fishing Falls.''',

    'Whitman Mission':
    '''Whitman Mission lies near Fort Walla Walla, about thirty miles north of the
    main route of the trail.  It was established in 1836 by Dr. Marcus Whitman, a
    Methodist missionary who helped to blaze the Oregon Trail.  It served as an
    important way station on the trail until 1847, when it was abandoned following
    an Indian attack in which Whitman was killed.  Be careful in this region--the
    local Indians are becoming increasingly alarmed at the continued influx of
    emigrants and the spread of disease among their people!''',

    'Willamette Valley':
    '''The Willamette Valley is the goal of most emigrants to Oregon.  The WIllamette
    River flows north into the Columbia river, running parallel to the Pacific
    coast, only about 50 miles to the west.  The river has created a wide, fertile
    valley with some of the best soil in Oregon.  That, plus the mild climate and
    plenty of rainfall, makes it ideal for farming country.''',

    'Willow Springs':
    '''Just before you reach Independence rock, you'll pass Willow Springs, which
    provides an ample supply of safe drinking water.  By this point, you'll be in
    dry country, where good water is scarce.  It's extremely important that you and
    your oxen have safe water to drink.'''
}

# destinations dictionary,  distance to [0],
#                           the general store markups [1],
#                           description variable [2],
#                           pace [3]
#                           how many people there are to talk to [4]
destinations = {
    'Independence, MO': [0, 1],
    'Kansas River Crossing': [102, 1, destinationdesc['Kansas River Crossing'], 0, 5],
    'Big Blue River Crossing': [83, 1, destinationdesc['Big Blue River Crossing'], 0, 5],
    'Fort Kearney': [119, 1.25, destinationdesc['Fort Kearney'], 0, 5],
    'Chimney Rock': [250, 1.25, destinationdesc['Chimney Rock'], 0, 5],
    'Fort Laramie': [86, 1.5, destinationdesc['Fort Laramie'], 0, 5],
    'Independence Rock': [190, 1.5, destinationdesc['Independence Rock'], 0, 5],
    'South Pass': [102, 1.5, destinationdesc['South Pass'], 0, 4],
    'Green River': [87, 1.5, destinationdesc['Green River'], 0, 4],
    'Soda Springs from Green River': [144, 1.5, destinationdesc['Soda Springs from Green River'], 0, 4],
    'Fort Bridger': [125, 1.75, destinationdesc['Fort Bridger'], 0, 4],
    'Soda Springs from Fort Bridger': [162, 1.75, destinationdesc['Soda Springs from Fort Bridger'], 0,4],
    'Fort Hall': [57, 2, destinationdesc['Fort Hall'], 0, 4],
    'Snake River Crossing': [182, 2, destinationdesc['Snake River Crossing'], 0, 3],
    'Fort Boise': [114, 2.25, destinationdesc['Fort Boise'], 0, 3],
    'Blue Mountains': [160, 2.25, destinationdesc['Blue Mountains'], 0, 3],
    'Fort Walla Walla': [55, 2.5, destinationdesc['Fort Walla Walla'], 0, 3],
    'The Dalles from Fort Walla Walla': [120, 2.5, destinationdesc['The Dalles from Fort Walla Walla'], 0, 2],
    'The Dalles from Blue Mountains': [125, 2.5, destinationdesc['The Dalles from Blue Mountains'], 0, 2],
    'Portland': [86, 2.75, destinationdesc['Portland'], 0, 2],
    'Barlow Trail Road': [100, 2.5, destinationdesc['Barlow Trail Road'], 0, 1],
    'Williamette Valley from Barlow Trail Road': [2.75, 1, destinationdesc['Williamette Valley from Barlow Trail Road'], 0, 1],
    'Williamette Valley from Portland': [2.75, 1, destinationdesc['Williamette Valley from Portland'], 0, 0],
    'Roseburg': [250, 3, destinationdesc['Roseburg'], 0, 0]
            }

# weatherdic is how weatherdef affects the pace [0], exhaustion [1], toxen health [2], description [3]
weatherdic = {
    'Pleasant': [1, 1, 1, '''The sun is out, the sky is blue.
'''],
    'Acid Rain': [-5, 5, -2, '''Rain with abnormally high levels of sulfur dioxide, nitrogen oxides, and
other atmospheric pollutants.
'''],
    'Overcast': [0, 2, 0, '''It is overcast.
'''],
    'Thunderstorms': [-2, 3, 0, '''Thunderstorms!
'''],
    'Light Rain': [-1, 1, 1, '''Light rain.
'''],
    'Heavy Rain': [-2, 2, 0, '''Heavy rain!
'''],
    'Hot': [0, 3, -1, '''It's very hot.
'''],
    'Hailstorm': [-2, 3, -1, '''It is hailing.
'''],
    'Light Snow': [-1, 2, 0, '''Light snow.
'''],
    'Snowing': [-2, 2, 0, '''It's snowing!
'''],                
    'Snow Storm': [-10, 5, -1, '''Snowstorm!
''']
}

# weather range
# Once this is implemented, the idea is that... there should be a range, of say, 1-5, 6-10,
# 11-20, each one representing a condition, with every day adding some fluctuation to the
# weather.  So, if the current destination is a rough one, and it's a certain time of
# year, then the weatherrangedic should offer the appropriate range of possible weather
# conditions.
weatherrangedic = {

}

# pacedic is how pacedef affects pace [0], exhaustion [1], toxen health [2]
pacedic = {
    'Stopped': [0, -50, 3],
    'Slow': [10, -15, 0],
    'Standard': [15, 1, 0],
    'Rigorous': [18, 5, -1],
    'Desperate': [20, 8, -3]
}

# resets the pace to the default setting for pacedef
def pacereset():
    global pacedic, stopped, pace
    pace = pacedic[pacedef][0] # sets the default pace
    pace += weatherdic[weatherdef][0] # modifies pace based on weather factors
    pace += destinations[destination_name_next][3] # modifies pace based on environmental factors
    randnum = random.uniform(0.85, 1.15) # fluctuations the pace by 15 either way
    pace *= randnum
    return pace

# rationdic is how rationdef affects food consumption [0], exhaustion [1], hunger [2]
rationdic = {
    'Meager': [1, 3, 1],
    'Standard': [3, 0, 0],
    'Generous': [5, -1, 0],
    'Gluttonous': [8, -3, 0]
}

# pogcollection is the arcana pogs the player has in their inventory
# pogbank are the pogs the player has not yet acquired
# whenever player acquires a pog, it is removed from pogbank and inserted into pogcolection
pogcollection = []
pogbanak = [
    "The Fool",
    "The Magician",
    "The High Priestess",
    "The Empress",
    "The Emperor",
    "The Hierophant",
    "The Lovers",
    "The Chariot",
    "Strength",
    "The Hermit",
    "Wheel of Fortune",
    "Justice",
    "The Hanged Man",
    "Death",
    "Temperance",
    "The Devil",
    "The Tower",
    "The Star",
    "The Moon",
    "The Sun",
    "Judgment",
    "The World"
]

#arcanadic is a list of the 22 major arcana pogs and their definitions
arcanadic = {
    'The High Priestess': 'Represents intuition, mystery, subconscious knowledge, and the divine feminine.',
    'The Empress': 'Symbolizes fertility, nurturing, abundance, and maternal instincts.',
    'The Emperor': 'Represents authority, structure, stability, and paternal influence.',
    'The Hierophant': 'Symbolizes tradition, conformity, spirituality, and education.',
    'The Lovers': 'Represents partnerships, relationships, choices, and harmony.',
    'The Chariot': 'Symbolizes willpower, determination, control, and progress.',
    'Strength': 'Represents inner strength, courage, compassion, and self-discipline.',
    'The Hermit': 'Symbolizes introspection, solitude, inner guidance, and wisdom.',
    'Wheel of Fortune': 'Represents destiny, fate, cycles, and unexpected change.',
    'Justice': 'Symbolizes fairness, truth, balance, and legal matters.',
    'The Hanged Man': 'Represents sacrifice, suspension, perspective, and surrender.',
    'Death': 'Symbolizes transformation, endings, change, and new beginnings.',
    'Temperance': 'Represents balance, harmony, moderation, and patience.',
    'The Devil': 'Symbolizes materialism, bondage, addiction, and self-limitation.',
    'The Tower': 'Represents sudden change, upheaval, revelation, and liberation.',
    'The Star': 'Symbolizes hope, inspiration, spirituality, and renewal.',
    'The Moon': 'Represents intuition, illusion, subconscious, and cycles.',
    'The Sun': 'Symbolizes success, joy, vitality, and enlightenment.',
    'Judgment': 'Represents self-reflection, awakening, redemption, and inner calling.',
    'The World': 'Symbolizes fulfillment, completion, accomplishment, and wholeness.'
}

# sickdic is a list of .issick = True keys and the maximum number of sick levels before death
sickdic = {
    'typhoid fever': 7,
    'snake bite': 3,
    'dysentery': 7,
    'cholera': 8,
    'fever': 5,
    'food poisoning': 5,
    'mutant scorpion sting': 3,
    'gunshot wound': 2,
    'stab wound': 3,
    'radiation poisoning': 10,
    'rabies': 3,
    'nanomachines': 3
}

# animaldic contains food return [0] and difficulty modifier for shooting (disadvantage) [1],
# hunting log [2]
animaldic = {
    'skunk': [randint(1,3), 1 + (difficulty -1), 0],
    'rabbit': [randint(1,5), 2 + (difficulty -1), 0],
    'deer': [randint(50,80), 2 + (difficulty -1), 0],
    'bear': [randint(100,250), 1 + (difficulty -1), 0],
    'buffalo': [randint(135,400), 1 + (difficulty -1), 0],
    'rat': [randint(1,2), 2 + (difficulty -1), 0],
    'radgoose': [randint(3,5), 2 + (difficulty -1), 0],
    'snake': [randint(1,2), 2 + (difficulty -1), 0],
    'squirrel': [randint(1,2), 3 + (difficulty -1), 0],
    'mutant': [randint(125,250), 2 + (difficulty -1), 0],
    'nothing': [0, 0]
    }

# distances and destinations
destination_previous = 'Independance, MO'
destination_name_next = 'Kansas River Crossing'
distance_traveled = 0
distance_to_next = 102
distance_to_roseburg = 2350
distance_from_radiation = 150
distance_from_previous = 0
radiation_speed_low = 0
radiation_speed_high = 20
distance_from_radiation_speed_random = randint(radiation_speed_low, radiation_speed_high)
distance_from_radiation_speed = distance_from_radiation_speed_random


# holiday descriptions dictionary
holidaydef = {
    17: '''
St. Patrick's Day''',
    51: '''
Easter Sunday''',
    87: '''
Memorial Day''',
    125: '''
The 4th of July
Independance Day''',
    239: '''
Halloween''',
    268: '''
Thanksgiving''',
    295: '''
Christmas''',
            }

# vocation descriptions dictionary
vocationdesc = {'Pogkeeper': '''
Pogkeeper

Starting pogs: 1,600
Starting slammers: 1

Advantage: Large starting funds

There is only a singular denomination of pog, and a large collection of
them can quickly overwhelm a person with limited storage space.  The 
pogkeeper stores pogs and maintains records allowing citizens to store or
withdraw sums of pogs as they need.

You have an advantage in that you are wealthy and begin with a large sum
of pogs with which to outfit yourself, but unlike other vocations, the
pogkeeper has no mechanical advantage that can be utilized later in your
journey.
''',
'Farmer': '''
Farmer

Starting pogs: 400
Starting slammers: 0

Advantage: 2 free toxen
           Agrarian Wisdom

The life of a farmer has never been harsher.  Food-producing crops
struggle to survive in the poisoned soil, and are frequently overtaken,
starved, and sometimes even consumed by bizarre mutated weeds.  Livestock
are frequently born too deformed to survive long.

Despite being central to the fledgling survival of your community, you are
poor.  However, this is slightly offset by bringing your two strongest
toxen on the journey.  Your Agrarian Wisdom trait will help you identify
poisonous plants, and your animals have a reduced risk of dying of
sickness.
''',
'Mechanic': '''
Mechanic

Starting pogs: 600
Starting slammers: 0

Advantage: 3 free spare parts
           Mechanical Aptitude

In the desolate remnants of a world shattered by catastrophe, the mechanic
emerges as a beacon of resourcefulness amidst the wreckage.  With a knack
for jury-rigging and a mastery of scavenging, the mechanic breathes life
into long-forgotten machines, fashioning ingenious contraptions from the
remnants of a bygone era.

You start with an average amount of pogs, and your Mechanical Aptitude
trait will help you maintain your wagon and repair ancient devices and
machines left behind by the people who came before.  You also begin with
3 sets of spare parts.
''',
'Scavenger': '''
Scavenger

Starting pogs: 350
Starting slammers: 1

Advantage: Keen Senses

A wily and cunning survivor, navigating the desolation with a keen sense
for overlooked and hidden treasures, this resourceful opportunist scours
the remnants of the old world for discarded valuables.

You do not have many pogs, but with your Keen Senses trait you can find
sustenance and significance from the refuse of yesteryear.  This crucial
skill will provide both practical advantages and a glimpse into the
remnants of what once was.
''',
'Raider': '''
Raider

Starting pogs: 500
Starting slammers: 0

Advantage: 20 free rounds
           Raider's Ethos

These marauders operate in nomadic bands, exploiting the vulnerability of
isolated settlements and preying on the weak.  Unfazed by the lawless
landscape, the raider thrives on an ethos of strength and intimidation,
seeking to subjugate the wasteland through sheer force.  

You are an unlikely choice for this journey, but through threats and
bullying you were able to secure your seat as the leader of this party.
Your Raider's Ethos  got you this far, and it may give you an advantage
when dealing with people and threats in the days and weeks to come.
''',
'Trader': '''
Trader

Starting pogs: 1,000
Starting slammers: 1, sometimes 2

Advantage: 10% discount in trade
           Expert Appraiser

With keen business acumen, the Trader navigates the wasteland as a shrewd
entrepreneur. Skilled in negotiation and resource management, the Trader
negotiates the exchange of goods between struggling communities and
earns a profit in doing so.

You begin the trail with a good sum of pogs as well as 10% off every
purchase, whether at the General Store or with people along the way.  You
begin with at least one slammer.  Sometimes traders begin with two!
''',
'Pog Champ': '''
Pod Champ

Starting pogs: 500
Starting slammers: 2

Advantage: 10% discount in trade
           Expert Appraiser

wtf is a pog champ
''',
'Doctor': '''
Doctor

Starting pogs: 800
Starting slammers: 0

Advantage: 3 free medikits
           Physician

Of ourse we got a doctor!''',
'Hunter': '''
Hunter

Starting pogs: 500
Starting slammers: 1

Advantage: 10% chance at successful hunt
           10% more meat return from hunt

Hunterrrrr!'''}

def start():
    print('+---------------------------+')
    title = 'Post-Nuclear Oregon Trail'
    print(f'|{title:^27}|')
    print('+---------------------------+')
    print('''
    Enter your choice below, and hit ENTER

    1) Introduction
    2) Begin''')
    choice = prompt_int()
    if choice == 1:
        intro()
    else:
        return

def prompt_int(prompt_message='\n>>> '):
    choice = input(prompt_message)
    print(choice)
    if not choice.isdigit():
        print('Error: Invalid option')
        return prompt_int(prompt_message)
    return int(choice)

def distance_from_radiation_speed_randomizer():
    global distance_from_radiation_speed_random, radiation_speed_low, radiation_speed_high, distance_from_radiation_speed
    distance_from_radiation_speed_random = randint(radiation_speed_low, radiation_speed_high)
    distance_from_radiation_speed = distance_from_radiation_speed_random

def death_radiation():
    clr()
    print(f'''Unfortunately, you were unable to outrun the radiation.
          
          Your party, and everything east of you has died from the fallout.''')
    choice = prompt_int()
    if choice == 1:
        game_over()
    
def game_over():
    clr()
    print(f'''The trail has ended.''')

def intro():
    print('''
    In the Year 2000, computers all over the world malfunctioned,
    unable to interpret the the date.  Russian nuclear launch
    facilities went active, and United Nations countermeasures
    responded, destroying Russia.  Soviet-era mutual destruction
    operations were executed, and the retaliating strike rendered both
    hemispheres an almost unliveable wasteland.

    It is now the year 2030.  There are pockets of relatively low
    radiation  where crops still can grow, where livestock are not
    overly mutated, where tiny self contained communities endure.
    Independence, Missouri was one such place.   It is where you are
    from.

    The westward winds have shifted, and radiation from the other side
    of the world is encroaching on the eastern shores.  The village
    elders have studied the documents of the past and determined that
    Independence, and almost all other survivable enclaves from here
    to the West Coast are on borrowed time; the wind will blow the
    radiation westward until it reaches the Pacific.

    However, there was found a note left in the margins of some
    government document by a hopeful engineer.  It suggests that
    because of its unique geographical makeup, the Oregon town of
    Roseburg sits within what may be the last Neutral Zone.  The wind
    circulates around the location, and the radiation seepage is low.
    It may be a place where humanity can wait out the fallout.

    But you live in Missouri.  It is a very long journey to Oregon.
    Most of the maps of America are destroyed or ruined, but the
    Elders found an old electronic representation of a similar journey
    the people of this country made in the 1800s.  The program is
    called Oregon Trail.  You study it.  You play it again and again
    until the computer finally shorts out.

    The great emmigration to Oregon has begun.  Your experience with
    the ancient program has made you the best candidate to lead a
    small party West.  You have been selected.

    1) Great!
    2) How to play''')

    choice = prompt_int()
    if choice == 1:
        return
    else:
        print('''
            This section will be updated in the future.  This is a game that is
        meant to mimic the classic Oregon Trail computer game.  I am new at
        programming and this will probably in many ways not be very good!

            Almost all choices will be made via a selection.  You will usually
        enter 1, 2 or 3 or 4 or whatever in accordance with the respective
        decisions presented to you.  Based on various factors, you will
        encounter obstacles that may require you to make sacrifices or use
        your limited supplies strategically.  This game has a lot of random
        number generation going on behind the scenes, but most things are
        going to be based on a D6 model I created.  You might imagine that
        along with every choice you make, there is a six-sided die being
        rolled somewhere that influences the outcome.  A 1 is always a
        failure; a 6 always a win.  Most of the time a 3, 4, or a 5 will
        be sufficient, but other factors can influence the difficulty of
        these rolls -- for better or worse.

            Here are some stats hidden from the player:
              
        Hunger: You will die of starvation if you reach a hunger level
        of 5.  5 days in a row without food will do this.  If you
        only consume Meager rations your hunger level stays at 1.
        
        Exhaustion: Every day of travel probably increases each pawn's
        exhaustion level.  This can be mitigated by good traveling
        conditions, eating filling meals, slow traveling, and rest.
              
        Sickness: Each type of illness has a terminal sickness level
        where upon reaching, the pawn will die.  Every day in ideal
        conditions, there is a good chance the pawn will naturally lose
        some sickness levels, but poor conditions and other factors can
        increase the liklihood of succumbing to the sickness.

    1) Great!''')
        choice = prompt_int()
        if choice == 1:
            return

def registrar():
    # Declare global variables
    global p0fname, p0lname, p0vocation, pawns, inventory
    global pawn0, pawn1, pawn2, pawn3, pawn4, randomstart, journey_date_start
    
    print('''
    You approach the Oregon Trail registrar.  He is a dwarf in dirty
    overalls.  One of his eyes is crystalized over, and his eyelid
    unable to close over it.

    He slides the sheet over paper across the metal desk.  A ball-point
    pen rolls to you.  You examine the sheet.  It asks you for some
    basic information, including the names of your party members, what
    your vocation is and when you will be departing on your journey.

    1) Enter the information manually
    2) Quick start
    3) Random start''')
    
    choice = prompt_int()
    
    if choice == 1:
        # Manual entry
        p0fname = input('\nEnter your first name: ')
        p0lname = input('\nEnter your last name: ')
        pawn0.name = f'{p0fname} {p0lname}'
        print(f'{p0fname} {p0lname}.')
        print('')
        
    elif choice == 2:
        # Quick start
        p0fname = 'Masamune'
        p0lname = 'Protagonist'
        p0vocation = 'Pogkeeper'
        pawn0.name = f'{p0fname} {p0lname}'
        pawns = 4
        
        # Initialize inventory
        inventory = {
            'pogs': 1600,
            'slammers': 1,
            'food': 1000,
            'toxen': 6,
            'rounds': 25,
            'iodine': 8,
            'medikits': 4,
            'spare parts': 3
        }
    elif choice == 3:
        randomstart = True
        p0fname = random.choice(firstnames)
        p0lname = random.choice(lastnames)
        p0vocation = 'Pogkeeper'
        pawn0.name = f'{p0fname} {p0lname}'
        pawns = 4
        
        # Initialize inventory
        inventory = {
            'pogs': randint(25, 250),
            'slammers': 1,
            'food': randint(10,1000),
            'toxen': randint(2,10),
            'rounds': randint(5,75),
            'iodine': randint(1,9),
            'medikits': randint(1,9),
            'spare parts': randint(1,9)
        }
               
    # Check if p0vocation is still an empty string
    if p0vocation == '':
        vocation_choice()

def vocation_choice():
    global p0fname, p0lname, p0vocation, pawns, inventory, trait
    global pawn0, pawn1, pawn2, pawn3, pawn4
    global randint

    print(f'''
    Choose your vocation, {p0fname}:

    1) Pogkeeper
    2) Farmer
    3) Mechanic
    4) Scavenger
    5) Raider
    6) Trader
    7) Pog Champ
    8) Doctor
    9) Hunter''')
    choice = prompt_int()
    if choice == 1:
        print(vocationdesc['Pogkeeper'])
        print('')
        print('Is this your vocation?')
        print('1) Yes')
        print('2) No')
        choice = prompt_int()
        if choice == 1:
            p0vocation = 'Pogkeeper'
            inventory['pogs'] = 1600
            inventory['slammers'] = 1
        else:
            vocation_choice()
    elif choice == 2:
        print(vocationdesc['Farmer'])
        print('')
        print('Is this your vocation?')
        print('1) Yes')
        print('2) No')
        choice = prompt_int()
        if choice == 1:
            p0vocation = 'Farmer'
            inventory['pogs'] = 400
            trait['Agrarian Wisdom'] = True
            inventory['toxen'] = 2
            inventory['slammers'] = 0
        else:
            vocation_choice()
    elif choice == 3:
        print(vocationdesc['Mechanic'])
        print('')
        print('Is this your vocation?')
        print('1) Yes')
        print('2) No')
        choice = prompt_int()
        if choice == 1:
            p0vocation = 'Mechanic'
            trait['Mechanical Aptitude'] = True
            inventory ['spare parts'] = 3
            inventory['pogs'] = 800
            inventory['slammers'] = 0
        else:
            vocation_choice()
    elif choice == 4:
        print(vocationdesc['Scavenger'])
        print('')
        print('Is this your vocation?')
        print('1) Yes')
        print('2) No')
        choice = prompt_int()
        if choice == 1:
            p0vocation = 'Scavenger'
            trait['Keen Senses'] = True
            inventory['pogs'] = 350
            inventory['slammers'] = 1
        else:
            vocation_choice()
    elif choice == 5:
        print(vocationdesc['Raider'])
        print('')
        print('Is this your vocation?')
        print('1) Yes')
        print('2) No')
        choice = prompt_int()
        if choice == 1:
            p0vocation = 'Raider'
            trait['Raider\'s Ethos'] = True
            inventory['pogs'] = 500
            inventory['rounds'] = 20
        else:
            vocation_choice()
    elif choice == 6:
        print(vocationdesc['Trader'])
        print('')
        print('Is this your vocation?')
        print('1) Yes')
        print('2) No')
        choice = prompt_int()
        if choice == 1:
            p0vocation = 'Trader'
            trait['Expert Appraiser'] = True
            inventory['pogs'] = 1000
            if roll(6) >= 5:
                inventory['slammers'] = 2
            else:
                inventory['slammers'] = 1
        else:
            vocation_choice()
    elif choice == 7:
        print(vocationdesc['Pog Champ'])
        print('')
        print('Is this your vocation?')
        print('1) Yes')
        print('2) No')
        choice = prompt_int()
        if choice == 1:
            p0vocation = 'Pog Champ'
            inventory['pogs'] = 500
        else:
            vocation_choice()
    elif choice == 8:
        print(vocationdesc['Doctor'])
        print('')
        print('Is this your vocation?')
        print('1) Yes')
        print('2) No')
        choice = prompt_int()
        if choice == 1:
            p0vocation = 'Doctor'
            trait['Physician'] = True
            inventory['pogs'] = 750
            inventory['medikits'] = 3
        else:
            vocation_choice()
    elif choice == 9:
        print(vocationdesc['Hunter'])
        print('')
        print('Is this your vocation?')
        print('1) Yes')
        print('2) No')
        choice = prompt_int()
        if choice == 1:
            p0vocation = 'Hunter'
            trait['Expert Hunter'] = True
            inventory['pogs'] = 500
            inventory['slammers'] = 1
        else:
            vocation_choice()
    else:
        pass

    pawn1 = Pawn()
    print('What is your 1st party member\'s name?')
    choice = str(input('\n>>>'))
    pawn1.name = choice
    print(f'''
    {pawn1.name}''')
    print('')
    pawn2 = Pawn()
    print('What is your 2nd party member\'s name?')
    choice = str(input('\n>>>'))
    pawn2.name = choice
    print(f'''
    {pawn1.name}
    {pawn2.name}''')
    print('')
    pawn3 = Pawn()
    print('What is your 3rd party member\'s name?')
    choice = str(input('\n>>>'))
    pawn3.name = choice
    print(f'''
    {pawn1.name}
    {pawn2.name}
    {pawn3.name}''')
    print('')    
    pawn4 = Pawn()
    print('What is your 4th party member\'s name?')
    choice = str(input('\n>>>'))
    pawn4.name = choice
    print(f'''
    {pawn1.name}
    {pawn2.name}
    {pawn3.name}
    {pawn4.name}''')
    print('')
    print('Your party has gathered.  Proceed to the General Store?')
    print('1) Yes')
    print('2) Start Over')    
    choice = prompt_int()
    if choice == 1:
        generalstore(inventory)
    else:
        registrar()

def store():
    global storeinventory
    if p0vocation == 'Trader':
        for key in storeinventory:
            storeinventory[key] *= destinations[destination_name_next][1] * 0.9  # Applying a 10% discount
        print('10% discount applied due to vocation')
    print(f'''
    1) food: ${storeinventory['food']:.2f}
    2) toxen: ${storeinventory['toxen']:.2f}
    3) rounds: ${storeinventory['rounds']:.2f}
    4) iodine: ${storeinventory['iodine']:.2f}
    5) medikits: ${storeinventory['medikits']:.2f}
    6) spare parts: ${storeinventory['spare parts']:.2f}
    ''')

def generalstore(inventory):
    global youdonothaveenoughpogs, inventory_initiated, inventory_reset, needtwotoxen, cannibal
    if inventory_initiated == False:
        inventory_reset = inventory.copy()
    inventory_initiated = True

    cannibaldenial = [
'''I don't serve cannibals in my establishment.''',
'''Get the hell out of my store, cannibal.''',
'''I ain't serving no cannibals here.''',
'''You eat long pork you can take a long hike out of my store.''',
'''You're not welcome here if you've got a taste for human flesh.''',
'''We don't cater to cannibals around here. Find another place to satisfy your hunger.''',
'''You won't find any human meat in my store, and I won't serve those who indulge in it.''',
'''I've got no interest in serving someone who dines on their own kind.''',
'''If you're looking for human flesh, you won't find it in my inventory or on my menu.''',
'''Cannibals aren't welcome in my establishment. Find yourself a butcher of a different kind.''',
'''My store doesn't serve cannibals. Take your appetite elsewhere.''',
'''No cannibals allowed. Take your business elsewhere.''',
'''I've got no stomach for serving cannibals like you.'''
]

    while True:
        clr()
        print('Your current inventory:')
        for key, value in inventory.items():
            print(f'{key}: {value}')
        print('')
        print(storename)
        print('')

        if youdonothaveenoughpogs:
            print('You do not have enough pogs.')
            youdonothaveenoughpogs = False
        
        if needtwotoxen:
            print('You\'ll need at least 2 toxen to pull that wagon of yours.')
            needtwotoxen = False

        if cannibal:
            print(random.choice(cannibaldenial))
            print('')
            print('1) Continue')
            choice = prompt_int()
            if choice == 1:
                return

        print('What would you like to do?')
        print('1) Purchase goods  2) Ask for advice  3) Start Over  4) Leave')
        choice = prompt_int()

        if choice == 1:
            store()
            print('What would you like to purchase?')
            choice = prompt_int()

            if 1 <= choice <= 6:
                inventory = purchase_item(inventory, choice)
            else:
                print('Invalid choice. Please try again.')

        elif choice == 2:
            print('''
                "I recommend at least four toxen to pull your wagon.  And you'll need
            plenty of stuff to eat.  In the past, you'd load up with flour, sugar,
            bacon, coffee, and other types of food.  Just pretend that's what you're
            eating.  I suggest you start out with at least 200 pounds for each person
            in your party.  You go through about two pounds per person a day, and
            that's if the conditions are good.

                "You'll need some iodine tablets if you plan on drinking.  I recommend
            taking at least two or three per person.  You'll need ammunition, too.
            Out there in the Westlands you'll have to not only hunt for food, but
            protect yourself against raiders, mutants, and who knows what else.

                "Finally, you might want to take along some spare  parts.  Your
            station wagon is more than likely to break along the way. If you're unable
            to repair a broken wagon, you'll be in big trouble!''')
            print('''
                "You want to see the map?  It's crude, but it'll give you and idea
            of what's ahead."''')
            print('')
            print('1) Yes  2) No')
            choice = prompt_int()
            if choice == 1:
                print(printmap)
                print('''
                "Anyway, hope that helps."''')
                print('')
                print('1) Return to General Store')
                prompt_int()
            else:
                pass  # loop continues naturally

        elif choice == 3:
            inventory = inventory_reset.copy()
        elif choice == 4:
            if inventory['toxen'] >= 2:
                return
            else:
                needtwotoxen = True

def purchase_item(inventory, item_choice): #TODO I don't think it currently applies discounts or markups
    global youdonothaveenoughpogs
    item_key = list(storeinventory.keys())[item_choice - 1]

    print(f'How many {item_key} would you like to purchase?')
    choice = prompt_int()

    if choice * storeinventory[item_key] > inventory['pogs']:
        youdonothaveenoughpogs = True
    else:
        total_cost = choice * storeinventory[item_key]
        total_gain = choice

        print(f'{choice} {item_key} for {storeinventory[item_key]} = {choice * storeinventory[item_key]} pogs')
        print(f'Is this okay?')
        print('')
        print('1) Yes  2) No')
        choice = prompt_int()
        if choice == 1:
            inventory['pogs'] -= total_cost
            inventory[item_key] += total_gain
    return(inventory)

def startingdate():
    global month, date, distance_from_radiation, distance_from_radiation_speed_random, seasondef, journal, journey_date_start
    if randomstart == True:
        n = randint(1,3)
        if n == 1:
            month = 'March'
            journey_date_start = 'March 1, 2030'
            journal.append(f'''
{month} {dateday} {dateyear}

Today marks the beginning of our journey westward, departing from
Independence, MO. With the threat of radiation looming ominously from the
east, we have chosen to follow The Oregon Trail in hopes of finding refuge
and salvation in the unknown lands beyond.

Our party consists of five brave pioneers:
                           
{pawn0.name}, our leader,
{randomadjective()} {pawn1.name},
{randomadjective()} {pawn2.name},
{randomadjective()} {pawn3.name},
{randomadjective()} {pawn4.name}

By leaving in March, we aim to gain a valuable head start on our journey,
knowing that every day counts in our race against time and the encroaching
threat of radiation.
''')
            date = 1
            distance_from_radiation = 150
            seasondef = 'spring'
        elif n == 2:
            month = 'May'
            journey_date_start = 'May 1, 2030'
            journal.append(f'''
{month} {dateday} {dateyear}

Today, on this hopeful May morning, we embark on our journey westward,
departing from Independence, MO. With the specter of radiation looming
ominously from the east, we have chosen to follow The Oregon Trail, seeking
refuge and salvation in the unknown lands that lie beyond.

Our party comprises five valiant pioneers:

    {pawn0.name}, our intrepid leader,
    {randomadjective()} {pawn1.name},
    {randomadjective()} {pawn2.name},
    {randomadjective()} {pawn3.name},
    {randomadjective()} {pawn4.name}

Having set out in May, we seek to strike a balance between urgency and
preparedness, knowing that time is of the essence yet recognizing the
importance of adequate provisions and planning as we navigate this
perilous journey.
''')            
            date = 61
            seasondef = 'Spring'
            distance_from_radiation = 100
        elif n == 3:
            month = 'July'
            journey_date_start = 'July 1, 2030'
            journal.append(f'''
{month} {dateday} {dateyear}

Today, as July dawns upon us, we depart from Independence, MO, embarking
on a journey fraught with uncertainty and peril. With the relentless
advance of radiation from the east, we have no choice but to follow The
Oregon Trail in search of sanctuary and hope beyond the horizon.

Our party, though small in number, is resolute and determined:

    {pawn0.name}, our indomitable leader,
    {randomadjective()} {pawn1.name},
    {randomadjective()} {pawn2.name},
    {randomadjective()} {pawn3.name},
    {randomadjective()} {pawn4.name}

In setting out in July, we are acutely aware of the risks and challenges
that lie ahead. Every passing day brings us closer to the encroaching
threat, and our resolve is tested as we push ourselves to the limits in
our quest for survival against the backdrop of an unforgiving landscape.
''')                    
            date = 121
            seasondef = 'Summer'
            distance_from_radiation = 50

    else:
        print('''
            You need to decide when to set off on the trail.  If you leave too
        soon, there won't be much grass for your oxen to eat.  You may encounter
        some very cold weather and late spring snowstorms.  But you'll be way
        ahead of the radiation.

        But if you leave too late, you may not get to Oregon before winter, which
        can be very dangerous.  And the longer you wait, the closer the radiated
        wind will be.  If you leave at just the right time, there will be green
        grass and, for the most part, mild weather.

        When do you want to Start?  March, May, or July,?"

        1) March
        2) May
        3) July
        ''')
        choice = prompt_int()
        if choice == 1:
            month = 'March'
            date = 1
            distance_from_radiation = 150
            seasondef = 'spring'
            journey_date_start = 'March 1, 2030'
        elif choice == 2:
            month = 'May'
            date = 61
            seasondef = 'Spring'
            distance_from_radiation = 100
            journey_date_start = 'May 1, 2030'
        elif choice == 3:
            month = 'July'
            date = 121
            seasondef = 'Summer'
            distance_from_radiation = 50
            journey_date_start = 'July 1, 2030'

def randomadjective():
    return random.choice(adjectives)

def holiday(n):
    print(holidaydef[n])
    print('')
    print('1) Continue')
    prompt_int()
    return

# updates toxen health
def toxenhealthupdate(n):
    n += weatherdic[weatherdef][2]
    n += pacedic[pacedef][2]
    if n > 10:
        n = 10
    if n < 0:
        n = 0
    return n

# nomnomnomnom
def pawn_eat(n):
    global pawns, foodate
    if inventory['food'] > rationdic[rationdef][0]:
        inventory['food'] -= rationdic[rationdef][0]
        foodate += rationdic[rationdef][0]
        if n.hunger >= 3 and rationdef == 'Meager':
            n.ishungry = True
            n.cond = 'Hungry'
            n.hunger = 3
        else:
            n.ishungry = False
            n.hunger = 0
        n.isstarving = False
        n.isdying = False
        n.cond = 'Healthy'
        return n
    elif inventory['food'] < rationdic[rationdef][0]:
        inventory['food'] = 0
        n.hunger += 1
        if n.ishungry and n.isstarving and n.isdying:
            n.isdead = True
            n.cond = f'{R}Dead{D}'
            pawns -= 1
            n.causeofdeath = 'Starvation'
            n.mourn = True
        elif n.ishungry and n.isstarving and not n.isdying:
            if n.hunger >= 5:
                n.isdying = True
                n.cond = 'Dying'
        elif n.ishungry and not n.isstarving and not n.isdying:
            if n.hunger == 3:
                n.isstarving = True
                n.cond = 'Starving'
        elif not n.ishungry and not n.isstarving and not n.isdying:
            n.ishungry = True
            n.cond = 'Hungry'
        return n
    
# makes pawn sick conditions worsen
def pawn_sick(n):
    global pawns, pawn0, pawn1, pawn2, pawn3, pawn4
    #TODO: making global pawn4, pawn3, etc, might be a mistake
    if n.issick == False and n.exhaustion >= 75:
        n.isexhausted = True
        n.cond = 'Exhausted'
        return n
    if n.issick == False: # if pawn is not sick, cannot get sicker
        return n
    elif n.issick and n.isdying: # if the pawn is sick and is dying (1 turn from death)
        x = roll_scaled()
        if x == False: # if roll fails
            if n.sickness >= sickdic[n.cond]: # check to see if the sickness has already reached terminal level
                n.isdead = True
                n.causeofdeath = n.cond
                n.cond = f'{R}Dead{D}'
                pawns -= 1
                n.mourn = True
                return n
        else: # if roll succeeds
            n.sickness -= 1 # sickness is reduced by 1
            if n.sickness >= sickdic[n.cond]: # but even if that happens, check to see if sickness is already at terminal level
                n.isdead = True
                n.causeofdeath = n.cond
                n.cond = f'{R}Dead{D}'
                pawns -= 1
                n.mourn = True
            return n
    elif n.issick and not n.isdying: # if the pawn is sick but not yet dying
        x = roll_scaled()
        if x == False:
            n.sickness += 1
        else:
            n.sickness -= 1
            if n.sickness <= -1:
                n.cond = 'Healthy'
                n.issick = False
        return n

# this function will run through each pawn and update conditions, add exhaustion
# and hunger, and kill them
def pawn_update():
    global pawns, pawn0, pawn4, pawn3, pawn2, pawn1
    if pawns == 0:
        pawn0 = pawn_eat(pawn0)
        pawn0 = pawn_sick(pawn0)
    if pawn4.isdead == False and pawn4.ismissing == False:
        pawn4 = pawn_eat(pawn4)
        pawn4 = pawn_sick(pawn4)
    if pawn3.isdead == False and pawn3.ismissing == False:
        pawn3 = pawn_eat(pawn3)
        pawn3 = pawn_sick(pawn3)
    if pawn2.isdead == False and pawn2.ismissing == False:
        pawn2 = pawn_eat(pawn2)
        pawn2 = pawn_sick(pawn2)
    if pawn1.isdead == False and pawn1.ismissing == False:
        pawn1 = pawn_eat(pawn1)
        pawn1 = pawn_sick(pawn1)
        
def mourn_dead(n):
    clr()
    print(f'''
    ________
  /          \\
 /    REST    \\
|      IN      |
|     PEACE    |
|              |
|   {n.name}   |
|   {date}     |
|              |
|   {n.causeofdeath}  |
|              |
\\            /
  '----------'

Today your party mourned the loss of {n.name}, who died outside of {destination_name_next if distance_to_next < distance_from_previous else destination_previous}.


  ''')
    n.mourn = False
    print('')
    print('1) Continue')
    prompt_int()
    return n

def bang():
    clr()
    n = randint(1,10)
    print('\n' * n)
    print('''
    ''')
    words = ["BANG!", "BLAMMO!", "KABLOOEY!", "KAPOW!", "BLAM!", "KABAM!", "FZZZZZBOOM!", "BAZAP", "RATTA-TATTA-TATTA-TATTA-TATTA!"]
    word = random.choice(words)
    n = randint(1,60)
    print(' ' * n, end='')
    for char in word:
        print(char, end='', flush=True)
        time.sleep(0.1)
    time.sleep(1)  # Pause for 1 second after displaying the word

def generate_animals():  # function to create a list of animals available to hunt
    global difficulty, seasondef, totalmeat
    animal_list = ['skunk', 'rabbit', 'deer', 'bear', 'buffalo', 'rat', 'radgoose', 'snake', 'squirrel', 'mutant', 'nothing']

    if difficulty >= 1:
        animal_list.extend(['nothing', 'nothing', 'nothing'])
    if difficulty >= 2:
        animal_list.extend(['nothing', 'nothing', 'nothing'])
    if difficulty >= 3:
        animal_list.extend(['nothing', 'nothing', 'nothing'])
    if totalmeat >= 1000:
        animal_list.extend(['nothing'])
    if totalmeat >= 2000:
        animal_list.extend(['nothing'])
    if totalmeat >= 3000:
        animal_list.extend(['nothing'])
    if totalmeat >= 4000:
        animal_list.extend(['nothing'])
    if totalmeat >= 5000:
        animal_list.extend(['nothing'])
    if totalmeat >= 6000:
        animal_list.extend(['nothing'])
    if totalmeat >= 7000:
        animal_list.extend(['nothing'])
    if totalmeat >= 8000:
        animal_list.extend(['nothing'])
    if totalmeat >= 9000:
        animal_list.extend(['nothing'])
    if totalmeat >= 10000:
        animal_list.extend(['nothing'])

    if seasondef == 'Spring':
        animal_list.extend(['skunk', 'skunk', 'rabbit', 'rabbit', 'deer', 'deer', 'bear', 'bear', 'rat', 'rat',
                            'radgoose', 'snake', 'squirrel'])
    elif seasondef == 'Summer':
        animal_list.extend(['skunk', 'rabbit', 'deer', 'bear', 'bear', 'buffalo', 'rat', 'radgoose', 'snake',
                            'squirrel', 'mutant'])
    elif seasondef == 'Autumn':
        animal_list.extend(['skunk', 'squirrel', 'squirrel', 'squirrel', 'rabbit', 'bear', 'snake', 'rat', 'radgoose'])
    elif seasondef == 'Winter':
        animal_list.extend(['rabbit', 'bear', 'deer', 'mutant'])

    return animal_list

def hunt():
    global hashunted, inventory, attempt, animaldic, meat, starthunt, maxattempt, difficulty, cannibal, returning, totalmeat
    clr()
    if starthunt:
        attempt = 0
        meat = 0
        maxattempt = randint(6 - difficulty, 15)
        print('''Hunting
              
              Want to begin hunting?
              1) Yes
              2) No
              3) How To Hunt''')
        choice = prompt_int()
        if choice == 1:
            starthunt = False
            hashunted = True
            hunt()
        elif choice == 2:
            return
        elif choice == 3:
            starthunt = False
            print('''
            How To Hunt:

            You will have an opportunity to see if any animals happen by, and to shoot
            them if you want to try to kil them.  There is about a 70% chance of
            a successful hunt, but this percentage fluctuates based on weather
            conditions, the size of the animal, and other factors.

            When you hunt, you'll be given the option to shoot, wait, relocate, or
            quit.  If you relocate, this will count as a hunting attempt and generate
            another possible animal to kill.  If you wait, you may increase your
            chances of shooting by hoping the animal comes closer.  But it may also
            move further away, or escape entirely!
                            
            You have a limited number of chances to hunt in a given day.  You can
            carry only a maximum of 200 pounds of food back.  Try not to murder
            everything.  The more you kill, the more scarce the animals will be.
                            
            1) Go hunt!
                  ''')
            choice = prompt_int()
            if choice == 1:
                hunt()
    advantage = 0  # resets to 0 for each loop
    disadvantage = 0  # resets to 0 for each loop
    if returning:
        if meat <= 200:  # if there is less than 200 pounds of meat, then gain that amount
            print(f'''
            You haul {meat} pounds of food back to your wagon.

            1) Continue
            ''')
            inventory['food'] += meat
            totalmeat += meat
            meat = 0
            choice = prompt_int()
            if choice == 1:
                return
        else:  # if there is more than 200 pounds of meat, carry back only 200 pounds
            print(f'''
            You killed animals weighing up to {meat} pounds, but you were only able
            to carry 200 back to your wagon.

            1) Continue
            ''')
            inventory['food'] += 200
            totalmeat += meat
            meat = 0
            choice = prompt_int()
            if choice == 1:
                return
    if attempt >= maxattempt:
        print('Night is approaching. You take what you have and head back.')
        if meat <= 200:  # if there is less than 200 pounds of meat, then gain that amount
            print(f'''
            You haul {meat} pounds of food back to your wagon.

            1) Continue
            ''')
            inventory['food'] += meat
            totalmeat += meat
            meat = 0
            choice = prompt_int()
            if choice == 1:
                return
        else:  # if there is more than 200 pounds of meat, carry back only 200 pounds
            print(f'''
            You killed animals weighing up to {meat} pounds, but you were only able
            to carry 200 back to your wagon.

            1) Continue
            ''')
            inventory['food'] += 200
            totalmeat += meat
            meat = 0
            choice = prompt_int()
            if choice == 1:
                return
    if inventory['rounds'] <= 0:  # if you're out of bullets
        print('You do not have enough rounds with which to hunt.')
        if meat <= 200:  # if it's less than 200 pounds, take back that amount
            print(f'''
            You haul {meat} pounds of food back to your wagon.

            1) Continue
            ''')
            inventory['food'] += meat
            totalmeat += meat
            meat = 0
            choice = prompt_int()
            if choice == 1:
                return
        else:  # might be more than 200 pounds still, like killed an animal with last bullet, so limit to 200 pounds
            print(f'''
            You killed animals weighing up to {meat} pounds, but you were only able
            to carry 200 back to your wagon.
            ''')
            inventory['food'] += 200
            totalmeat += meat
            meat = 0
            choice = prompt_int()
            if choice == 1:
                return
    if trait['Expert Hunter']:
        advantage += 1
    animallist = generate_animals()  # generates list of animals based on various conditions
    x = animallist[randint(0, len(animallist) - 1)]  # random number between 0 and length of the generated animal list
    disadvantage += animaldic[x][1]  # [x] being the randomly chosen animal, [1] being the animal's speed
    if x == 'nothing':
        attempt += 1
        print(f'''
        The weather is: {weatherdef}.

        Rounds left: {inventory['rounds']}
        Meat collected: {meat} pounds            
            
        You fail to find any animals here.''')
        print('')
        print(f'1) Relocate')
        print(f'2) Quit hunting')
        choice = prompt_int()
        if choice == 1:
            hunt()
        elif choice == 2:
            returning = True
            return
    else:
        print(f'''
        The weather is: {weatherdef}.

        Rounds left: {inventory['rounds']}
        Meat collected: {meat} pounds

        You spot a {x}!

        1) Shoot
        2) Wait
        3) Relocate
        4) Quit hunting''')
        choice = prompt_int()
        if choice == 1:
            bang()
            inventory['rounds'] -= 1
            r = roll(10 + advantage - disadvantage)
            if r >= 3:
                if x != 'mutant':
                    print(f'''
                    You shoot and kill the {x}!
                    You can butcher it for about {animaldic[x][0]} pounds of good meat.

                    1) Continue
                        ''')
                    attempt += 1
                    animaldic[x][2] += 1
                    meat += animaldic[x][0]
                    choice = prompt_int()
                    if choice == 1:
                        hunt()
                else:
                    print(f'''
                    You shoot and kill the {x}!
                    You can butcher it for about {animaldic[x][0]} pounds of good meat.
                    Warning: doing so is considered an act of CANNIBALISM

                    1) Butcher the mutant
                    2) Do not butcher the mutant
                        ''')
                    attempt += 1
                    choice = prompt_int()
                    if choice == 1:
                        animaldic[x][2] += 1
                        meat += animaldic[x][0]
                        cannibal = True
                        hunt()
                    else:
                        hunt()
            elif r < 3:
                r = roll(6)
                if r <= 3:
                    print(f'''
                    You shoot at the {x} but miss.  The frightened {x} runs away.

                    1) Continue
                      ''')
                    attempt += 1
                    choice = prompt_int()
                    if choice == 1:
                        hunt()
                elif r > 3:
                    print(f'''
                    You shoot at the {x} but miss.  The {x} does not yet run away.  You can
                    try for another shot!

                    1) Shoot again
                    2) Relocate
                    3) Quit hunting''')
                    choice = prompt_int()
                    if choice == 1:
                        bang()
                        inventory['rounds'] -= 1
                        r = roll(10 + advantage - disadvantage)
                        if r >= 3:
                            if x != 'mutant':
                                print(f'''
                                You shoot and kill the {x}!
                                You can butcher it for about {animaldic[x][0]} pounds of good meat.

                                1) Continue
                                    ''')
                                attempt += 1
                                animaldic[x][2] += 1
                                meat += animaldic[x][0]
                                choice = prompt_int()
                                if choice == 1:
                                    hunt()
                            else:
                                print(f'''
                                You shoot and kill the {x}!
                                You can butcher it for about {animaldic[x][0]} pounds of good meat.
                                Warning: doing so is considered an act of CANNIBALISM

                                1) Butcher the mutant
                                2) Do not butcher the mutant
                                    ''')
                                attempt += 1
                                choice = prompt_int()
                                if choice == 1:
                                    animaldic[x][2] += 1
                                    meat += animaldic[x][0]
                                    cannibal = True
                                    hunt()
                                else:
                                    hunt()
                        elif r < 3:
                            print(f'''
                            You shoot at the {x} but miss.  The frightened {x} runs away.

                            1) Continue
                            ''')
                            attempt += 1
                            choice = prompt_int()
                            if choice == 1:
                                hunt()
                    elif choice == 2:
                        hunt()
                    elif choice == 3:
                        returning = True
                        return
        elif choice == 2:
            r = roll(6)
            if r >= 3:
                advantage += 1
                print(f'''
                You wait silently until the {x} gets closer to you.
                It will be easier to hit, now.

                1) Shoot
                2) Relocate
                3) Quit hunting
                ''')
                choice = prompt_int()
                if choice == 1:
                    bang()
                    inventory['rounds'] -= 1
                    r = roll(10 + advantage - disadvantage)
                    if r >= 3:
                        if x != 'mutant':
                            print(f'''
                            You shoot and kill the {x}!
                            You can butcher it for about {animaldic[x][0]} pounds of good meat.

                            1) Continue
                                ''')
                            attempt += 1
                            animaldic[x][2] += 1
                            meat += animaldic[x][0]
                            choice = prompt_int()
                            if choice == 1:
                                hunt()
                        else:
                            print(f'''
                            You shoot and kill the {x}!
                            You can butcher it for about {animaldic[x][0]} pounds of good meat.
                            Warning: doing so is considered an act of CANNIBALISM

                            1) Butcher the mutant
                            2) Do not butcher the mutant
                                ''')
                            attempt += 1
                            choice = prompt_int()
                            if choice == 1:
                                animaldic[x][2] += 1
                                meat += animaldic[x][0]
                                cannibal = True
                                hunt()
                            else:
                                hunt()
                elif r < 3:
                    print(f'''
                    The {x} seems to sense your presence, and retreats.

                    1) Continue
                        ''')
                    attempt += 1
                    choice = prompt_int()
                    if choice == 1:
                        hunt()
        elif choice == 3:
            hunt()
        elif choice == 4:
            returning = True
            return
def generate_bridgestrength(x, y): # generates bridge strength based on (min, max in pounds * 100).
    global bridgestrengthestimatelow, bridgestrengthestimatehigh, bridgestrength
    global hascat
    bridgestrength = float(randint(x,y) / 100)

    bridgestrengthestimatelow = bridgestrength - float(randint(1,100) / 100)
    bridgestrengthestimatehigh = bridgestrength + float(randint(1,100) / 100)

def generate_riverdepth(x, y): # generates riverdepth based on (min, max in feet * 100) and considers seasonal rise or fall.
    global riverdepth, seasondef, riverdepthestimatelow, riverdepthestimatehigh, riverconditions
    global hascat
    riverdepth = float(randint(x,y) / 100)

    riverdepthestimatelow = riverdepth - float(randint(1,100) / 100)
    riverdepthestimatehigh = riverdepth + float(randint(1,100) / 100)
    if seasondef == 'spring':
        riverdepth *= 1.2
    if seasondef == 'summer':
        riverdepth *= 1.1
    if seasondef == 'autumn':
        riverdepth *= 0.9
    if seasondef == 'winter':
        riverdepth *= 0.8

    n = roll(6, difficulty)
    if n == 1:
        riverconditions = 'Perilous'
    elif n == 2:
        riverconditions = 'Average'
    elif n >= 3:
        riverconditions = 'Reasonably Safe'
    return

def river_failure(): # used to calculate how much inventory and people drown during a river crossing failure (ford or caulk)
    # global variables
    global inventory, pawns, pawn0, pawn1, pawn2, pawn3, pawn4, river_failure_log, difficulty, toxenhealth, journal

    #local variables
    losepogs = False
    losefood = False
    loserounds = False
    loseiodine = False
    losemedikits = False
    losespareparts = False
    losetoxen = False
    losepawn1 = False
    losepawn2 = False
    losepawn3 = False
    losepawn4 = False
    losepawn0 = False
    log = ''

    # max percentage lost in calamity
    if difficulty == 1:
        x = 0.15
    elif difficulty == 2:
        x = 0.25
    elif difficulty == 3:
        x = 0.35

    if roll(2) == 1:
        hascat = False
        
    if roll(6) - difficulty <= 1 and inventory['pogs'] >= 1:
        losepogs = True
    if roll(6) - difficulty <= 1 and inventory['food'] >= 1:
        losefood = True
    if roll(6) - difficulty <= 1 and inventory['rounds'] >= 1:
        loserounds = True
    if roll(6) - difficulty <= 1 and inventory['iodine'] >= 1:
        loseiodine = True
    if roll(6) - difficulty <= 1 and inventory['medikits'] >= 1:
        losemedikits = True
    if roll(6) - difficulty <= 1 and inventory['spare parts'] >= 1:
        losespareparts = True
    if roll(6) - difficulty <= 1 and inventory['toxen'] >= 1:
        if toxenhealth <= 25:
            if roll(6) - difficulty <= 3:
                losetoxen = True
        if roll(6) - difficulty <= 1:
            if roll(6) - difficulty <= 1:
                losetoxen = True
    if roll(6) <= 1:
        if pawn4.isdead == False:
            if pawn4.cond == 'Exhausted' or pawn4.issick == True:
                if roll(6) - difficulty <= 3:
                    losepawn4 = True
            else:
                if roll(6) - difficulty <= 1:
                    losepawn4 = True
    if roll(6) <= 1:
        if pawn3.isdead == False:
            if pawn3.cond == 'Exhausted' or pawn3.issick == True:
                if roll(6) - difficulty <= 3:
                    losepawn3 = True
            else:
                if roll(6) - difficulty <= 1:
                    losepawn3 = True
    if roll(6) <= 1:
        if pawn2.isdead == False:
            if pawn2.cond == 'Exhausted' or pawn2.issick == True:
                if roll(6) - difficulty <= 3:
                    losepawn2 = True
            else:
                if roll(6) - difficulty <= 1:
                    losepawn2 = True
    if roll(6) <= 1:
        if pawn1.isdead == False:
            if pawn1.cond == 'Exhausted' or pawn1.issick == True:
                if roll(6) - difficulty <= 3:
                    losepawn1 = True
            else:
                if roll(6) - difficulty <= 1:
                    losepawn1 = True
    if pawn1.isdead and pawn2.isdead and pawn3.isdead and pawn4.isdead:
        if roll(6) <= 1:
            if pawn0.isdead == False:
                if pawn0.cond == 'Exhausted' or pawn0.issick == True:
                    if roll(6) - difficulty <= 3:
                        losepawn0 = True
                else:
                    if roll(6) - difficulty <= 1:
                        losepawn0 = True
    if losepogs:
        lostpogs = randint(1, max(1, round(inventory['pogs'] * x)))
        inventory['pogs'] -= lostpogs
        log += 'pogs: ' + str(lostpogs) + '\n'
    if losefood:
        lostfood = randint(1, max(1, round(inventory['food'] * x)))
        inventory['food'] -= lostfood
        log += 'food: ' + str(lostfood) + ' pounds \n'
    if loserounds:
        lostrounds = randint(1, max(1, round(inventory['rounds'] * x)))
        inventory['rounds'] -= lostrounds
        log += 'rounds: ' + str(lostrounds) + '\n'
    if loseiodine:
        lostiodine = randint(1, max(1, round(inventory['iodine'] * x)))
        inventory['iodine'] -= lostiodine
        log += 'iodine: ' + str(lostiodine) + ' tablets \n'
    if losemedikits:
        lostmedikits = randint(1, max(1, round(inventory['medikits'] * x)))
        inventory['medikits'] -= lostmedikits
        log += 'medikits: ' + str(lostmedikits) + '\n'
    if losespareparts:
        lostspareparts = randint(1, max(1, round(inventory['spare parts'] * x)))
        inventory['spare parts'] -= lostspareparts
        log += 'spare parts: ' + str(lostspareparts) + '\n'
    if losetoxen:
        losttoxen = randint(1, max(1, round(inventory['toxen'] * x)))
        inventory['toxen'] -= losttoxen
        log += str(losttoxen) + ' toxen drowned\n'
    if losepawn1 == True:
        pawn1.isdead = True
        pawn1.causeofdeath = 'Drowned'
        pawn1.cond = '{R}Dead{D}'
        pawns -= 1
        pawn1.mourn = True
        log += pawn1.name + ' drowned' + '\n'
    if losepawn2 == True:
        pawn2.isdead = True
        pawn2.causeofdeath = 'Drowned'
        pawn2.cond = '{R}Dead{D}'
        pawns -= 1
        pawn2.mourn = True
        log += pawn2.name + ' drowned' + '\n'
    if losepawn3 == True:
        pawn3.isdead = True
        pawn3.causeofdeath = 'Drowned'
        pawn3.cond = '{R}Dead{D}'
        pawns -= 1
        pawn3.mourn = True
        log += pawn3.name + ' drowned' + '\n'
    if losepawn4 == True:
        pawn4.isdead = True
        pawn4.causeofdeath = 'Drowned'
        pawn4.cond = '{R}Dead{D}'
        pawns -= 1
        pawn4.mourn = True
        log += pawn4.name + ' drowned' + '\n'
    if losepawn0 == True:
        pawn0.isdead = True
        pawn0.causeofdeath = 'Drowned'
        pawn0.cond = '{R}Dead{D}'
        pawns -= 1
        pawn0.mourn = True
        log += pawn0.name + ' drowned' + '\n'

    print(f'''
    You suffer the following losses:   
        ''')
    print(log)
    journal.append(f'''
    {month} {dateday} {dateyear}

    Today we suffered a terrible calamity at {landmark}.

    {log}
                   ''')
    print('')
    print('1) Continue')
    choice = prompt_int()
    if choice == 1:
        return
    






















# talk_to_locals generates a few npcs who will give advice and share lore
def talk_to_locals(landmarkname):
    global recursioncheck, seasondef, month, difficulty
    clr()
    talk_to_locals_bank = ['"I am a stupid baby."', '"Stupid babies need the most attention."']
    if month == 'July':
        talk_to_locals_bank.append(f'''"We were stupid to wait this long.  The radiation is {distance_from_radiation:.0f} miles
                                   behind us.  We can't outrun it, we can't outrun the wind."''')
    if landmarkname == 'Kansas River Crossing':
        talk_to_locals_bank.append('''"There sure are a lot of you heading into the Westlands.  Is it true what
                                   they say, about the radiation, do you think?  I hope it's just another
                                   doomsayer rumor."''')
    if landmarkname == 'For Kearney':
        talk_to_locals_bank.append('''"While you're here you should play pogs with someone.  They say the pogs aren't going to
                                   be worth anything once the radiation is here, anyway.  People are more eager to spend their
                                   money if they ain't got a reason to hold on to it, I guess."''')
        talk_to_locals_bank.append('''"It's a long haul to Chimney Rock.  Fortunately, the trail sees enough traffic that it
                                   shouldn't slow you down very much.  Beyond that is Lort Laramie, and then Independence Rock.
                                   I've never known anyone to travel further than that, though."''')
    if difficulty == 1:
        talk_to_locals_bank.append('beginner advice should go here')
    elif difficulty == 2:
        talk_to_locals_bank.append('intermediate advice should go here')
    elif difficulty == 3:
        talk_to_locals_bank.append('endgame advice should go here')
    
    n = destinations[destination_name_next][4]
    while n >= 1:
        n -= 1
        print(f'''You speak to {random.choice(people_descriptions)}.
              
              "{random.choice(talk_to_locals_bank)}"

        1) Find another person to talk to
        2) Return
        ''')
        choice = prompt_int()
        if choice == 1:
            n -= 1
            print('You look for another person to talk to.')
        if choice == 2:
            return
    else:
        print('There is nobody left to talk to.')
        print('''
                1) Return
              ''')
        choice = prompt_int()
        if choice == 1:
            return





























# needs to generate the General Store and function the same way but with these caveats:
# prices increased per item between 1.2 and 2.2 times
# Limited inventory; each item should have only a 1/3 chance in being available
def trade():
    pass















def get_weight():
    totalweight = 0
    if not pawn4.isdead and not pawn4.ismissing:
        totalweight += pawn4.weight
    if not pawn3.isdead and not pawn3.ismissing:
        totalweight += pawn3.weight
    if not pawn2.isdead and not pawn2.ismissing:
        totalweight += pawn2.weight
    if not pawn1.isdead and not pawn1.ismissing:
        totalweight += pawn1.weight
    totalweight += pawn0.weight
    totalweight += tox1weight
    totalweight += tox2weight
    totalweight += inventory['food']
    totalweight += inventory['spare parts'] * 25
    totalweight += inventory['medikits'] * 5
    totalweight += inventory['slammers'] * 1
    totalweight += inventory['rounds'] * 0.01
    return totalweight
    

















def landmark(): # ALL landmark obstacles go here; this will be a long function
    global destination_name_next, destination_previous, distance_to_next, landmark_initialize, guidebookdic, weight
    global youdonothaveenoughpogs, recursioncheck, stopped, pace, landmarkcount
    landmarkname = destination_name_next
    clr()
    if landmark_initialize == True:
        print(f'''
        You have arrived at {landmarkname}!
        
        1) Continue
        ''')
        landmarkcount += 1
        landmark_initialize = False
        choice = prompt_int()
        if choice == 1:
            print('')
    if youdonothaveenoughpogs:
        print('You do not have enough pogs.')

    if landmarkname == 'Kansas River Crossing':
        if recursioncheck == False: # False to make sure the next step is triggered only once, otherwise every error or loop will trigger it again
            generate_riverdepth(100, 500) # generates the riverdepth
        recursioncheck = False # Switches it back off.  Make sure to turn it on at the end of every potential error or loop
        print(f'''
              Once a bustling thoroughfare teeming with life and commerce, it now lies
              desolate and forlorn, its structures ravaged by time and neglect. The river
              was once a lifeline for trade and transportation, but now flows ominously
              through the broken remains of collapsed bridges and vehicles, its waters
              murky and tainted with the remnants of industrial decay. Amidst the ruins,
              scavengers and nomads eke out a precarious existence, scavenging for
              resources and wary of the dangers lurking in the shadows.  They have seen
              you coming, like others before you, on this strange Westward exodus.
              
              The silence that envelops the crossing is broken only by the occasional howl
              of the wind or the distant echoes of desperate survivors.

              Once, a bridge spanned this river, but now it lies submerged beneath its
              waters, a casualty of either the war's devastation or the relentless passage
              of time in the era of ruin that followed. The exact cause remains uncertain,
              lost to the annals of history.

              The river's depth is between {riverdepthestimatelow:.1f} and {riverdepthestimatehigh:.1f}  feet deep.
              The river's conditions are {riverconditions}.
              
                1) Attempt to ford the river
                2) Caulk the wagon and ferry across
                3) Hire a ferry for 5 pogs
                4) Wait a day to see if conditions improve
                5) Check the guidebook
                6) Talk to the locals
                7) Trade

            ''')
        choice = prompt_int()
        if choice == 1: # attempt to ford
            if riverdepth <= 3:
                animate_ford_success()
                print(f'''
                You cross successfully.
                
                1) Continue
                ''')
                choice = prompt_int()
                if choice == 1:
                    print('')
            else:
                animate_ford_failure()
                river_failure()
                print('')
        elif choice == 2: # attempt to caulk
            if riverconditions == 'Perilous':
                caulkdif = 3
            elif riverconditions == 'Average':
                caulkdif = 1
            else:
                caulkdif = 0
            x = roll(6, caulkdif)
            if x >= 1:
                animate_caulk_success()
                print(f'''
                You cross successfully.
                
                1) Continue
                ''')
                choice = prompt_int()
                if choice == 1:
                    print('')
            else:
                animate_caulk_failure()
                river_failure()
                print('')
        elif choice == 3: # hire a ferry
            if inventory['pogs'] < 5:
                recursioncheck = True
                print('''You not have enough pogs.
                
                1) Continue
                ''')
                choice = prompt_int()
                if choice == 1:
                    recursioncheck = True
                    landmark()
            else:
                inventory['pogs'] -= 5
                animate_ferry_success()
                print(f'''
                You cross successfully.
                
                1) Continue
                ''')
                choice = prompt_int()
                if choice == 1:
                    print('')
        elif choice == 4:   # wait a day
            stopped = True       # make sure wagon is stopped
            return advance()           # advance day
                            # refresh river depth stuff
        elif choice == 5:   # check the guidebook
            print(f'''You see what the guidebook has to say about {landmarkname}:
            
            {guidebookdic['Kansas River']}
                  
            1) Continue
            ''')
            choice = prompt_int()
            if choice == 1:
                recursioncheck = True
                landmark()
        elif choice == 6:
            talk_to_locals(landmarkname)
            recursioncheck = True
            landmark()
        elif choice == 7:
            trade()
            landmark()
        destination_previous = 'Kansas River Crossing'
        destination_name_next = 'Big Blue River Crossing'
        distance_to_next = destinations[destination_name_next][0]
        return

    elif landmarkname == 'Big Blue River Crossing':
        if recursioncheck == False: # False to make sure the next step is triggered only once, otherwise every error or loop will trigger it again
            generate_riverdepth(250, 575) # generates the riverdepth
        recursioncheck = False # Switches it back off.  Make sure to turn it on at the end of every potential error or loop
        print(f'''
            The landscape surrounding the Big Blue River is a desolate tableau
            of ruin and despair. The river winds its way through the wasteland
            as a remnant of bygone era.

            The tainted water flows thick with toxic sludge and industrial
            poisons, its surface shimmering with an ominous iridescence. The
            banks are littered with rusted-out cars, twisted metal, and
            crumbling concrete structures that stand as silent witnesses to the
            apocalypse.

            The air is heavy with the metallic tang of pollution and the sickly
            sweet scent of rot.  Feral creatures lurk in the shadows, their
            eyes gleaming with predatory hunger, scavenging for scraps amidst
            the expansive sprawl of wreckage.

            Crossing the Big Blue River is a perilous endeavor, fraught with
            danger at every turn. The bridge, if it still stands, is a
            crumbling relic on the verge of collapse, its rusted supports
            groaning under the weight of neglect and decay. The river is
            rarely shallow enough to ford, but its currents tend to remain
            docile enough to allow passage for those unable to, or unwilling
            to pay the bridge toll.

            Yet, despite the dangers that lie ahead, the crossing represents
            a sliver of hope in an otherwise bleak landscape. Beyond the river
            lies the promise of new horizons and untold adventures, beckoning
            the brave and the desperate alike to brave its depths and seek out
            a better future in the wasteland beyond.

            The river's depth is between {riverdepthestimatelow:.1f} and {riverdepthestimatehigh:.1f}  feet deep.
            The river's conditions are {riverconditions}.
              
              1) Attempt to ford the river
              2) Caulk the wagon and ferry across
              3) Cross the bridge for 5 pogs
              4) Wait a day to see if conditions improve
              5) Check the guidebook
              6) Talk to the locals
              7) Trade

            ''')
        choice = prompt_int()
        if choice == 1: # attempt to ford
            if riverdepth <= 3:
                animate_ford_success()
                print(f'''
                You cross successfully.
                
                1) Continue
                ''')
                choice = prompt_int()
                if choice == 1:
                    print('')
            else:
                animate_ford_failure()
                river_failure()
        elif choice == 2: # attempt to caulk
            if riverconditions == 'Perilous':
                caulkdif = 3
            elif riverconditions == 'Average':
                caulkdif = 1
            else:
                caulkdif = 0
            x = roll(6, caulkdif)
            if x >= 1:
                animate_caulk_success()
                print(f'''
                You cross successfully.
                
                1) Continue
                ''')
                choice = prompt_int()
                if choice == 1:
                    print('')
            else:
                animate_caulk_failure()
                river_failure()
        elif choice == 3: # cross the bridge
            if inventory['pogs'] < 5:
                recursioncheck = True
                print('''You not have enough pogs.
                
                1) Continue
                ''')
                choice = prompt_int()
                if choice == 1:
                    recursioncheck = True
                    landmark()
            else:
                inventory['pogs'] -= 5
                weight = get_weight()
                animate_bridge_crossing()
                print(f'''
                The bridge holds and you cross successfully.
                
                1) Continue
                ''')
                choice = prompt_int()
                if choice == 1:
                    print('')
        elif choice == 4:   # wait a day
            stopped = True       # make sure wagon is stopped
            return advance()           # advance day
                            # refresh river depth stuff
        elif choice == 5:   # check the guidebook
            print(f'''You see what the guidebook has to say about {landmarkname}:
            
            {guidebookdic['Big Blue River Crossing']}
                  
            1) Continue
            ''')
            choice = prompt_int()
            if choice == 1:
                recursioncheck = True
                landmark()
        elif choice == 6:
            talk_to_locals()
            recursioncheck = True
            landmark()
        elif choice == 7:
            trade()
            landmark()
        destination_previous = 'Big Blue River Crossing'
        destination_name_next = 'Fort Kearney'
        distance_to_next = destinations[destination_name_next][0]

    elif landmarkname == 'Fort Kearney':
        print('''
        Fort Kearney stands as a solitary sentinel amidst the desolation.
        Weathered walls and crumbling battlements bear the scars of countless
        years of neglect and decay.

        The fort's once bustling courtyard is overgrown with weeds and tangled
        vines, reclaiming the territory from the grasp of civilization.
        Broken windows stare out like empty eyes from the dilapidated buildings.
        Figures flicker through the darkness of these dwellings.

        The air is thick with the scent of decay and rot, mingling with the
        acrid stench of burnt gunpowder and the metallic tang of rusted metal.
        Shadows dance across the ruined landscape, concealing unseen dangers
        lurking within the fort's abandoned corridors and darkened chambers.

        Despite its decrepit state, Fort Kearney still exudes an air of
        foreboding majesty, a grim reminder of humanity's past glory and its
        inevitable decline. Yet, amidst the ruins, there lingers a whisper of
        hope, a faint echo of the fort's former grandeur, calling out to those
        brave enough to venture within its crumbling walls in search of
        sanctuary and solace in the wasteland beyond.
              
              
              1) Visit the General Store
              2) Play pogs
              3) Rest
              4) Check the guidebook
              5) Talk to the locals
              6) Depart

            ''')
        choice = prompt_int()
        if choice == 1:
            generalstore(inventory)
        elif choice == 2:
            play_pogs()
        elif choice == 3:
            stopped = True
            return advance()
        elif choice == 4:   # check the guidebook
            print(f'''You see what the guidebook has to say about {landmarkname}:
            
            {guidebookdic[landmarkname]}
                  
            1) Continue
            ''')
            choice = prompt_int()
            if choice == 1:
                recursioncheck = True
                landmark()
    elif landmarkname == 'Chimney Rock':
        print('''
        The rock's majestic form commands attention, its sheer walls rising skyward
        with a sense of immutable permanence. Yet, upon closer inspection, the
        surface bears the scars of eons, etched with the intricate patterns of wind
        and weather. Cracks and fissures mar its once-smooth facade, hinting at the
        tumultuous history written in its stony layers.

        At the base of Chimney Rock, the earth is littered with the debris of ages
        past - shards of stone worn smooth by the elements, fragments of petrified
        wood, and the bleached bones of ancient creatures. The air is alive with
        the whisper of the wind, carrying tales of forgotten epochs and lost
        civilizations.

        Despite the harshness of its surroundings, Chimney Rock exudes a quiet
        resilience, a testament to nature's enduring power. In the light of dawn,
        its rugged silhouette is bathed in a golden glow, casting long shadows
        across the desert floor. And as the sun sets on the horizon, painting the
        sky in hues of crimson and gold, Chimney Rock stands as a beacon of
        strength and solace in a land of untamed beauty and unforgiving wilderness.''')
    elif landmarkname == 'Fort Laramie':
        print('')
    elif landmarkname == 'Independence Rock':
        print('')
    elif landmarkname == 'South Pass':
        print('')
    elif landmarkname == 'Green River':
        print('')
    elif landmarkname == 'Soda Springs from Green River':
        print('')
    elif landmarkname == 'Fort Bridger':
        print('')
    elif landmarkname == 'Soda Springs from Fort Bridger':
        print('')
    elif landmarkname == 'Fort Hall':
        print('')
    elif landmarkname == 'Snake River Crossing':
        print('')
    elif landmarkname == 'Fort Boise':
        print('')
    elif landmarkname == 'Blue Mountains':
        print('')
    elif landmarkname == 'Fort Walla Walla':
        print('')
    elif landmarkname == 'The Dalles from Fort Walla Walla':
        print('')
    elif landmarkname == 'The Dalles from Blue Mountains':
        print('')
    elif landmarkname == 'Portland':
        print('')
    elif landmarkname == 'Barlow Trail Road':
        print('')
    elif landmarkname == 'Williamette Valley from Barlow Trail Road':
        print('')
    elif landmarkname == 'Williamette Valley from Portland':
        print('')
    elif landmarkname == 'Roseburg':
        print('')










































# used to return a number of how many pawns are still alive and present
def how_many_pawns_are_left():
    counter = 0
    if pawn1.isdead == False and pawn1.ismissing == False:
        counter += 1
    if pawn2.isdead == False and pawn2.ismissing == False:
        counter += 1
    if pawn3.isdead == False and pawn3.ismissing == False:
        counter += 1
    if pawn4.isdead == False and pawn4.ismissing == False:
        counter += 1
    return counter
        



        #TODO: THIS SYSTEM IS NOT REALLY VERY FUNCTIONAL RIGHT NOW AND KINDA SUCKS
# nothinghappened returns a flavor text, like someone saying it's a nice day, or nothing at all.
def nothinghappened():
    global nothinghappenedmessage, nothinghappen
    p1 = ''
    p2 = ''
    p3 = ''
    p4 = ''

    you = ['What a pleasant day.',
        'The day passed without consequence.',
        'Another day on the trail.',
        'You miss home.',
        'You wonder if there is a god.']
    conversation = [p1 + ' makes an offensive joke at ' + p2 + '"s expense.']
    weather_nice = [p1]
    weather_rain = [p1]
    weather_snow = [p1]
    weather_acid_rain = [p1]

    n = roll(6) # 1 in 6 chance of returning a message
    if n == 6:
        n = roll(3) # to determine what kind of message is returned
        if n == 1:
            n = roll(2) # fifty percent chance of returning a message
            if n == 2:
                nothinghappenedmessage = random.choice(you)
            else: nothinghappenedmessage = ''

    else:
        nothinghappenedmessage = ''
    nothinghappen = True
    return


# makewell takes a pawn and returns them healthy
def makewell(pawn):
    pawn.issick = False
    pawn.cond = 'Healthy'
    pawn.exhaustion = 0
    pawn.hunger = 0
    pawn.isstarving = False
    pawn.ishungry = False
    pawn.sickness = 0
    pawn.ismissing = False
    return pawn

# chooses a random pawn living!
def chooserandompawn():
    global pawn4, pawn3, pawn2, pawn1, pawn0

    all_others_gone = all(p.isdead or p.ismissing for p in [pawn1, pawn2, pawn3, pawn4])

    while True:
        n = randint(1, 5)
        if n == 1:
            x = pawn1
        elif n == 2:
            x = pawn2
        elif n == 3:
            x = pawn3
        elif n == 4:
            x = pawn4
        elif n == 5:
            if all_others_gone:
                return pawn0
            continue
        else:
            continue

        if not x.isdead and not x.ismissing:
            return x

# pawn_punish is for choosing a random pawn and changing its attributes.
def pawn_punish(action):
    global pawn1, pawn2, pawn3, pawn4, pawn0, stopped
    clr()
    
    p = chooserandompawn() # should choose a random pawn who is alive and not missing

    if action == 'pawn dies':
        accidents = [
f'''While looking for a place to piss, {p.name} fell into a mineshaft.  It's
a long way down; there's no way they survived.''',
f'''{p.name}'s pipe rifle blew up while they were cleaning it, killing them.''', 
f'''{p.name} fell off a cliff and died.''',
f'''While scavenging for supplies, {p.name} accidentally triggered a hidden
landmine. It's a brutal end to their journey.''',
f'''{p.name} attempted to cross a rickety bridge, but it collapsed under
their weight, plunging them into the rocky ravine below.''',
f'''{p.name} drank green glowing water. Their death was slow and agonizing.''',
f'''While trying to examine a broken-down vehicle, {p.name} accidentally
ignited leaking fuel, resulting in a fiery explosion, and killing them.''',
f'''{p.name} committed suicide.''',
f'''While exploring some old ruins, the ceiling collapsed, burying
{p.name} under tons of debris.'''
       ]
        p.isdead = True
        p.mourn = True
        p.cond = f'{R}Dead{D}'
        p.causeofdeath = 'Tragic Accident.'
        print(random.choice(accidents))
        if p is pawn0:
            print('\nYour journey ends here.')
            game_over()
            return
        
    elif action == 'pawn kidnapped':
        if p is pawn0:
            print(f'''
        {p.name} has been kidnapped!  With no one left to help,
        there is no hope of rescue.  Your journey ends here.''')
            game_over()
            return
        p.ismissing = True
        p.cond = 'Missing'
        print(f'''{p.name} has been kidnapped!''')
    
    elif action == 'pawn lost':
        if p is pawn0:
            print(f'''
        {p.name} has gotten lost, alone, with no one left to search for them.
        They wander for days but never find their way back.
        Your journey ends here.''')
            game_over()
            return
        p.ismissing = True
        daysmissing = randint(1,7)
        if daysmissing == 7:
            daysmissing = 100
        stopped = True
        n = 0
        print(f'''
        {p.name} has gotten lost.  Nobody can locate them.
        
        1) Continue
        ''')
        choice = prompt_int()
        if choice == 1:
            while True:
                if n >= 7:
                    print(f'''{p.name} is missing.
                          
                    They have been missing for {n} days so far.
                    It is safe to assume they won't be coming back.''')
                    stopped = False
                    
                    break
                if n >= daysmissing:
                    print(f'''{p.name} has returned to the wagon!''')
                    stopped = False
                    break
                else:
                    print(f'''{p.name} is missing.
                    
                    They have been missing for {n} days so far.
                    Should we wait, to see if they return?  If they don't come back
                    within a week, it's safe to assume they're dead.
                    
                    1) Continue waiting
                    2) Return to the trail''')
                    choice = prompt_int()
                    if choice == 1:
                        advance()
                    break
    
    elif action == 'typhoid fever':
        p.issick = True
        p.sickness = 1
        p.cond = 'typhoid fever'

    elif action == 'dysentery':
        p.issick = True
        p.sickness = 1
        p.cond = 'dysentery'

    elif action == 'cholera':
        p.issick = True
        p.sickness = 1
        p.cond = 'cholera'

    if p == pawn1:
        pawn1 = p
    elif p == pawn2:
        pawn2 = p
    elif p == pawn3:
        pawn3 = p
    elif p == pawn4:
        pawn4 = p

    print('''
    1) Continue''')
    choice = prompt_int()
    if choice == 1:
        return

# obstacles
def obstacle(a): # a is the difficulty variable, which is only used to set up the roll
# that determines whether an obstacle has happened.  It doubles as a way of avoiding
# an infinite recursion loop when it calls back itself to actually set up and return
# an obstacle.
    global difficulty, inventory, pawn1, pawn2, pawn3, pawn4, pawn0, pace, stopped, stoppedmessage

    ####### HARD OBSTACLES #######
    if a == 'hard': # HARD OBSTACLES GO HER
        x = randint(1,2)
        if x == 1: # HARD OBSTACLE 1 (pawn dies)
            pawn_punish('pawn dies')
            return
        elif x == 2: # HARD OBSTACLE 2 (pawn is kidnapped)
            n = roll(6,difficulty)
            if n <= 3: # on a roll of 3 or lower, minus difficulty
                pawn_punish('pawn kidnapped')
                return
            else:
                nothinghappened()
                return
            
    ####### MEDIUM OBSTACLES #######
    elif a == 'medium': # MEDIUM OBSTACLES GO HERE
        clr()
        x = randint(1,7) # between 1 and (total number of medium obstacles)
        if x == 1:
            # max percentage lost in calamity
            if difficulty == 1:
                x = 0.15
            elif difficulty == 2:
                x = 0.25
            elif difficulty == 3:
                x = 0.35
            lostfood = randint(1, max(1, round(inventory['food'] * x)))
            inventory['food'] -= lostfood
            print(f'''You lose {str(lostfood)} pounds of food due to spoilage.
                  
                  1) Continue''')
            choice = prompt_int()
            if choice == 1:
                return
        elif x == 2: # MEDIUM OBSTACLE 2: A thief stole [x amount of item]
            stolenitem = random.choice(['food', 'spare parts', 'iodine', 'rounds', 'medikits'])
            stolenamount = int(round(inventory[stolenitem] / 10))
            inventory[stolenitem] /= 10
            print(f'''A thief stole {stolenamount} {stolenitem}!
                  
                  1) Continue''')
            choice = prompt_int()
            if choice == 1:
                return
        elif x == 3:
            pawn_punish('pawn lost')
            return
        elif x == 4: # random sicknesses go here
            sickroll = roll(6)
            if sickroll == 1:
                pawn_punish('typhoid fever')
            elif sickroll == 2:
                pawn_punish('snake bite')
            elif sickroll == 3:
                pawn_punish('dysentery')
            elif sickroll == 4:
                pawn_punish('cholera')
            elif sickroll == 5:
                pawn_punish('turn for the worst')
            elif sickroll == 6:
                pawn_punish('fever')
        
    ####### EASY OBSTACLES #######
    elif a == 'easy': # EASY OBSTACLES GO HERE
        clr()
        x = randint(1,2) # between 1 and (total number of medium obstacles)
        if x == 1: # Easy Obstacle 1e
            largeobjet = random.choice(randomlargeobjects)
            stoppedmessage = f'Temporarily stopped due to {largeobjet}'
            print(f'''Just ahead, {largeobjet} has impeded progress for the day.
                  
                  1) Continue''')
            choice = prompt_int()
            if choice == 1:
                stopped = True
                advance()
                return
        elif x == 2:
            print('''Easy obstacle 2''')
            choice = prompt_int()
            if choice == 1:
                return
    ### obstacle_easy = {
    #    1: f'''The trail is impassable.''',
    #    2: f'''Flat tire.''',
    ##    3: f'''Toxen harness needs replaced.''',
    ####    4: f'''You had a station wagon axle break.''',
    #    5: f'''You took the wrong trail.''',
    #    6: f'''Rough terrain.''',
    ####    7: f'''Rough terrain.''',
    #    8: f'''You've lost the trail.''',
    #    9: f'''Bad Water''',
    ##    10: f'''No Water''',
    #    11: f'''No grass for the oxen.''',
    #    12: f'''An ox wandered off.''',
    #    13: f'''An ox is sick.''',
    #    14: f'''An ox died.''',
    #    15: f'''You took the wrong trail.''',
    ##    16: f'''A fire in your wagon destroyed [x amount of items].''',
    ####    17: f'''[player] got lost.''',
    #    18: f'''[player] is suffering from exhaustion.''',
    #    19: f'''[player] has a fever.'''


    ####### BOONS #######        
    elif a == 'boon': # BOONS GO HERE
        clr()
        x = randint(1,5) # between 1 and (total number of boons)
        if x == 1: # BOON 1 (find abandoned wagon)
            x = randint(1,6) # to determine type of item found
            if x == 1:
                x == randint(1,100)
                inventory['food'] += x
                print(f'''
                You find {x} pounds of food in an abandoned wagon!''')
            if x == 2:
                x = randint(1,6)
                if x == 2:
                    x = randint(1,2)
                    print(f'''
                    You find {x} toxen hanging around an abandoned wagon!''')
                    inventory['toxen'] += x
                else:
                    print('''
                    You locate an old abandoned wagon, but find nothing of valuable.''')
            if x == 3:
                x = randint(1,25)
                inventory['rounds'] += x
                print(f'''
                You find {x} rounds in an abandoned wagon!''')
            if x == 4:
                x = randint(1,5)
                inventory['iodine'] += x
                print(f'''
                You find {x} iodine tablets in an abandoned wagon!''')
            if x == 5:
                x = randint(1,5)
                inventory['medikits'] += x
                print(f'''
                You find {x} medikits in an abandoned wagon!''')
            if x == 6:
                x = randint(1,5)
                inventory['spare parts'] += x
                print(f'''
                You find {x} spare parts in an abandoned wagon!''')
        elif x == 2: # BOON 2 Found some berries!
            x = randint(1, 10)
            inventory['food'] += x
            print(f'''
            You find {x} pounds worth of wild berries!''')
        elif x == 3: # BOON 3 Pawn got better!
            if (pawn4.isdead == False or pawn4.ismissing == False) and pawn4.issick == True:
                pawn4 = makewell(pawn4)
                print(f'''{pawn4.name} is feeling suddenly much better!''')
            elif (pawn3.isdead == False or pawn3.ismissing == False) and pawn3.issick == True:
                pawn3 = makewell(pawn3)
                print(f'''{pawn3.name} is feeling suddenly much better!''')
            elif (pawn2.isdead == False or pawn2.ismissing == False) and pawn2.issick == True:
                pawn2 = makewell(pawn2)
                print(f'''{pawn2.name} is feeling suddenly much better!''')
            elif (pawn1.isdead == False or pawn1.ismissing == False) and pawn1.issick == True:
                pawn1 = makewell(pawn1)
                print(f'''{pawn1.name} is feeling suddenly much better!''')
            elif pawn0.issick == True:
                pawn0 = makewell(pawn0)
                print(f'''{pawn0.name} is feeling suddenly much better!''')
            else:
                return nothinghappened()
        elif x == 4: # BOON 4 pace boost
            pace += random.uniform(pace * 1.05, pace * 1.35)
            print(f'''You find a shortcut!''')
        elif x == 5: # BOON 5 missing pawn returns
            if pawn4.ismissing:
                pawn4.ismissing = False
                makewell(pawn4)
                print(f'''{pawn4.name} has found their way back to the wagon and rejoins the party!''')
            elif pawn3.ismissing:
                pawn3.ismissing = False
                makewell(pawn3)
                print(f'''{pawn3.name} has found their way back to the wagon and rejoins the party!''')
            elif pawn2.ismissing:
                pawn2.ismissing = False
                makewell(pawn2)
                print(f'''{pawn2.name} has found their way back to the wagon and rejoins the party!''')
            elif pawn1.ismissing:
                pawn1.ismissing = False
                makewell(pawn1)
                print(f'''{pawn1.name} has found their way back to the wagon and rejoins the party!''')
            else:
                return nothinghappened()

    ####### INSTANTIATION I THINK IS WHAT THIS PART IS CALLED #######
    else: # this should always be the first branch
        n = roll(6) # roll a d6 to check for a boon
        if n == 6: # if it's exactly a 6:
            m = roll(2) # roll a 50% roll
            if m == 2:
                obstacle('boon')
            else:
                return nothinghappened()
        n = roll(6,a) # roll another d6 with difficulty reducing the output
        if n != 1: # as long as it isn't 1, nothing bad happens
            return nothinghappened()
        n = roll(6,a) # if it was a 1, determine how bad it is
        if n >= 3 and n < 6: # on a roll of 3, 4 or 5, easy obstacle
            obstacle('easy')
        elif n == 2: # if n = 2, medium obstacle
            obstacle('medium')
        elif n == 1: # on a roll of 1, hard obstacle
            obstacle('hard')
        else: # if it lands on a 6, nothing bad happens
            return nothinghappened()
    print(f'''
    1) Continue
        ''')
    choice = prompt_int()
    if choice == 1:
        return
        
def conditions():
    global weatherdef, weatherdic
    print(f'''Wagon conditions:
          
    Weather conditions: {weatherdef}: {weatherdic[weatherdef][3]}
          
    Environmental conditions:''')
    print(f'''1) Continue
    ''')
    choice = prompt_int()
    if choice == 1:
        return stats_interface()

# updates the date
def dateupdate():
    global day, date, dateday, datemonth, dateyear, seasondef

    #advance the day (days on the trail) and date (1 being March 1st, 2030)
    day += 1
    date += 1
    dateday += 1

    # changing the month
    if date >= 0 and date < 30:
        datemonth = 'March'
        dateday = 1
    elif date >= 30 and date < 60:
        datemonth = 'April'
        dateday = 1
    elif date >= 60 and date < 90:
        datemonth = 'May'
        dateday = 1
    elif date >= 90 and date < 120:
        datemonth = 'June'
        dateday = 1
    elif date >= 120 and date < 150:
        datemonth = 'July'
        dateday = 1
    elif date >= 150 and date < 180:
        datemonth = 'August'
        dateday = 1
    elif date >= 180 and date < 210:
        datemonth = 'September'
        dateday = 1
    elif date >= 210 and date < 240:
        datemonth = 'October'
        dateday = 1
    elif date >= 240 and date < 270:
        datemonth = 'November'
        dateday = 1
    elif date >= 270 and date < 300:
        datemonth = 'October'
        dateday = 1
    elif date >= 300 and date < 330:
        datemonth = 'December'
        dateday = 1
    elif date >= 330 and date < 360:
        datemonth = 'January'
        dateday = 1
        dateyear = '2031'
    elif date  >= 360 and date < 390:
        datemonth = 'February'
        dateday = 1
    elif date >= 390 and date < 420:
        datemonth = 'March'
        dateday = 1
    # changing the season
    if date >= 1 and date <90:
        seasondef = 'Spring'
    if date >= 90 and date < 180:
        seasondef = 'Summer'
    if date >= 180 and date < 270:
        seasondef = 'Autumn'
    if date > 270:
        seasondef = 'Spring'

def settings():
    global gas, gasdef, lastprint, A, B, R, G, W, Y, B, G, D, incolor
    clr()
    print(lastprint)
    print(f'''
    1) Change animation speed
    2) Change color settings
    3) Go back
        ''')
    choice = prompt_int()
    if choice == 1:
        print(f'''
        Current animation speed is set to {gasdef}.

        1) Slow
        2) Standard
        3) Fast
        4) Fast-Forward
''')
        choice = prompt_int()
        if choice == 1:
            gas = 0.60
            gasdef = 'Slow'
            lastprint = ('Animation speed set to Slow.')
        elif choice == 2:
            gas = 0.30
            gasdef = 'Standard'
            lastprint = ('Animation speed set to Standard.')
        elif choice == 3:
            gas = 0.15
            gasdef = 'Fast'
            lastprint = ('Animation speed set to Fast.')
        elif choice == 4:
            gas = 0.05
            gasdef = 'Fast-Forward'
            lastprint = ('Animation speed set to Fast-Forward.')
        settings()
    elif choice == 2:
        if incolor == 'color':
            print(f'''
        Current color setting set to {A}C{B}O{R}L{G}O{W}R{Y}F{B}U{G}L{D}!''')
        elif incolor == 'blackandwhite':
            print(f'''
        Current color settings set to Black and white.''')
        else:
            print(f'''
        Current color settings set to Monochrome green.''')
        print('''
        1) Default colors
        2) Black and white
        3) Monochrome green (does not currently work :( )
        4) Exit''')
        choice = prompt_int()
        if choice == 1:
            A = '\033[94m'
            Y = '\033[93m'
            R = '\033[91m'
            G = '\033[92m'
            W = '\033[97m'
            B = '\033[38;2;165;42;42m'
            D = '\033[0m' # default (usually white)
            incolor = 'color'
        if choice == 2:
            A = '\033[97m'
            Y = '\033[97m'
            R = '\033[97m'
            G = '\033[97m'
            W = '\033[97m'
            B = '\033[97m'
            D = '\033[97m'
            incolor = 'blackandwhite'
        elif choice == 3: # TODO fix this or get rid of it or something
            A = '\033[92m' # does not work 
            Y = '\033[92m' # does not work 
            R = '\033[92m' # does not work 
            G = '\033[92m' # does not work 
            W = '\033[92m' # does not work 
            B = '\033[92m' # does not work 
            D = '\033[92m' # does not work 
            incolor = 'green'
        settings()

    else:
        return
    
def stats_interface():
    # Declare global variables
    global pawn0, pawn1, pawn2, pawn3, pawn4, pawn0cond, pawn1cond, pawn2cond, pawn3cond, pawn4cond, date
    global score, statline, day, inventory, p0vocation, pawns, pace, destination_name_next
    global distance_from_radiation, distance_from_radiation_speed, nothinghappen

    W = 77  # total box width including both | borders

    def row(left='', right=''):
        # Renders a two-column row that always fits within W chars
        inner = W - 2  # space between the two | borders
        # Truncate left if it would overflow
        max_left = inner - len(right) - 1
        if len(left) > max_left:
            left = left[:max_left - 1] + '…'
        gap = inner - len(left) - len(right)
        return f'|{left}{" " * gap}{right}|'

    def full(text=''):
        # Renders a full-width left-aligned row
        inner = W - 2
        if len(text) > inner:
            text = text[:inner - 1] + '…'
        return f'|{text:<{inner}}|'

    border = '+' + '-' * (W - 2) + '+'
    title  = 'Post-Nuclear Oregon Trail'

    pawn0cond = f'{pawn0.name}: {pawn0.cond}'
    pawn1cond = f'{pawn1.name}: {pawn1.cond}'
    pawn2cond = f'{pawn2.name}: {pawn2.cond}'
    pawn3cond = f'{pawn3.name}: {pawn3.cond}'
    pawn4cond = f'{pawn4.name}: {pawn4.cond}'

    print(f'Score: {score}')
    print(f'Date: {date}')
    print(border)
    print(f'|{title:^{W-2}}|')
    print(border)
    print(row(f' {pawn0cond}', f'{p0vocation} '))
    print(row())
    print(row(f' Day: {day}',                              f'Pogs: {inventory["pogs"]} '))
    print(row(f' Weather: {weatherdef}',                   f'Slammers: {inventory["slammers"]} '))
    print(row(f' Pace: {pace:.2f} miles today',            f'Food: {inventory["food"]:.2f} lbs '))
    print(row(f' Distance to {destination_name_next}: {distance_to_next:.2f} miles', f'Toxen: {inventory["toxen"]} '))
    print(row(f' {pawn1cond}',                             f'Rounds: {inventory["rounds"]} '))
    print(row(f' {pawn2cond}',                             f'Iodine Tablets: {inventory["iodine"]} '))
    print(row(f' {pawn3cond}',                             f'Medikits: {inventory["medikits"]} '))
    print(row(f' {pawn4cond}',                             f'Spare Parts: {inventory["spare parts"]} '))
    print(row())
    print(full(f' The radiation is approx. {distance_from_radiation:.2f} miles behind you'))
    print(full(f' It will be traveling at {distance_from_radiation_speed} miles today.'))
    print(full(f' Your total wagon weight is {weight:.2f} lbs'))
    print(border)
    print('')
    print('Notices:')
    if stopped == True:
        print(stoppedmessage)

def status():
    print('''
        Check status:
        1) Party
        2) Inventory
        3) Wagon
        4) Journey
        5) Return
        9) Check flags
          ''')
    choice = prompt_int()
    if choice == 1:
        clr()
        if pawn1.isdead:
            print(f'''{pawn1.name}: {R}Dead{D})''')
        if pawn1.ismissing:
            print(f'''{pawn1.name}: {R}Missing{D})''')
        if not pawn1.isdead and not pawn1.ismissing:
            print(f'''{pawn1.name}: {pawn1.cond}
            weight: {pawn1.weight:.2f} lbs''')
        if pawn2.isdead:
            print(f'''{pawn2.name}: {R}Dead{D})''')
        if pawn2.ismissing:
            print(f'''{pawn2.name}: {R}Missing{D})''')
        if not pawn2.isdead and not pawn2.ismissing:
            print(f'''{pawn2.name}: {pawn2.cond}
            weight: {pawn2.weight:.2f} lbs''')
        if pawn3.isdead:
            print(f'''{pawn3.name}: {R}Dead{D})''')
        if pawn3.ismissing:
            print(f'''{pawn3.name}: {R}Missing{D})''')
        if not pawn3.isdead and not pawn3.ismissing:
            print(f'''{pawn3.name}: {pawn3.cond}
            weight: {pawn3.weight:.2f} lbs''')
        if pawn4.isdead:
            print(f'''{pawn4.name}: {R}Dead{D})''')
        if pawn4.ismissing:
            print(f'''{pawn4.name}: {R}Missing{D})''')
        if not pawn4.isdead and not pawn4.ismissing:
            print(f'''{pawn4.name}: {pawn4.cond}
            weight: {pawn4.weight:.2f} lbs''')
        if hascat:
            print(f'''{partycat.name}
            weight: {partycat.weight} lbs''')
        print('\n1) Continue')
        choice = prompt_int()
        if choice == 1:
            status()
    elif choice == 2:
        clr()
        for key, value in inventory.items():
            print(f'{key}: {value}')
        print('\n1) Continue')
        choice = prompt_int()
        if choice == 1:
            status()
    elif choice == 3:
        clr()
        print(f'''
        Year: {wagon.year}
        Make: {wagon.make}
        Color: {wagon.color}
        Body Style: {wagon.body_style}
        Engine Type: {wagon.engine_type}
        Transmission: {wagon.transmission}
        Mileage: {wagon.mileage}
        Interior Features: {', '.join(wagon.interior_features)}
        Accessories: {', '.join(wagon.accessories)}

        Condition: {wagon.condition}
        Total wagon weight: {get_weight():.2f} lbs
''')
        print('\n1) Continue')
        choice = prompt_int()
        if choice == 1:
            status()
    elif choice == 4:
        clr()
        print(f'''
              Miles traveled so far: {distance_traveled}
              Miles to go to Roseburg (estimate): {distance_to_roseburg}
              Departure date: {journey_date_start}
              Days traveled: {day}
              Next landmark: {destination_name_next}
              Previous landmark: {destination_previous}
              Landmarks visited: {landmarkcount}
              Food consumed: {foodate} lbs
              ''')
    elif choice == 5:
        return
    elif choice == 9:
        checkflags()
        print('\n1) Continue')
        choice = prompt_int()
        if choice == 1:
            status()

def checkflags():
    print(f'''
p0vocation = '{p0vocation}'
storename = '{storename}'
month = '{month}'
date = {date}
day = {day}
pace = {pace}
pawns = {pawns}
totalmeat = {totalmeat}
stoppeddaysleft = {stoppeddaysleft}
difficulty = {difficulty}
pacedef = '{pacedef}'
meals = {meals}
weatherdef = '{weatherdef}'
rationdef = '{rationdef}'
seasondef = '{seasondef}'
messagelog = '{messagelog}'
river_failure_log = '{river_failure_log}'
lastprint = '{lastprint}'
score = {score}
pawncurrent = {pawncurrent}
toxenhealth = {toxenhealth}
gas = {gas}
gasdef = '{gasdef}'
riverdepth = {riverdepth}
riverdepthestimatehigh = {riverdepthestimatehigh}
riverdepthestimatelow = {riverdepthestimatelow}
riverconditions = '{riverconditions}'
nothinghappenedmessage = '{nothinghappenedmessage}'
dateyear = {dateyear}
datemonth = '{datemonth}'
dateday = {dateday}

starthunt = {starthunt}
youdonothaveenoughpogs = {youdonothaveenoughpogs}
needtwotoxen = {needtwotoxen}
inventory_initiated = {inventory_initiated}
outoffood = {outoffood}
stopped = {stopped}
atlandmark = {atlandmark}
landmark_initialize = {landmark_initialize}
cannibal = {cannibal}
recursioncheck = {recursioncheck}
returning = {returning}
nothinghappen = {nothinghappen}
incolor = {incolor}
          
1) Hot dog!'''
          )

def read_journal_entry():
    global current_entry
    
    clr()
    print(f"Journal entry {current_entry + 1}/{len(journal)}:")
    print(journal[current_entry])

    while True:
        choice = prompt_int("1) Next entry\n2) Previous entry\n3) Read entire journal\n4) Return to the trail\n")

        if choice == 1:
            current_entry = min(current_entry + 1, len(journal) - 1)
            break
        elif choice == 2:
            current_entry = max(current_entry - 1, 0)
            break
        elif choice == 3:
            read_entire_journal()
            break
        elif choice == 4:
            return

def read_entire_journal():
    clr()
    for i, entry in enumerate(journal):
        print(f"Journal entry {i + 1}/{len(journal)}:")
        print(entry)
        input("Press Enter to continue...")
    input("End of journal. Press Enter to return to the trail...")

def read_journal():
    global current_entry
    
    clr()
    current_entry = 0
    while True:
        if current_entry == 0:
            print(f"Journal:\n1) Read first entry\n2) Read entire journal\n3) Return to the trail")
        else:
            print(f"Journal entry {current_entry + 1}/{len(journal)}:")
            print(journal[current_entry])
            print("1) Read next entry\n2) Read previous entry\n3) Read entire journal\n4) Return to the trail")

        choice = prompt_int()
        if choice == 1 and current_entry == 0:
            read_journal_entry()
        elif choice == 2 and current_entry == 0:
            read_entire_journal()
        elif choice == 3:
            return
        elif choice == 1 and current_entry > 0:
            current_entry = min(current_entry + 1, len(journal) - 1)
        elif choice == 2 and current_entry > 0:
            current_entry = max(current_entry - 1, 0)
        elif choice == 3:
            read_entire_journal()
        elif choice == 4:
            return

def wager_prompt_int(prompt_message='\n(between 5 and 12 pogs)\n>>> '):
    global opponentpogs, inventory
    
    choice = input(prompt_message)
    print(choice)
    
    if not choice.isdigit():
        print('Error: Invalid option')
        return wager_prompt_int(prompt_message)
    
    choice = int(choice)  # Convert input to integer
    
    if choice > inventory['pogs']:
        print('Error: Not enough pogs')
        return wager_prompt_int(prompt_message)
    
    if choice > opponentpogs:
        print('Error: Opponent does not have enough pogs')
        return wager_prompt_int(prompt_message)
    
    if choice < 5 or choice > 12:
        print('Error: Wager out of range (5 - 12 pogs)')
        return wager_prompt_int(prompt_message)
    
    return choice

def play_pogs():
    global inventory, opponentpogs, people_descriptions, difficulty
    
    clr()
    opponentpogs = 0
    winnings = 0
    
    # Determine opponent's pogs based on difficulty
    if difficulty == 1:
        opponentpogs = random.randint(100, 1000)
    elif difficulty == 2:
        opponentpogs = random.randint(50, 500)
    elif difficulty == 3:
        opponentpogs = random.randint(1, 100)
    
    print(f'''Pogs!
          
    Lo: {random.choice(people_descriptions)} challenges you to pogs! Do you accept?
        
    1) Yes!
    2) No
    3) How to play
    ''')
    
    choice = prompt_int()
    
    if choice == 3:
        print('''Pogs Rules:
              
        Make a stack of face-up pogs, with an equal number of pogs wagered by each
        player (5-10).
              
        Take turns throwing the slammer down at the stack. Collect any pogs that
        land face-down.
              
        Play until there aren't any pogs left to flip. Whoever collects the most
        pogs is the winner.
              
        1) Continue''')
        
        choice = prompt_int()
        
        if choice == 1:
            play_pogs()
    
    elif choice == 2:
        return
    
    elif choice == 1:
        if inventory['slammers'] == 0:
            print(f'''You can't gamble with pogs if you don't have a slammer!
                  
            1) Return''')
            
            choice = prompt_int()
            
            if choice == 1:
                return
            
            return
        
        while True:
            clr()
            
            print(f'''
                Your pogs: {inventory['pogs']}
                Your opponent's pogs: {opponentpogs}
            ''')
            
            print('''
                You've got a rad slammer that has an 8-ball on one side and a yin-yang
                on the other. It's a solid, evenly weighted slammer. Toss it to see
                who goes first.
                
                1) Toss that slammer
                2) Quit gambling
            ''')
            
            choice = prompt_int()
            
            if choice == 2:
                return
            
            elif choice == 1:
                toss_actual = random.choice(['8-ball', 'Yin-yang'])
                toss_guess = random.choice(['8-ball', 'Yin-yang'])
                
                print(f'Your opponent calls out, "{toss_guess}!"')
                print(f'It lands {toss_actual}-side up.')
                
                if toss_actual == toss_guess:
                    print('''Your opponent goes first.
                    
                    1) Continue''')
                    
                    playersturn = False
                
                else:
                    print('''You go first.
                    
                    1) Continue''')
                    
                    playersturn = True
                
                choice = prompt_int()
                
                if choice == 1:
                    while True:
                        if playersturn:
                            print('How many pogs would you like to wager?')
                            print('')
                            wager = wager_prompt_int()
                            inventory['pogs'] -= wager
                            opponentpogs -= wager
                            winnings = 0 - wager
                            pogstack = wager * 2
                        else:
                            if opponentpogs <= 10:
                                opponentwager = opponentpogs
                            else:
                                opponentwager = random.randint(5, 12)
                            
                            wager = opponentwager
                            inventory['pogs'] -= wager
                            opponentpogs -= wager
                            winnings = 0 - wager
                            pogstack = wager * 2
                        
                        print(f'Your wager: {wager} pogs')
                        
                        while pogstack > 0:
                            clr()
                            
                            print(f'''
                                Your pogs: {inventory['pogs']}
                                Your opponent's pogs: {opponentpogs}
                                Pogstack: {pogstack}
                            ''')
                            
                            if playersturn:
                                print('1) Slam the pogstack!')
                            else:
                                print('Your opponent slams the pogstack!\n')
                                print('')
                                print('1) Continue')
                            
                            choice = prompt_int()
                            
                            if choice == 1:
                                pogs_face_up = 0
                                pogs_face_down = 0
                                
                                for pog in range(pogstack):
                                    random_outcome = random.randint(1, 100)
                                    
                                    if random_outcome <= 40:
                                        pogs_face_up += 1
                                    else:
                                        pogs_face_down += 1
                                
                                # Update the inventory and opponent pogs based on the outcome
                                if playersturn:
                                    inventory['pogs'] += pogs_face_down
                                else:
                                    opponentpogs += pogs_face_down
                                
                                # Only reduce the pogstack by the number of pogs that landed face-down
                                pogstack -= pogs_face_down
                                
                                print('')
                                time.sleep(gas)
                                print('SLAM!')
                                time.sleep(gas)
                                
                                print(f'{pogs_face_down} pogs land face-down.')
                                print('')
                                
                                if playersturn:
                                    print('You add them to your inventory.')
                                    winnings += pogs_face_down
                                else:
                                    print('Your opponent adds the pogs to their inventory.')
                                
                                print(f'''
                                    Your pogs: {inventory['pogs']}
                                    Your opponent's pogs: {opponentpogs}
                                    Pogstack: {pogstack}
                                ''')
                                
                                print('1) Next round')
                                choice = prompt_int()
                                
                                if choice == 1:
                                    playersturn = not playersturn
                                    pogs_face_up = 0
                                    pogs_face_down = 0
                        
                        # After the pogstack is depleted
                        clr()
                        print(f'''
                            The game is over.
                            
                            Your final pogs: {inventory['pogs']}
                            Opponent's final pogs: {opponentpogs}
                        ''')
                        
                        if winnings >= 0:
                            print(f'Congratulations! Your winnings: {winnings} pogs')
                        else:
                            print(f'You lost: {abs(winnings)} pogs.')
                        
                        print('''
                            1) Make a new wager
                            2) Return to the wagon
                        ''')
                        
                        choice = prompt_int()
                        
                        if choice == 2:
                            return

















def cat_update():
    global hascat, inventory, partycat, foodate
    if inventory['food'] <= partycat.weight / 10:
        hascat = False
        clr()
        print(f'''{partycat.name} has left your party in search of food.''')
        choice = prompt_int()
        if choice == 1:
            return
    else:
        inventory['food'] -= partycat.weight / 10
        foodate += partycat.weight / 10
        partycat.weight *= random.uniform(0.995, 1.01)
        return



def advance(): # This is the function which advances the day, rolls for random shit and causes shit to go
    global day, pawns, distance_to_next, pace, pacedef, destination_name_next, score, distance_from_radiation_speed, distance_from_radiation
    global distance_traveled, distance_to_roseburg, outoffood, date, pawndic, toxenhealth, messagelog, pace_previous, pacedef_previous
    global weatherdic, distance_from_previous, seasondef, atlandmark, landmark_initialize, recursioncheck, stopped, stoppeddaysleft
    global pawn0, pawn1, pawn2, pawn3, pawn4, nothinghappenedmessage, hashunted, weight, partycat, hascat

    # determine if player is stopped, and if so, how many days left
    if stopped == True: # THIS IS BROKEN AS FUCK
        animate_frames_stopped()
        pace = 0
        pacedef = 'Stopped'
        stoppeddaysleft -= 1
        if stoppeddaysleft <= -1:
            stopped = False
            pacedef = 'Standard'
            pace = 15
    else:
        animate_frames_moving()

    # Update immediate stats
    score += 1
    dateupdate()

    # Consumes food, makes sick pawns sicker (or better), kills them if conditions worsen
    pawn_update()

    # Cat eats; if no food, cat leaves
    if hascat:
        cat_update()

    # Also do toxenhealth change due to weather and pace
    
    toxenhealth = toxenhealthupdate(toxenhealth)

    # Fourth is to set radiation speed
    distance_from_radiation_speed_randomizer()
    distance_from_radiation -= (distance_from_radiation_speed - pace)
    if distance_from_radiation <= 0:
        death_radiation()

    # Fifth is to establish distance traveled and reinitialize pace
    distance_traveled += pace
    distance_from_previous += pace
    distance_to_next -= pace
    if distance_to_next <= 0:
        distance_to_next = 0
        atlandmark = True
    distance_to_roseburg -= pace
    pace = pacereset()

    # check the date, change season
    if date in holidaydef:
        holiday(date)

    # If player has arrived at a landmark, roll for event and do event stuff
    
    if atlandmark == True:
        landmark()
        # TODO: update destination_name_next and such here
        
    # If player did NOT arrive at a landmark, then roll to see if there's an obstacle
    if stopped == False: # only can happen if wagon is moving
        if atlandmark == False:
            if random.choice([True, False]): # 50% chance of even beginning obstacle function
                obstacle(difficulty)

    # Last thing to do is mourn the dead.
    if pawn4.mourn == True:
        pawn4 = mourn_dead(pawn4)
    if pawn3.mourn == True:
        pawn3 = mourn_dead(pawn3)
    if pawn2.mourn == True:
        pawn2 = mourn_dead(pawn2)
    if pawn1.mourn == True:
        pawn1 = mourn_dead(pawn1)

    # finally, reset triggers
    atlandmark = False
    landmark_initialize = True
    recursioncheck = False
    nothinghappenedmessage = ''
    hashunted = False
    weight = get_weight()














def run_game():
    global nothinghappen, nothinghappenedmessage, loopinterrupt, hashunted, partycat, weight, choice
    start()
    registrar()
    startingdate()

    while loopinterrupt == False:
        clr()
        stats_interface()
        if nothinghappen == True:
            print(nothinghappenedmessage)
        nothinghappen = False

        print('1) Advance to Next Day  2) Change Settings  3) Read Journal  4) Hunt')
        print('5) Check status  6) Play Disc Golf  7) Cats  8) Trade')
        print('animations: 15 9 12 15 17 18 20, names: 10 cats: 11 13 journal: 14, pogs: 19')

        choice = prompt_int()
        if choice == 1:
            advance()
        if choice == 2:
            settings()
        if choice == 3:
            read_journal()
        if choice == 4:
            if hashunted == True:
                print('''You have already hunted all you can today.
                      ''')
                print('1) Continue')
                choice = prompt_int()
                if choice == 1:
                    pass
            elif hashunted == False:
                hunt()
        if choice == 5:
            status()
        if choice == 7:
            animals()
        if choice == 8:
            trade()
        if choice == 9:
            animate_ford_success()
        if choice == 0:
            animate_ford_failure()
        if choice == 15:
            animate_caulk_failure()
        if choice == 6:
            discgolf()
        if choice == 12:
            animate_caulk_success()
        if choice == 11:
            partycat = generate_cat()
        if choice == 10:
            print(generate_name())
            print(random.choice(people_descriptions))
            choice = prompt_int()
            if choice == 1:
                print('beep beep')
        if choice == 14:
            journal.append('bloopy bloopy doop doop')
        if choice == 13:
            print(vars(partycat))
            choice = prompt_int()
            if choice == 1:
                print('beep beep')
        if choice == 16:
            print(pawn0)
            print(pawn4)
            print(pawn3)
            print(pawn2)
            print(pawn1)
            choice = prompt_int()
            if choice == 1:
                print('beep beep')
        if choice == 17:
            animate_ferry_success()
        if choice == 18:
            animate_bridge_crossing()
        if choice == 19:
            play_pogs()
        if choice == 20:
            animate_graze()
        if choice == 21:
            montage()
        if choice == 22:
            weight = get_weight()
            print(f'{weight:.2f} lbs')
            choice = prompt_int()
            if choice == 1:
                print('beep beep')
        if choice == 23:
            original_text = f'''Your {wagon.year} {wagon.make} is a {wagon.color} {wagon.body_style} wagon with a {wagon.engine_type} engine and {wagon.transmission} transmission. It features {', '.join(wagon.interior_features)} and comes equipped with {', '.join(wagon.accessories)}. This unique wagon, with {wagon.mileage} miles on the odometer, is ready for post-apocalyptic adventures with its rugged accessories and distinctive style.'''
            original_text_2 = f'''Behold the {wagon.year} {wagon.make} - a {wagon.color} {wagon.body_style} wagon boasting a {wagon.engine_type} engine and {wagon.transmission} transmission. Inside, you'll find {', '.join(wagon.interior_features)} along with {', '.join(wagon.accessories)}. Clocking in at {wagon.mileage} miles, this distinctive vehicle is equipped for post-apocalyptic adventures with its rugged accessories and unique style.'''
            original_text_3 = f'''Step into the {wagon.year} {wagon.make}, a {wagon.color} {wagon.body_style} wagon featuring a {wagon.engine_type} engine and {wagon.transmission} transmission. Its interior includes {', '.join(wagon.interior_features)} and an array of {', '.join(wagon.accessories)}. With {wagon.mileage} miles under its belt, this rugged vehicle is primed for post-apocalyptic journeys with its distinctive accessories and style.'''
            wrapped_text = textwrap.fill(random.choice([original_text, original_text_2, original_text_3]), width=75)
            print(wrapped_text)
            choice = prompt_int()
            if choice == 1:
                print('beep beep')
        else:
            print('beep beep')


if __name__ == '__main__':
    run_game()
