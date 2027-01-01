from string import punctuation

# These constants will be generated during build
__variant__ = "ao"  # age-rating variant: nr | ao | twelve | sixteen

GAMES_DATA = {
    "2048": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "2048",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.2048",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_2048-1.1.3-py3-none-any.whl#sha256=095dd964ff2f6308b82fc5ef4403d8dee81ec4b4772a424ac79e4185af8c556e",
        "components": [
            {
                "name": "2048 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 14
    },
    "adventure": {
        "igdb_id": "12239",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/qzcqrjruhpuge5egkzgj.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Adventure",
        "igdb_name": "Adventure",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Adventure"
        ],
        "themes": [
            "Fantasy"
        ],
        "platforms": [
            "BBC Microcomputer System",
            "Acorn Electron"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 1983,
        "entry_point_module": "worlds.adventure",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_adventure-0.0.1-py3-none-any.whl#sha256=ec943c5c19092f757af113cebe7a3ee2c3faafd06f4368f9e960b4120c990b94",
        "components": [
            {
                "name": "Adventure Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 32
    },
    "against_the_storm": {
        "igdb_id": "147519",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coaazl.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3kre.png",
        "key_art_url": "",
        "game_name": "Against the Storm",
        "igdb_name": "Against the Storm",
        "age_rating": "12",
        "rating": [
            "Alcohol Reference",
            "Use of Tobacco",
            "Language",
            "Fantasy Violence",
            "Mild Blood"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Real Time Strategy (RTS)",
            "Simulator",
            "Strategy",
            "Indie"
        ],
        "themes": [
            "Fantasy"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Nintendo Switch"
        ],
        "storyline": "The rain is your ally and the greatest enemy. It cycles in three seasons requiring you to stay flexible and adapt to changing conditions. In Drizzle, the season of regrowth, natural resources replenish themselves, and it\u2019s time for construction and planting crops. The Clearance is the season of harvest, expansion, and preparations for the last, most unforgiving season of them all. A true test of your city\u2019s strength comes with the Storm when bolts of lightning tear the sky, nothing grows and resources are scarce.",
        "keywords": [
            "roguelite"
        ],
        "release_date": 2023,
        "entry_point_module": "worlds.against_the_storm",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_against_the_storm-1.2.1-py3-none-any.whl#sha256=78a592e4c948ef2d486ee02f7c0fab8bc432f5b9c27148d21d6260d37e157fc6",
        "disk_space_mb": 1
    },
    "ahit": {
        "igdb_id": "6705",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob1uc.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar75x.png",
        "key_art_url": "",
        "game_name": "A Hat in Time",
        "igdb_name": "A Hat in Time",
        "age_rating": "7",
        "rating": [
            "Blood",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "First person",
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "A Hat in Time is a colorful 3D platformer starring Hat Kid, a young alien girl journeying home aboard her spaceship. Her trip is derailed when a dispute with a passing planet's Mafia bursts open her ship's door, scattering her precious Time Pieces, the magical hourglasses that fuel her vessel, across the world below. Now stranded, Hat Kid must explore vibrant and varied lands to recover the lost Time Pieces one by one. Along the way she meets a cast of quirky characters and rivals, solving puzzles and leaping through obstacle-filled worlds in her quest to gather every last hourglass and finally continue her voyage.",
        "keywords": [
            "time travel",
            "spaceship",
            "female protagonist",
            "action-adventure",
            "cute",
            "snow",
            "wall jump",
            "3d platformer",
            "swimming",
            "crowdfunding"
        ],
        "release_date": 2017,
        "entry_point_module": "worlds.ahit",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_ahit-0.0.1-py3-none-any.whl#sha256=6469f66e636f7149eb5f5b37317896e67863070c3f4957b1165e6f87892a4189",
        "components": [
            {
                "name": "A Hat in Time Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 59
    },
    "albw": {
        "igdb_id": "2909",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3p0j.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ik2135senrlemf2iz0us.png",
        "key_art_url": "",
        "game_name": "A Link Between Worlds",
        "igdb_name": "The Legend of Zelda: A Link Between Worlds",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Historical",
            "Sandbox",
            "Open world"
        ],
        "platforms": [
            "Nintendo 3DS"
        ],
        "storyline": "After capturing Princess Zelda and escaping through a rift into the parallel world of Lorule, the evil sorcerer Yuga plan to use the power of the Seven Mages to resurrect the demon king Ganon. The young adventurer Link is called out to restore peace to the kingdom of Hyrule and is granted the ability to merge into walls after obtaining a magic bracelet from the eccentric merchant Ravio, which allows him to reach previously inaccessible areas and travel between the worlds of Hyrule and Lorule.",
        "keywords": [
            "medieval",
            "magic",
            "minigames",
            "2.5d",
            "archery",
            "action-adventure",
            "fairy",
            "bird",
            "princess",
            "snow",
            "sequel",
            "swimming",
            "sword & sorcery",
            "darkness",
            "digital distribution",
            "anthropomorphism",
            "polygonal 3d",
            "bow and arrow",
            "damsel in distress",
            "upgradeable weapons",
            "disorientation zone",
            "descendants of other characters",
            "save point",
            "side quests",
            "potion",
            "real-time combat",
            "self-referential humor",
            "rpg elements",
            "mercenary",
            "coming of age",
            "dimension travel",
            "androgyny",
            "fast traveling",
            "context sensitive",
            "living inventory",
            "bees"
        ],
        "release_date": 2013,
        "entry_point_module": "worlds.albw",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_albw-0.3.6-py3-none-any.whl#sha256=f2934138bd358d76df6dc72c33c6dcaa3031cded8e194826c17ebf0221371fd3",
        "components": [
            {
                "name": "A Link Between Worlds Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 8643
    },
    "alttp": {
        "igdb_id": "1026",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3vzn.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1t8c.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3p2x.png",
        "game_name": "A Link to the Past",
        "igdb_name": "The Legend of Zelda: A Link to the Past",
        "age_rating": "7",
        "rating": [
            "Mild Violence",
            "Mild Animated Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Satellaview",
            "Super Nintendo Entertainment System",
            "Wii",
            "Wii U",
            "New Nintendo 3DS",
            "Super Famicom"
        ],
        "storyline": "The wizard Agahnim has been abducting descendants of the seven sages, intent on using their power to obliterate the barrier leading to the Dark World. One of the descendants happens to be Princess Zelda, who informs Link of her plight. Armed with a trusty sword and shield, Link begins a journey that will take him through treacherous territory.",
        "keywords": [
            "ghosts",
            "magic",
            "mascot",
            "death",
            "maze",
            "archery",
            "action-adventure",
            "fairy",
            "backtracking",
            "undead",
            "campaign",
            "princess",
            "pixel art",
            "easter egg",
            "teleportation",
            "sequel",
            "giant insects",
            "silent protagonist",
            "swimming",
            "darkness",
            "explosion",
            "monkey",
            "nintendo power",
            "world map",
            "human",
            "shopping",
            "bow and arrow",
            "damsel in distress",
            "disorientation zone",
            "ice stage",
            "saving the world",
            "side quests",
            "potion",
            "grapple",
            "real-time combat",
            "secret area",
            "shielded enemies",
            "walking through walls",
            "liberation",
            "mercenary",
            "coming of age",
            "conveyor belt",
            "villain",
            "recurring boss",
            "been here before",
            "sleeping",
            "merchants",
            "multiple enemy boss fights",
            "dimension travel",
            "fetch quests",
            "kidnapping",
            "poisoning",
            "time paradox",
            "fast traveling",
            "context sensitive",
            "living inventory",
            "falling object",
            "status effects",
            "hidden room",
            "another world",
            "damage over time",
            "monomyth",
            "retroachievements",
            "bees"
        ],
        "release_date": 1991,
        "entry_point_module": "worlds.alttp",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_alttp-5.1.0-py3-none-any.whl#sha256=634655a9ceee4c7212defb6a7c68b6593cec7549acc584660539fae4a4f96f50",
        "components": [
            {
                "name": "LttP Adjuster",
                "type": "adjuster",
                "description": "Customize your ALttPR experience with sprites, color palettes, and more"
            }
        ],
        "disk_space_kb": 361
    },
    "alttpr": {
        "igdb_id": "1026",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3vzn.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1t8c.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3p2x.png",
        "game_name": "The Legend of Zelda: A Link to the Past",
        "igdb_name": "The Legend of Zelda: A Link to the Past",
        "age_rating": "7",
        "rating": [
            "Mild Violence",
            "Mild Animated Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Satellaview",
            "Super Nintendo Entertainment System",
            "Wii",
            "Wii U",
            "New Nintendo 3DS",
            "Super Famicom"
        ],
        "storyline": "The wizard Agahnim has been abducting descendants of the seven sages, intent on using their power to obliterate the barrier leading to the Dark World. One of the descendants happens to be Princess Zelda, who informs Link of her plight. Armed with a trusty sword and shield, Link begins a journey that will take him through treacherous territory.",
        "keywords": [
            "ghosts",
            "magic",
            "mascot",
            "death",
            "maze",
            "archery",
            "action-adventure",
            "fairy",
            "backtracking",
            "undead",
            "campaign",
            "princess",
            "pixel art",
            "easter egg",
            "teleportation",
            "sequel",
            "giant insects",
            "silent protagonist",
            "swimming",
            "darkness",
            "explosion",
            "monkey",
            "nintendo power",
            "world map",
            "human",
            "shopping",
            "bow and arrow",
            "damsel in distress",
            "disorientation zone",
            "ice stage",
            "saving the world",
            "side quests",
            "potion",
            "grapple",
            "real-time combat",
            "secret area",
            "shielded enemies",
            "walking through walls",
            "liberation",
            "mercenary",
            "coming of age",
            "conveyor belt",
            "villain",
            "recurring boss",
            "been here before",
            "sleeping",
            "merchants",
            "multiple enemy boss fights",
            "dimension travel",
            "fetch quests",
            "kidnapping",
            "poisoning",
            "time paradox",
            "fast traveling",
            "context sensitive",
            "living inventory",
            "falling object",
            "status effects",
            "hidden room",
            "another world",
            "damage over time",
            "monomyth",
            "retroachievements",
            "bees"
        ],
        "release_date": 1991,
        "entry_point_module": "worlds.alttpr",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-27/worlds_alttpr-1.8.2-py3-none-any.whl#sha256=aeeb637a605bec737354a5582cb12a8a784030d128cafec2cc819e44196c4799",
        "disk_space_kb": 1209
    },
    "am2r": {
        "igdb_id": "27238",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4oe6.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "AM2R",
        "igdb_name": "AM2R: Return of Samus",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "The game's plot is largely unchanged from Metroid II. It now features a Super Metroid-style introduction narrated by Samus Aran (narration above), about the nature of her mission on SR388. Over the course of the game, Samus's scanners automatically download Logbook entries similar to the Metroid Prime series that reveal additional lore about areas and bosses. She can uncover optional areas that include the landing sites of the G.F.S. Thoth and an Anhur-class patrol ship carrying the two ill-fated Galactic Federation teams sent to rescue the Galactic Federation Special Squadron sent previously. Metroid II did not feature the final resting places of these Federation teams, despite mentioning them in the manual. Samus also encounters surviving Federation Marines battling a Zeta Metroid that metamorphoses into an Omega Metroid before effortlessly killing them. It is not possible to save the marines. The mysterious earthquakes linked to the deaths of Metroids are insinuated to be caused by the Queen Metroid herself, as her cries can be heard during the last few in the game. The Logbook reveals that the cave system is located between two tectonic plates on SR388. The game ends with Samus killing off the remaining Metroids, the Queen, and discovering an infant Metroid she later calls the baby.\nAfter the credits, Samus speaks the famous introductory phrase from Super Metroid: \"The last Metroid is in captivity. The galaxy is at peace.\" In the best ending, Samus is seen in her Gunship calling the Space Science Academy about the baby, leading into Super Metroid.",
        "keywords": [
            "exploration",
            "metroidvania",
            "action-adventure",
            "side-scrolling"
        ],
        "release_date": 2016,
        "entry_point_module": "worlds.am2r",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-16/worlds_am2r-1.4.6-py3-none-any.whl#sha256=9eea796ec9c5d89695355ac032d49e55210ace476ecf1d1224f7db5da8f9597a",
        "components": [
            {
                "name": "AM2R Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 37
    },
    "animal_well": {
        "igdb_id": "191435",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4hdh.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar67fm.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar6hqf.png",
        "game_name": "ANIMAL WELL",
        "igdb_name": "Animal Well",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Puzzle",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Horror",
            "Survival",
            "Mystery"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Nintendo Switch"
        ],
        "storyline": "It is dark. It is lonely. You don't belong in this world. It's not that it\u2019s a hostile world... it's just... not yours. As you uncover its secrets, the world grows on you. It takes on a feel of familiarity, yet you know that you've only probed the surface. The more you discover, the more you realize how much more there is to discover. Secrets leading to more secrets. You recall the feeling of zooming closer and closer in on a very high-resolution photo. As you hone your focus, the world betrays its secrets.",
        "keywords": [
            "exploration",
            "retro",
            "2d",
            "metroidvania",
            "cute",
            "atmospheric",
            "pixel art",
            "relaxing",
            "controller support"
        ],
        "release_date": 2024,
        "entry_point_module": "worlds.animal_well",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_animal_well-0.5.7-py3-none-any.whl#sha256=4fb4f131cd7028817e888d492b4743651df9b56be30ddae1a532a70980c95a0b",
        "components": [
            {
                "name": "ANIMAL WELL Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 84
    },
    "apeescape": {
        "igdb_id": "3762",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2gzc.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3scq.png",
        "game_name": "Ape Escape",
        "igdb_name": "Ape Escape",
        "age_rating": "E",
        "rating": [
            "Mild Animated Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "PlayStation 3",
            "PlayStation",
            "PlayStation Portable"
        ],
        "storyline": "The doctors trustfull test apes have escaped and it's up to you to get out there and retrieve all of them.",
        "keywords": [
            "anime",
            "dinosaurs",
            "time travel",
            "collecting",
            "minigames",
            "multiple endings",
            "amnesia",
            "easter egg",
            "digital distribution",
            "anthropomorphism",
            "monkey",
            "voice acting",
            "human",
            "polygonal 3d",
            "moving platforms",
            "time trials"
        ],
        "release_date": 1999,
        "entry_point_module": "worlds.apeescape",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_apeescape-0.9.10-py3-none-any.whl#sha256=5db3fbf20fc4fed1afc95a347cda3c2e4cd307c46a08b4308508586710a8338d",
        "disk_space_kb": 151
    },
    "apgo": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Archipela-Go!",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.apgo",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_apgo-0.7.0-py3-none-any.whl#sha256=97055a66288861448797a4006a618ccad1324b843ffc36fe3127482ec614fcce",
        "disk_space_mb": 1
    },
    "apquest": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "APQuest",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.apquest",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-04/worlds_apquest-2.0.0-py3-none-any.whl#sha256=92da0af4c5b6dafb6898b5f013108025fd79421d9cd6a01802cf54805d703c7f",
        "components": [
            {
                "name": "APQuest Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 5162
    },
    "aquaria": {
        "igdb_id": "7406",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1r7r.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Aquaria",
        "igdb_name": "Aquaria",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Fantasy",
            "Drama"
        ],
        "platforms": [
            "Linux",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac"
        ],
        "storyline": "The world of Aquaria hides the secrets of creation within its depths. The currents that buffet the many diverse plants and animals that live there also carry with them stories of long lost civilizations; of love and war, change and loss.\n\nFrom lush, green kelp forests to dark caves, exploring will be no easy task. But the splendor of the undersea world awaits Naija... and you.\n\nOpen Waters\nCRYSTALLINE BLUE\n\nThe glassy waters of the open sea let you peer far into the distance, and fish and other creatures play beneath the wide canopies of giant, undersea mushrooms.\n\nHere, ruins serve as a clue to Aquaria's long past. Will they lead Naija to the truth?\n\nThe Kelp Forest\nTHE NATURAL WORLD\n\nThe kelp forest teems with life. As light from above pours across the multitudes of strange plants and animals that live here, one cannot help but marvel at the dynamic landscape.\n\nBut beware, its beauty belies the inherent danger inside. Careful not to lose your way.\n\nThe Abyss\nDARKNESS\n\nAs you swim deeper, to where sight cannot reach, the Abyss begins to swallow you whole. The deeper waters of Aquaria have spawned legends of frightening monstrosities that lurk where few things can survive. Are they true?\n\nBeyond\n???\n\nWhat lies beyond? Are there areas deeper than the Abyss? Or as we swim ever upward, can we find the source of the light?\n\nOnly those with great fortitude will come to know and understand the mysteries of Aquaria.",
        "keywords": [
            "exploration",
            "magic",
            "metroidvania",
            "action-adventure",
            "amnesia",
            "swimming",
            "darkness",
            "alternate costumes",
            "world map",
            "save point",
            "underwater gameplay",
            "shape-shifting",
            "plot twist"
        ],
        "release_date": 2007,
        "entry_point_module": "worlds.aquaria",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-04/worlds_aquaria-1.5.2-py3-none-any.whl#sha256=d24fc3b10696c45341ea1698f7f1ef7fd305a78047b10663569f7f6252ff5772",
        "disk_space_kb": 97
    },
    "archipelaballs": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Archipelaballs",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.archipelaballs",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_archipelaballs-1.1.0-py3-none-any.whl#sha256=e99113f16b8e5952e91e6725ff46b8548a9d056031ed184c7b0a8dbd7e5d3e89",
        "disk_space_kb": 5
    },
    "archipidle": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "ArchipIDLE",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.archipidle",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_archipidle-0.0.1-py3-none-any.whl#sha256=3d8c8939423cf17cf6ed7be7b7b605efdb18ea98b46add58e68ec2c6bb8c267b",
        "disk_space_kb": 9
    },
    "aus": {
        "igdb_id": "72926",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cobzck.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "An Untitled Story",
        "igdb_name": "An Untitled Story",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "You are an egg. Leap out of your nest and begin exploring the world, collecting hearts to increase your life and upgrades that can help you jump higher or give you other abilities.",
        "keywords": [
            "ghosts",
            "minigames",
            "metroidvania",
            "action-adventure",
            "bird"
        ],
        "release_date": 2007,
        "entry_point_module": "worlds.aus",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_aus-0.0.1-py3-none-any.whl#sha256=e8b37a4f5a7b41cd31d47299d148be4e42b0c1ef88986edf0c9c48c7c2f3812f",
        "disk_space_kb": 19
    },
    "balatro": {
        "igdb_id": "251833",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co9f4g.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar4m0g.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar4m0c.png",
        "game_name": "Balatro",
        "igdb_name": "Balatro",
        "age_rating": "12",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Strategy",
            "Turn-based strategy (TBS)",
            "Indie",
            "Card & Board Game"
        ],
        "themes": [],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "Nintendo Switch 2",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "roguelike"
        ],
        "release_date": 2024,
        "entry_point_module": "worlds.balatro",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_balatro-0.0.1-py3-none-any.whl#sha256=bf1c87aa7f129b39b5eb77ad2cc2b0433b864a3b9c63de877ea91988bec7b67b",
        "disk_space_kb": 19
    },
    "banjo_tooie": {
        "igdb_id": "3418",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co6c1w.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar7us.png",
        "key_art_url": "",
        "game_name": "Banjo-Tooie",
        "igdb_name": "Banjo-Tooie",
        "age_rating": "3",
        "rating": [
            "Crude Humor",
            "Animated Violence",
            "Comic Mischief",
            "Cartoon Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Quiz/Trivia",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Comedy"
        ],
        "platforms": [
            "Nintendo 64"
        ],
        "storyline": "On a dark and stormy night, two years after Gruntilda's defeat, Klungo continues his ongoing two-year effort to free the witch from beneath the boulder that crushed her following the final battle with Banjo & Kazooie in the previous game. Meanwhile, Banjo, Kazooie, Bottles, and Mumbo Jumbo are playing poker together at Banjo's house, with Kazooie constantly cheating, such as claiming Grunty's return so that she could steal some poker chips.\n\nSuddenly, Spiral Mountain experiences tremors like that of an earthquake, which disrupts Banjo and friends' game. The tremors were caused by a massive digging machine called the Hag 1, piloted by Grunty's sisters, Mingella and Blobbelda, who have come to rescue their sister. After the quake, Banjo says someone should go investigate. Kazooie claims to be too scared, so Mumbo bravely decides to go. Kazooie then reveals she was faking so she can steal some of his chips.\n\nWhen the witches arrive, Klungo expresses his grief of failing to save his mistress, but her sisters assure they got it covered. They use a spell to destroy the boulder trapping Grunty and reviving her from the dead, but as she climbs out, they realize she has withered away to nothing but an animate skeleton with robes. Grunty is not pleased about being a walking corpse, but Mingella and Blobbelda reassures their sister that they have a plan to restore her body, and she must come with them back to their castle. Having witnessed Grunty's escape from the boulder, Mumbo bolts back to the house, but is seen by the witches.\n\nThe skeletal Grunty runs after him, firing spells rapidly. Upon reaching the house, Mumbo rushes inside to warn Banjo, Kazooie and Bottles. Grunty then starts charging a powerful spell to destroy them all. Banjo & Kazooie see Gruntilda, and leave at once with Mumbo, but Bottles, believing it to be another trick, stays put and ends up getting obliterated along with the house. The witch sisters then leave Spiral Mountain in the Hag 1, heading for their castle, leaving behind some minions to destroy the area as well as Klungo.\n\nThe next morning, Banjo, Kazooie and Mumbo observe the damaged state of Spiral Mountain and their house. They witness Bottles crawling out of the ruins, dying and becoming a ghost. Mumbo is outraged by this turn of events and swears revenge. He tells Banjo and Kazooie to go after the witch before leaving behind the duo. Kazooie is excited to have another chance to beat Grunty again, but Banjo worries that this new adventure will not be as easy as the last one.",
        "keywords": [
            "aliens",
            "dinosaurs",
            "animals",
            "collecting",
            "flight",
            "action-adventure",
            "witches",
            "bird",
            "backtracking",
            "achievements",
            "easter egg",
            "sequel",
            "talking animals",
            "swimming",
            "digital distribution",
            "anthropomorphism",
            "breaking the fourth wall",
            "cameo appearance",
            "ice stage",
            "underwater gameplay",
            "rpg elements",
            "villain",
            "recurring boss",
            "shape-shifting",
            "temporary invincibility",
            "gliding",
            "lgbtq+",
            "retroachievements"
        ],
        "release_date": 2000,
        "entry_point_module": "worlds.banjo_tooie",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_banjo_tooie-4.13.3-py3-none-any.whl#sha256=16d7d102e6edaac8cf69477ea27289e4ff985496593245cbc0c5aacbe9fd7a7b",
        "components": [
            {
                "name": "Banjo-Tooie Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 299
    },
    "bfbb": {
        "igdb_id": "2765",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3iyp.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Battle for Bikini Bottom",
        "igdb_name": "SpongeBob SquarePants: Battle for Bikini Bottom",
        "age_rating": "3",
        "rating": [
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "Xbox",
            "Nintendo GameCube",
            "PlayStation 2"
        ],
        "storyline": "The game revolves around the theme of robots invading Bikini Bottom, SpongeBob's hometown. The robots were created by Plankton, the evil genius owner of the Chum Bucket, who has built a new machine called the Duplicatotron 3000 to produce an army ofjeremih to take over the world using these robots, but only after he creates them does he realizes that the switch on the Duplicatotron has accidentally been switched to \"Don't Obey\" and the robots quickly kick him out of the Chum Bucket before taking over it.\n\nSpongeBob and Patrick were playing with toy robots and wish they would with real robots. Patrick uses his \"magic wishing shell\" to make their wish come true, hoping they will show up tomorrow. SpongeBob wakes up to find that his house has been trashed after thinking he wants to play with a robot. He wanders through the house for a while and receives a fax from Mr. Krabs, stating that he would give SpongeBob a golden spatula for every certain amount of shiny objects he collects for him. Outside, SpongeBob finds a disappointed Plankton, who weaves a tale of lies to the hero, claiming that the robots showed up out of nowhere and kicked him out. Fooled by the diminutive villain, SpongeBob embarks on a perilous quest to find golden spatulas, get rid of the robots, trading shiny objects to Mr. Krabs for golden spatulas, searching for Patrick's stolen socks (that had been taken by the robots) who will give him golden spatulas if he brings back ten socks, and getting Plankton back into the Chum Bucket, including bungee jumping, bubble blowing, learning new bubble moves from Bubble Buddy, and traveling through dreams amongst others.",
        "keywords": [
            "robots",
            "kid friendly",
            "talking animals",
            "3d platformer",
            "anthropomorphism",
            "voice acting",
            "bink video",
            "moving platforms"
        ],
        "release_date": 2003,
        "entry_point_module": "worlds.bfbb",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_bfbb-1.2.5-py3-none-any.whl#sha256=3ac7649666bb2793b2e581ce3f7a363b1b64486eaafa2a5e370511d3d5c7b064",
        "components": [
            {
                "name": "Battle for Bikini Bottom Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 24
    },
    "bksim": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "BKSimulator",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.bksim",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_bksim-1.0.2-py3-none-any.whl#sha256=f5c3d15a31a5435b627a5639c011578fe0800a6981ba2a195bbacd012aef88ea",
        "disk_space_mb": 1
    },
    "blasphemous": {
        "igdb_id": "26820",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob0xj.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar68m4.png",
        "key_art_url": "",
        "game_name": "Blasphemous",
        "igdb_name": "Blasphemous",
        "age_rating": "16",
        "rating": [
            "Blood and Gore",
            "Violence",
            "Nudity"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Hack and slash/Beat 'em up",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Horror"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "A foul curse has fallen upon the land of Cvstodia and all its inhabitants - it is simply known as The Miracle.\n\nPlay as The Penitent One - a sole survivor of the massacre of the \u2018Silent Sorrow\u2019. Trapped in an endless cycle of death and rebirth, it\u2019s down to you to free the world from this terrible fate and reach the origin of your anguish.",
        "keywords": [
            "retro",
            "bloody",
            "2d",
            "metroidvania",
            "difficult",
            "side-scrolling",
            "achievements",
            "pixel art",
            "nudity",
            "silent protagonist",
            "great soundtrack",
            "moving platforms",
            "soulslike",
            "you can pet the dog",
            "interconnected-world"
        ],
        "release_date": 2019,
        "entry_point_module": "worlds.blasphemous",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_blasphemous-0.0.1-py3-none-any.whl#sha256=d78d13db0894e6a885e0e0ef7fbc799298d91e92f2d4b274922ea003a27a25fa",
        "disk_space_kb": 78
    },
    "bomb_rush_cyberfunk": {
        "igdb_id": "135940",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co6ya8.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arzj0.png",
        "key_art_url": "",
        "game_name": "Bomb Rush Cyberfunk",
        "igdb_name": "Bomb Rush Cyberfunk",
        "age_rating": "12",
        "rating": [
            "Language",
            "Violence",
            "Suggestive Themes",
            "Blood"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Sport",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Start your own cypher and dance, paint, trick, face off with the cops and stake your claim to the extrusions and cavities of a sprawling metropolis in an alternate future set to the musical brainwaves of Hideki Naganuma.",
        "keywords": [
            "3d platformer",
            "great soundtrack"
        ],
        "release_date": 2023,
        "entry_point_module": "worlds.bomb_rush_cyberfunk",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_bomb_rush_cyberfunk-1.0.6-py3-none-any.whl#sha256=e855b61e1b10b406719411c6cff7f1e234dbc862f3df3307e9038959a5c91f85",
        "disk_space_mb": 1
    },
    "brotato": {
        "igdb_id": "199116",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coaauv.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1m88.png",
        "key_art_url": "",
        "game_name": "Brotato",
        "igdb_name": "Brotato",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence",
            "Mild Blood"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Shooter",
            "Role-playing (RPG)",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Survival"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "Nintendo Switch 2",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "A spaceship from Potato World crashes onto an alien planet. The sole survivor: Brotato, the only potato capable of handling 6 weapons at the same time. Waiting to be rescued by his mates, Brotato must survive in this hostile environment.",
        "keywords": [
            "roguelite"
        ],
        "release_date": 2023,
        "entry_point_module": "worlds.brotato",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_brotato-0.18.2-py3-none-any.whl#sha256=760c5be59a40f2f2eca71b22bac0d97d3660b81828a51cd29a9ae958d7e11e1e",
        "disk_space_kb": 52
    },
    "build_a_jetpack": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Build a Jetpack",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.build_a_jetpack",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_build_a_jetpack-0.4.0-py3-none-any.whl#sha256=45ef215e737d899e244e02968834a2ac0ec095e0d19ca431a3b95eefcf322262",
        "disk_space_kb": 12
    },
    "bumpstik": {
        "igdb_id": "271950",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob2f4.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Bumper Stickers",
        "igdb_name": "Bumper Stickers Archipelago Edition",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Puzzle"
        ],
        "themes": [],
        "platforms": [
            "Web browser",
            "Linux",
            "PC (Microsoft Windows)"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2023,
        "entry_point_module": "worlds.bumpstik",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_bumpstik-1.0.0-py3-none-any.whl#sha256=a5b268e6286491b2ada941085c9a587a2ab6085c538dbf89b7a107bad1e3b596",
        "disk_space_mb": 1
    },
    "candybox2": {
        "igdb_id": "62779",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3tqk.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Candy Box 2",
        "igdb_name": "Candy Box 2",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Text"
        ],
        "genres": [
            "Puzzle",
            "Role-playing (RPG)"
        ],
        "themes": [
            "Historical",
            "Comedy"
        ],
        "platforms": [
            "Web browser"
        ],
        "storyline": "",
        "keywords": [
            "medieval",
            "magic",
            "management",
            "merchants"
        ],
        "release_date": 2013,
        "entry_point_module": "worlds.candybox2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_candybox2-1.20261216.1-py3-none-any.whl#sha256=19f2478645e0529b544eac728a3671108184181c84a0ef413afa549a3517da30",
        "disk_space_kb": 50
    },
    "cat_quest": {
        "igdb_id": "36597",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1qlq.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arab6.png",
        "key_art_url": "",
        "game_name": "Cat Quest",
        "igdb_name": "Cat Quest",
        "age_rating": "3",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2017,
        "entry_point_module": "worlds.cat_quest",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_cat_quest-0.3.0-py3-none-any.whl#sha256=5827dcbf63f5830b610707c76dd733dcd7b05ece756211a240cc2693a6ad51a8",
        "disk_space_mb": 1
    },
    "cccharles": {
        "igdb_id": "173432",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co62bw.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1fol.png",
        "key_art_url": "",
        "game_name": "Choo-Choo Charles",
        "igdb_name": "Choo-Choo Charles",
        "age_rating": "16",
        "rating": [
            "Violence",
            "Blood"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Horror",
            "Survival",
            "Open world"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "In Choo-Choo Charles you're given the task of eradicating a monster known by the locals as \"Charles\". Nobody knows where he came from, but they know why; to eat the flesh of puny humans. You have a small yellow train, with a map, mounted machine gun, and an exquisite collection of bobble-heads on the dashboard. You'll use this train to get from place to place, while you complete missions for the townspeople, or loot scraps from around the island. Over time you\u2019ll use your scraps to upgrade your train\u2019s speed, armor, and damage. You\u2019ll grow your arsenal, and (hopefully) become an unstoppable force, ready to take on the great and mighty Charles.",
        "keywords": [
            "forest"
        ],
        "release_date": 2022,
        "entry_point_module": "worlds.cccharles",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_cccharles-0.0.1-py3-none-any.whl#sha256=a5b8f56d2f60d66aac089aeea3b8ccb102e6a134929bf1090945cf67d1e27726",
        "disk_space_kb": 38
    },
    "celeste": {
        "igdb_id": "26226",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob9dh.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar6ga3.png",
        "game_name": "Celeste",
        "igdb_name": "Celeste",
        "age_rating": "7",
        "rating": [
            "Alcohol Reference",
            "Fantasy Violence",
            "Mild Language"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Google Stadia",
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Set on a fictional version of Mount Celeste, it follows a young woman named Madeline who attempts to climb the mountain, and must face her inner demons in her quest to reach the summit.",
        "keywords": [
            "exploration",
            "retro",
            "2d",
            "difficult",
            "female protagonist",
            "side-scrolling",
            "cute",
            "atmospheric",
            "pixel art",
            "snow",
            "story rich",
            "great soundtrack",
            "digital distribution",
            "lgbtq+"
        ],
        "release_date": 2018,
        "entry_point_module": "worlds.celeste",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_celeste-0.0.1-py3-none-any.whl#sha256=147619cde9ef563b2bb6fa94e53026ff569a03f33db9b628c1c2724764db16d4",
        "disk_space_kb": 45
    },
    "chainedechoes": {
        "igdb_id": "117271",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co544u.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar54tp.png",
        "game_name": "Chained Echoes",
        "igdb_name": "Chained Echoes",
        "age_rating": "16",
        "rating": [
            "Strong Language",
            "Suggestive Themes",
            "Sexual Themes"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Strategy",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Follow a group of heroes as they explore a land filled to the brim with charming characters, fantastic landscapes and vicious foes. Can you bring peace to a continent where war has been waged for generations and betrayal lurks around every corner?",
        "keywords": [
            "jrpg"
        ],
        "release_date": 2022,
        "entry_point_module": "worlds.chainedechoes",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_chainedechoes-0.0.1-py3-none-any.whl#sha256=6aac4781fe6b736a3993abde615d7fc482243eb893e781adb67dd27bc67c9cde",
        "disk_space_kb": 25
    },
    "chatipelago": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Chatipelago",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.chatipelago",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_chatipelago-0.0.1-py3-none-any.whl#sha256=ba9c323cf896e45f24727d2d80619eb114ed398c04f9dc02781431fb799372e0",
        "disk_space_kb": 9
    },
    "checksfinder": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "ChecksFinder",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.checksfinder",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_checksfinder-0.0.1-py3-none-any.whl#sha256=db2fd07b9e08f5320282ec267169830fbb4105fa5cfa22b919e87759af8cefc0",
        "components": [
            {
                "name": "ChecksFinder Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 9
    },
    "civ_6": {
        "igdb_id": "293",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1rjp.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar6uy.png",
        "key_art_url": "",
        "game_name": "Civilization VI",
        "igdb_name": "Sid Meier's Civilization IV",
        "age_rating": "12",
        "rating": [
            "Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Simulator",
            "Strategy",
            "Turn-based strategy (TBS)"
        ],
        "themes": [
            "Fantasy",
            "Historical",
            "Educational",
            "4X (explore, expand, exploit, and exterminate)"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "",
        "keywords": [
            "turn-based",
            "spaceship",
            "management",
            "multiple endings",
            "sequel",
            "digital distribution",
            "voice acting",
            "bink video",
            "loot gathering",
            "royalty",
            "ambient music"
        ],
        "release_date": 2005,
        "entry_point_module": "worlds.civ_6",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-04/worlds_civ_6-0.0.1-py3-none-any.whl#sha256=b5f73f8d900f52c1512d48f24c0ac007cbe64b5c39045f841c6458b145c033b8",
        "components": [
            {
                "name": "Civ6 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 51
    },
    "clique": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Clique",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.clique",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_clique-0.0.1-py3-none-any.whl#sha256=dd0f0bcad1dc15c0023e763469dce251a723e96d8893d696f3e5bd8dd367c007",
        "disk_space_kb": 7
    },
    "crosscode": {
        "igdb_id": "35282",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co28wy.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar6ghz.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar532q.png",
        "game_name": "CrossCode",
        "igdb_name": "CrossCode",
        "age_rating": "12",
        "rating": [
            "Fantasy Violence",
            "Language"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Shooter",
            "Puzzle",
            "Role-playing (RPG)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "A girl named Lea awakens aboard a cargo ship with no memory of her past. A man called Sergey Asimov tells her that the key to recovering her lost memories is to play CrossWorlds, a sprawling massively multiplayer online game. Almost as soon as she enters, Lea is set upon by a mysterious figure known as the Blue Avatar and is forced to flee deeper into the game's world. There she befriends a fellow player named Emilie, and together the two set out to explore CrossWorlds, eventually joining a guild called the First Scholars. As Lea ventures through the vast virtual realm and pieces together fragments of who she once was, she is drawn toward the unsettling secrets hidden behind both the game and her own forgotten identity.",
        "keywords": [
            "action-adventure",
            "pixel art",
            "crowdfunding",
            "digital distribution",
            "a.i. companion"
        ],
        "release_date": 2018,
        "entry_point_module": "worlds.crosscode",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_crosscode-0.10.3-py3-none-any.whl#sha256=88bec51293a4751bdf86382b64edbc5329a093bfcdb7319082213073fd51e613",
        "disk_space_kb": 163
    },
    "crystal_project": {
        "igdb_id": "181444",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co48fv.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar19k5.png",
        "key_art_url": "",
        "game_name": "Crystal Project",
        "igdb_name": "Crystal Project",
        "age_rating": "7",
        "rating": [
            "Mild Blood",
            "Partial Nudity",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Strategy",
            "Turn-based strategy (TBS)",
            "Tactical",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Fantasy",
            "Mystery"
        ],
        "platforms": [
            "Linux",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Mac",
            "Nintendo Switch"
        ],
        "storyline": "Explore the world, find Crystals, and fulfill the prophecy to bring balance to the land of Sequoia.\n\n...Or maybe you'd rather spend your time collecting neat equipment and artifacts? Or tame strange creatures and fill out all the entries in your archive? Or perhaps you'd rather hunt down every monster and conquer the world's toughest bosses. Or maybe you'd rather travel to the farthest reaches of the land and uncover the world's greatest mysteries.\n\nThe choice is yours, as it should be! Or is it? They say that those who stray out of line will be punished, killed, or worse. Maybe it's for your own good that you stick to collecting Crystals, just like everyone else. But where would the adventure be in that?",
        "keywords": [
            "3d",
            "metroidvania",
            "jrpg",
            "atmospheric"
        ],
        "release_date": 2022,
        "entry_point_module": "worlds.crystal_project",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_crystal_project-0.19.0-py3-none-any.whl#sha256=0d1fbb3d08ac6991a279b35a557c557c569202b05e19709f55d42eb204bf798b",
        "disk_space_kb": 155
    },
    "ctjot": {
        "igdb_id": "20398",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cobzr6.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Chrono Trigger Jets of Time",
        "igdb_name": "Chrono Trigger",
        "age_rating": "12",
        "rating": [
            "Animated Blood",
            "Mild Fantasy Violence",
            "Suggestive Themes",
            "Use of Alcohol"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Science fiction"
        ],
        "platforms": [
            "Nintendo DS"
        ],
        "storyline": "",
        "keywords": [
            "time travel",
            "magic"
        ],
        "release_date": 2008,
        "entry_point_module": "worlds.ctjot",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_ctjot-0.0.1-py3-none-any.whl#sha256=4fb8d341d84e470b500eec7cf9a2c346c94053872eb0c9854f797defa0e781f3",
        "disk_space_kb": 27
    },
    "cuphead": {
        "igdb_id": "9061",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co62ao.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar60f9.png",
        "game_name": "Cuphead",
        "igdb_name": "Cuphead",
        "age_rating": "7",
        "rating": [
            "Use of Alcohol and Tobacco",
            "Mild Language",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Adventure",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Comedy"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "pirates",
            "ghosts",
            "retro",
            "magic",
            "2d",
            "robots",
            "run and gun",
            "side-scrolling",
            "bird",
            "achievements",
            "multiple endings",
            "explosion",
            "digital distribution",
            "anthropomorphism",
            "voice acting",
            "cat",
            "shopping",
            "bow and arrow",
            "violent plants",
            "conveyor belt",
            "auto-scrolling levels",
            "temporary invincibility",
            "multiple enemy boss fights",
            "boss assistance"
        ],
        "release_date": 2017,
        "entry_point_module": "worlds.cuphead",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_cuphead-0.2.20021210-py3-none-any.whl#sha256=3bd149bf64889cd6bc74e07a2b98915869d860b3ad18eccc2058c0424071f509",
        "disk_space_kb": 113
    },
    "cv64": {
        "igdb_id": "1130",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5geb.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Castlevania 64",
        "igdb_name": "Castlevania",
        "age_rating": "12",
        "rating": [
            "Animated Blood",
            "Animated Violence"
        ],
        "player_perspectives": [
            "First person",
            "Third person"
        ],
        "genres": [
            "Platform",
            "Puzzle",
            "Hack and slash/Beat 'em up",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Horror"
        ],
        "platforms": [
            "Nintendo 64"
        ],
        "storyline": "Castlevania games debut on the N64 this is the first Castlevania game in 3D. However, the goal of the game remains the same: defeat Dracula and his monsters. The player can choose to be Reinhardt Schneider with traditional whip or Carrie Fernandez who uses magic. A new feature is the presence of an in-game clock that switches time from day to night.",
        "keywords": [
            "ghosts",
            "exploration",
            "bloody",
            "magic",
            "summoning support",
            "death",
            "horse",
            "maze",
            "female protagonist",
            "action-adventure",
            "witches",
            "multiple protagonists",
            "backtracking",
            "multiple endings",
            "undead",
            "traps",
            "dog",
            "teleportation",
            "bats",
            "day/night cycle",
            "explosion",
            "anthropomorphism",
            "alternate costumes",
            "voice acting",
            "human",
            "polygonal 3d",
            "shopping",
            "upgradeable weapons",
            "loot gathering",
            "skeletons",
            "descendants of other characters",
            "save point",
            "ice stage",
            "falling damage",
            "unstable platforms",
            "melee",
            "real-time combat",
            "instant kill",
            "difficulty level",
            "moving platforms",
            "plot twist",
            "ambient music",
            "poisoning",
            "time paradox",
            "retroachievements"
        ],
        "release_date": 1999,
        "entry_point_module": "worlds.cv64",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_cv64-0.0.1-py3-none-any.whl#sha256=6c79405c96b2224deecae0b71e132318cf8ee0a981370ec0e9c85f918a098755",
        "disk_space_kb": 123
    },
    "cv_dos": {
        "igdb_id": "1136",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob9z0.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar6pb6.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3nqf.png",
        "game_name": "Castlevania: Dawn of Sorrow",
        "igdb_name": "Castlevania: Dawn of Sorrow",
        "age_rating": "12",
        "rating": [
            "Fantasy Violence",
            "Blood and Gore"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Horror"
        ],
        "platforms": [
            "Nintendo DS"
        ],
        "storyline": "",
        "keywords": [
            "ghosts",
            "monsters",
            "bloody",
            "gravity",
            "magic",
            "collecting",
            "metroidvania",
            "summoning support",
            "death",
            "horse",
            "female protagonist",
            "side-scrolling",
            "witches",
            "multiple protagonists",
            "bird",
            "backtracking",
            "multiple endings",
            "undead",
            "traps",
            "snow",
            "wolf",
            "easter egg",
            "dog",
            "nudity",
            "teleportation",
            "sequel",
            "bats",
            "explosion",
            "leveling up",
            "world map",
            "cat",
            "shopping",
            "bow and arrow",
            "descendants of other characters",
            "save point",
            "potion",
            "melee",
            "secret area",
            "difficulty level",
            "rpg elements",
            "violent plants",
            "moving platforms",
            "punctuation mark above head",
            "sequence breaking",
            "villain",
            "tentacles",
            "merchants",
            "completion percentage",
            "fast traveling",
            "status effects"
        ],
        "release_date": 2005,
        "entry_point_module": "worlds.cv_dos",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_cv_dos-3.1.1-py3-none-any.whl#sha256=a07d79886bafbdd87a562c1ebcec91d2e53b45e7e4863c6495bd17194566ee1a",
        "disk_space_kb": 106
    },
    "cvcotm": {
        "igdb_id": "1132",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cobcr5.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1vgn.png",
        "key_art_url": "",
        "game_name": "Castlevania - Circle of the Moon",
        "igdb_name": "Castlevania: Circle of the Moon",
        "age_rating": "12",
        "rating": [
            "Mild Violence",
            "Animated Blood"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Horror"
        ],
        "platforms": [
            "Wii U",
            "Game Boy Advance"
        ],
        "storyline": "Taking place in 1830, Circle of the Moon is set in one of the fictional universes of the Castlevania series. The premise of the original series is the eternal conflict between the vampire hunters of the Belmont clan and the immortal vampire Dracula. Circle of the Moon's protagonist, however, is Nathan Graves, whose parents died a decade ago to banish Dracula. Morris Baldwin, who helped in Dracula's banishment, trained him to defeat Dracula and the monsters; Morris ultimately chose him as his successor and gave him the \"Hunter Whip\", to the displeasure of Hugh, Morris' son who trained alongside him.\n\nAt an old castle, Camilla, a minion of Dracula, revives him, only to be interrupted by the arrival of Morris, Nathan, and Hugh. Before they are able to banish him again, Dracula destroys the floor under Nathan and Hugh, causing them to plummet down a long tunnel. Surviving the fall and wishing to find his father, Hugh leaves Nathan behind. Nathan proceeds to search the castle for his mentor. Along the way, he learns that at the next full moon, Morris' soul will be used to return Dracula to full power. He also periodically encounters Hugh, who becomes more hostile as the game progresses. Eventually, Nathan encounters Camilla, who hints that she and Dracula are responsible for the changes in his personality. Nathan vanquishes Camilla in her true form and meets up with Hugh once more. Upon seeing him, Hugh immediately attacks him with the goal of proving himself to his father through Nathan's defeat; Nathan, however, realizes that Dracula is controlling Hugh. Nathan defeats him, and Dracula's control over Hugh breaks. Confessing that he doubted his self-worth when Nathan was chosen as successor, Hugh tasks him with Morris' rescue.\n\nArriving at the ceremonial room, Nathan confronts Dracula, who confirms that he had tampered with Hugh's soul to cause the changes in his personality. They begin to fight and halfway through, Dracula teleports away to gain his full power. Hugh then frees his father and tasks Nathan with Dracula's banishment. Nathan continues the battle and defeats Dracula; escaping the collapsing castle, he reunites with Morris and Hugh. Nathan is declared a master vampire hunter by Morris. Hugh vows to retrain under Morris due to his failure.",
        "keywords": [
            "gravity",
            "magic",
            "metroidvania",
            "death",
            "horse",
            "action-adventure",
            "backtracking",
            "wolf",
            "wall jump",
            "bats",
            "leveling up",
            "skeletons",
            "save point",
            "unstable platforms",
            "melee",
            "moving platforms",
            "villain"
        ],
        "release_date": 2001,
        "entry_point_module": "worlds.cvcotm",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_cvcotm-0.0.1-py3-none-any.whl#sha256=40a76e1269ef0170b19479b4c0e855aae05e5d63a6efd6515e39c1a739e8bc60",
        "disk_space_kb": 82
    },
    "dark_souls_2": {
        "igdb_id": "2368",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cobysr.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/rhcizq2gzlkfyhjowlcb.png",
        "key_art_url": "",
        "game_name": "Dark Souls II",
        "igdb_name": "Dark Souls II",
        "age_rating": "16",
        "rating": [
            "Blood and Gore",
            "Partial Nudity",
            "Violence",
            "Mild Language"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "PlayStation 3",
            "PC (Microsoft Windows)",
            "Xbox 360"
        ],
        "storyline": "The kingdom of Drangleic, once prosperous under King Vendrick, has crumbled over the ages. War between humans and giants, the king's unexplained disappearance, and the spreading Undead Curse have reduced the land to ruin. The player takes the role of an undead traveler who arrives in Drangleic seeking a cure for their affliction, drawn by the faint hope that something in this decaying kingdom might reverse the curse that condemns them to an endless cycle of death and hollowing.",
        "keywords": [
            "medieval",
            "magic",
            "3d",
            "metroidvania",
            "death",
            "action-adventure",
            "achievements",
            "undead",
            "traps",
            "sequel",
            "sword & sorcery",
            "spider",
            "customizable characters",
            "leveling up",
            "human",
            "bow and arrow",
            "upgradeable weapons",
            "checkpoints",
            "saving the world",
            "side quests",
            "melee",
            "real-time combat",
            "rpg elements",
            "mercenary",
            "multiple enemy boss fights",
            "boss assistance",
            "fire manipulation",
            "status effects",
            "hidden room",
            "soulslike",
            "interconnected-world"
        ],
        "release_date": 2014,
        "entry_point_module": "worlds.dark_souls_2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_dark_souls_2-0.6.0-py3-none-any.whl#sha256=bb9ea2f81b07b6239b29804466ab9f882588157992348aa0fdf15daf926f3680",
        "disk_space_kb": 88
    },
    "dark_souls_3": {
        "igdb_id": "11133",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob9ed.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar4ko8.png",
        "key_art_url": "",
        "game_name": "Dark Souls III",
        "igdb_name": "Dark Souls III",
        "age_rating": "16",
        "rating": [
            "Blood",
            "Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "Xbox One"
        ],
        "storyline": "Set in the Kingdom of Lothric, a bell has rung to signal that the First Flame, responsible for maintaining the Age of Fire, is dying out. As has happened many times before, the coming of the Age of Dark produces the undead: cursed beings that rise after death. The Age of Fire can be prolonged by linking the fire, a ritual in which great lords and heroes sacrifice their souls to rekindle the First Flame. However, Prince Lothric, the chosen linker for this age, abandoned his duty and decided to watch the flame die from afar. The bell is the last hope for the Age of Fire, resurrecting previous Lords of Cinder (heroes who linked the flame in past ages) to attempt to link the fire again; however, all but one Lord shirk their duty. Meanwhile, Sulyvahn, a sorcerer from the Painted World of Ariandel, wrongfully proclaims himself Pontiff and seizes power over Irithyll of the Boreal Valley and the returning Anor Londo cathedral from Dark Souls as a tyrant.\n\nThe Ashen One, an Undead who failed to become a Lord of Cinder and thus called an Unkindled, rises and must link the fire by returning Prince Lothric and the defiant Lords of Cinder to their thrones in Firelink Shrine. The Lords include the Abyss Watchers, a legion of warriors sworn by the Old Wolf's Blood which linked their souls into one to protect the land from the Abyss and ultimately locked in an endless battle between each other; Yhorm the Giant, who sacrificed his life for a nation conquered by his ancestor; and Aldrich, who became a Lord of Cinder despite his ravenous appetite for both men and gods. Lothric was raised to link the First Flame but neglected his duties and chose to watch the fire fade instead.\n\nOnce the Ashen One succeeds in returning Lothric and the Lords of Cinder to their thrones, they travel to the ruins of the Kiln of the First Flame. There, they encounter the Soul of Cinder, an amalgamation of all the former Lords of Cinder. Upon defeat, the player can attempt to link the fire or access three other optional endings unlocked by the player's in-game decisions. These include summoning the Fire Keeper to extinguish the flame and begin an age of Dark or killing her in a sudden change of heart. A fourth ending consists of the Ashen One taking the flame for their own, becoming the Lord of Hollows.",
        "keywords": [
            "medieval",
            "3d",
            "death",
            "action-adventure",
            "sequel",
            "sword & sorcery",
            "customizable characters",
            "bink video",
            "human",
            "soulslike",
            "interconnected-world"
        ],
        "release_date": 2016,
        "entry_point_module": "worlds.dark_souls_3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-16/worlds_dark_souls_3-4.0.2-py3-none-any.whl#sha256=b5b6704483c67d8932b1896c5136c324c3ae1a505e7221b58fcd44a8e83798c9",
        "disk_space_kb": 148
    },
    "deltarune": {
        "igdb_id": "171233",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co9m71.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3rhq.png",
        "game_name": "DELTARUNE",
        "igdb_name": "Deltarune",
        "age_rating": "12",
        "rating": [
            "Suggestive Themes",
            "Mild Blood",
            "Fantasy Violence",
            "Language",
            "Drug Reference",
            "Mild Language"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Music",
            "Puzzle",
            "Role-playing (RPG)",
            "Turn-based strategy (TBS)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Comedy",
            "Drama",
            "Mystery"
        ],
        "platforms": [
            "PlayStation 4",
            "Nintendo Switch 2",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Mac",
            "Nintendo Switch"
        ],
        "storyline": "Kris and their classmate Susie fall into an unknown place called the \"Dark World\" where they meet Ralsei, who informs them that they are prophesied, in the legend of Delta Rune, to be heroes that save the world.\n\nDeltarune's full game will consist of seven chapters, each where Kris, Susie, and Ralsei either fight or act their way through Dark Worlds. Kris, being the only one who can seal the \"Dark Fountain\", is the party leader. They can command the other party members in battles, though some commands would seem forced to others. The SOUL, a heart-shaped object, is controlled by the player and is in Kris's body, leaving Kris's actions mostly up to the player.",
        "keywords": [
            "2d",
            "pixel art",
            "dog",
            "self-referential humor",
            "controller support"
        ],
        "release_date": 2025,
        "entry_point_module": "worlds.deltarune",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_deltarune-2.3.2-py3-none-any.whl#sha256=7d7133276adabf0087b32963f499b9d566078376c543b46e0806858bff2eae62",
        "components": [
            {
                "name": "DELTARUNE Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 570
    },
    "diddy_kong_racing": {
        "igdb_id": "2723",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1wgj.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar6bjr.png",
        "key_art_url": "",
        "game_name": "Diddy Kong Racing",
        "igdb_name": "Diddy Kong Racing",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Racing"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "Nintendo 64"
        ],
        "storyline": "Timber the Tiger's parents picked a fine time to go on vacation. When they come back they're going to be faced with an island trashed by the spiteful space bully Wizpig - unless the local animals can do something about it! So join Diddy Kong as he teams up with Timber the Tiger Pipsy the Mouse and Taj the Genie in an epic racing adventure unlike anything you've ever experienced before! This unique game blends adventure and racing like no other game! Roam anywhere you want on the island by car plane or hovercraft! An enormous amount of single-player and multi-player modes! Feel the action when you use the N64 Rumble Pak and save your times on the N64 Controller Pak!",
        "keywords": [
            "flight",
            "snow",
            "talking animals",
            "anthropomorphism",
            "monkey",
            "secret area",
            "time trials",
            "behind the waterfall",
            "retroachievements"
        ],
        "release_date": 1997,
        "entry_point_module": "worlds.diddy_kong_racing",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_diddy_kong_racing-1.1.4-py3-none-any.whl#sha256=3e45fae86c4dfdac24530a046ebc7dcaaac110794ae481159fb3885c8ac6fad0",
        "components": [
            {
                "name": "Diddy Kong Racing Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "dk64": {
        "igdb_id": "1096",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co289i.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1kpl.png",
        "key_art_url": "",
        "game_name": "Donkey Kong 64",
        "igdb_name": "Donkey Kong 64",
        "age_rating": "7",
        "rating": [
            "Mild Animated Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "Nintendo 64",
            "Wii U"
        ],
        "storyline": "King K. Rool returns in a gigantic mechanical island, with a large weapon called the Blast-O-Matic, in order to destroy Donkey Kong Island. However, due to the incompetence of the crew aboard, the island crashes and the Blast-O-Matic malfunctions. To buy some time, K. Rool has his soldiers capture Diddy Kong (after he challenged and fought the entire Kremling Krew on his own), Lanky Kong, Tiny Kong, and Chunky Kong before locking them up. In addition, he has his minions steal Donkey Kong's hoard of Golden Bananas. Squawks quickly tells DK what's going on and the quest to stop King K. Rool from blowing up DK Island is on!",
        "keywords": [
            "gravity",
            "minigames",
            "death",
            "fairy",
            "multiple protagonists",
            "multiple endings",
            "artificial intelligence",
            "giant insects",
            "day/night cycle",
            "digital distribution",
            "anthropomorphism",
            "monkey",
            "polygonal 3d",
            "upgradeable weapons",
            "loot gathering",
            "descendants of other characters",
            "real-time combat",
            "moving platforms",
            "recurring boss",
            "completion percentage",
            "invisibility",
            "foreshadowing",
            "retroachievements"
        ],
        "release_date": 1999,
        "entry_point_module": "worlds.dk64",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_dk64-2.0.13-py3-none-any.whl#sha256=b1358043834d147e55f5c82b6e438b8485668a106fc5949a43238a7c40c061db",
        "components": [
            {
                "name": "DK64 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 1878
    },
    "dkc": {
        "igdb_id": "1090",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co70qn.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar407k.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar407t.png",
        "game_name": "Donkey Kong Country",
        "igdb_name": "Donkey Kong Country",
        "age_rating": "7",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Super Nintendo Entertainment System",
            "Wii",
            "Wii U",
            "New Nintendo 3DS",
            "Super Famicom"
        ],
        "storyline": "On a dark and stormy night in Donkey Kong Island, Diddy Kong, Donkey Kong's nephew has taken the weighty responsibility of guarding DK's precious banana hoard for one night, as a part of his \"hero training\". DK entrusts Diddy with protecting the hoard until midnight, when he would be relieved, while DK himself goes to sleep as he is tired.\n\nEverything seems to go smoothly in the hoard until Diddy hears some noises. Diddy hears some voices outside and gets scared, asking who's there. King K. Rool, who had commanded his Kremling minions to steal the bananas. Two ropes drop from above and suddenly two Kritters appear. Diddy cartwheels them both easily, but then a Krusha (Klump in the instruction booklet) comes in as backup. As Diddy is not strong enough to defeat Krusha by himself, he is overpowered and defeated by the Kremling. The lizars seal Diddy inside a barrel and then throw it in the bushes.\nDonkey's grandfather, Cranky Kong, rushes inside the treehouse to tell Donkey Kong to wake up so he may tell him what happened. He then tells Donkey to check his Banana Cave. Donkey Kong is infuriated, exclaiming that the Kremlings will pay for stealing his banana hoard and kidnapping his little buddy. Donkey goes on to say that he will hunt every corner of the island for his bananas back.",
        "keywords": [
            "gravity",
            "death",
            "2.5d",
            "flight",
            "side-scrolling",
            "multiple protagonists",
            "overworld",
            "snow",
            "giant insects",
            "talking animals",
            "silent protagonist",
            "swimming",
            "darkness",
            "digital distribution",
            "anthropomorphism",
            "monkey",
            "nintendo power",
            "world map",
            "breaking the fourth wall",
            "descendants of other characters",
            "save point",
            "ice stage",
            "checkpoints",
            "unstable platforms",
            "real-time combat",
            "underwater gameplay",
            "instant kill",
            "secret area",
            "moving platforms",
            "recurring boss",
            "water level",
            "auto-scrolling levels",
            "speedrun",
            "boss assistance",
            "ambient music",
            "resized enemy",
            "retroachievements"
        ],
        "release_date": 1994,
        "entry_point_module": "worlds.dkc",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_dkc-1.2.3-py3-none-any.whl#sha256=0128540440ca4706a58b6c97a73438f584450d13433739305c57c95d76c6203a",
        "components": [
            {
                "name": "DKC Manager",
                "type": "adjuster"
            }
        ],
        "disk_space_kb": 77
    },
    "dkc2": {
        "igdb_id": "1092",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co217m.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar4086.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3okv.png",
        "game_name": "Donkey Kong Country 2",
        "igdb_name": "Donkey Kong Country 2: Diddy's Kong Quest",
        "age_rating": "3",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Comedy"
        ],
        "platforms": [
            "Super Nintendo Entertainment System",
            "Wii",
            "Wii U",
            "New Nintendo 3DS",
            "Super Famicom"
        ],
        "storyline": "It was a relaxing, sunny day on Donkey Kong Island. Funky Kong is seen surfing and then falling off his board. He asked for Donkey Kong to join him, but the hero simply continues lounging. Cranky Kong goes up to him and complains how he never took breaks, \"whisking off maidens and throwing barrels seven days a week\", but Donkey ignores him, confident that he is a hero and that King K. Rool is gone for good. Cranky soon leaves.\n\nMeanwhile, above, Kaptain K. Rool, aboard his vessel, The Flying Krock, commands his minions to invade the island and take Donkey captive so that his next attempt at stealing the banana hoard will not be a failure and the hero will never mess with his plans again. Donkey, still lounging, did not notice the attack until Kutlasses ambushed him and took him prisoner. Kaptain K. Rool assures Donkey Kong that he will never see his precious island or his friends again.\n\nLater and back on the island, Diddy, Dixie and Cranky Kong find Donkey missing, along with a note. It reads:\nHah-arrrrh! We have got the big monkey! If you want him back, you scurvy dogs, you'll have to hand over the banana hoard!\nKaptain K. Rool\nAt this point, Wrinkly, Funky and Swanky Kong come to the scene. Cranky suggests to give up the hoard, but Diddy insists that Donkey Kong would be furious if he lost his bananas after all trouble recovering them at the last time. Diddy and Dixie Kong ride to Crocodile Isle via Enguarde the Swordfish, and then start their quest.",
        "keywords": [
            "pirates",
            "ghosts",
            "gravity",
            "female protagonist",
            "side-scrolling",
            "multiple protagonists",
            "overworld",
            "multiple endings",
            "sequel",
            "giant insects",
            "talking animals",
            "silent protagonist",
            "climbing",
            "swimming",
            "darkness",
            "explosion",
            "digital distribution",
            "anthropomorphism",
            "monkey",
            "spider",
            "nintendo power",
            "world map",
            "cat",
            "breaking the fourth wall",
            "game reference",
            "cameo appearance",
            "descendants of other characters",
            "save point",
            "sprinting mechanics",
            "ice stage",
            "checkpoints",
            "underwater gameplay",
            "instant kill",
            "secret area",
            "self-referential humor",
            "liberation",
            "recurring boss",
            "water level",
            "auto-scrolling levels",
            "temporary invincibility",
            "boss assistance",
            "completion percentage",
            "ambient music",
            "resized enemy",
            "fireworks",
            "retroachievements"
        ],
        "release_date": 1995,
        "entry_point_module": "worlds.dkc2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-16/worlds_dkc2-3.1.5-py3-none-any.whl#sha256=2146f1e529368c7360a3f6752f32778cdca3af8d44a80b8300f5856112ece669",
        "components": [
            {
                "name": "DKC2 Manager",
                "type": "adjuster"
            }
        ],
        "disk_space_kb": 146
    },
    "dkc2_trivia": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "DKC2 Trivia Database",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.dkc2_trivia",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_dkc2_trivia-0.2.0-py3-none-any.whl#sha256=7a8b854f2a3a65a0c9c7686a801074289f206e73dca4786a0609eb70d536afdf",
        "disk_space_mb": 1
    },
    "dktoluca": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Donkey Kong Toluca",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.dktoluca",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-04/worlds_dktoluca-1.0.4-py3-none-any.whl#sha256=72f4de0e1a0c17abfd37c11fef524642b147bbfe50e2d9a033a13f9add9232a3",
        "disk_space_kb": 76
    },
    "dlcquest": {
        "igdb_id": "3004",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2105.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar249v.png",
        "key_art_url": "",
        "game_name": "DLCQuest",
        "igdb_name": "DLC Quest",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox 360"
        ],
        "storyline": "",
        "keywords": [
            "exploration",
            "digital distribution",
            "deliberately retro",
            "punctuation mark above head"
        ],
        "release_date": 2011,
        "entry_point_module": "worlds.dlcquest",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_dlcquest-0.0.1-py3-none-any.whl#sha256=09372dc601edc39633d43e1cccfa80cf789041a649c90621d01fbce501005233",
        "disk_space_kb": 27
    },
    "dontstarvetogether": {
        "igdb_id": "17832",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coaaqp.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar5m2.png",
        "key_art_url": "",
        "game_name": "Don't Starve Together",
        "igdb_name": "Don't Starve Together",
        "age_rating": "12",
        "rating": [
            "Crude Humor",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Simulator",
            "Strategy",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Horror",
            "Survival",
            "Sandbox",
            "Open world"
        ],
        "platforms": [
            "Linux",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac",
            "Nintendo Switch"
        ],
        "storyline": "Discover and explore a massive procedurally generated and biome-rich world with countless resources and threats. Whether you stick to the surface world, go spelunking in the caves, dive deeper into the Ancient Archive, or set sail for the Lunar islands, it will be a long time before you run out of things to do.\n\nSeasonal bosses, wandering menaces, lurking shadow creatures, and plenty of flora and fauna ready to turn you into a spooky ghost.\n\nPlow fields and sow seeds to grow the farm of your dreams. Tend to your crops to help your fellow survivors stay fed and ready for the challenges to come.\n\nProtect yourself, your friends, and everything you have managed to gather, because you can be sure, somebody or something is going to want it back.\n\nEnter a strange and unexplored world full of odd creatures, hidden dangers, and ancient secrets. Gather resources to craft items and build structures that match your survival style. Play your way as you unravel the mysteries of \"The Constant\".\n\nCooperate with your friends in a private game, or find new friends online. Work with other players to survive the harsh environment, or strike out on your own.\n\nDo whatever it takes, but most importantly, Don't Starve.",
        "keywords": [
            "2d",
            "crafting",
            "difficult",
            "action-adventure",
            "funny",
            "atmospheric",
            "sequel",
            "digital distribution",
            "bees"
        ],
        "release_date": 2016,
        "entry_point_module": "worlds.dontstarvetogether",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_dontstarvetogether-1.3.3-py3-none-any.whl#sha256=ced6cfd2acdc68e7aff1741412728549a0527e4cec7260dfd53c875e8de04654",
        "components": [
            {
                "name": "Don't Starve Together Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 78
    },
    "doom_1993": {
        "igdb_id": "673",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5rav.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar2fxj.png",
        "key_art_url": "",
        "game_name": "DOOM 1993",
        "igdb_name": "Doom",
        "age_rating": "16",
        "rating": [
            "Intense Violence",
            "Blood and Gore",
            "Violence",
            "Animated Violence",
            "Animated Blood and Gore"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Horror"
        ],
        "platforms": [
            "Windows Mobile",
            "PC-9800 Series",
            "Linux",
            "DOS"
        ],
        "storyline": "The player takes the role of a marine (unnamed to further represent the person playing), \"one of Earth's toughest, hardened in combat and trained for action\", who has been incarcerated on Mars after assaulting a senior officer when ordered to fire upon civilians. There, he works alongside the Union Aerospace Corporation (UAC), a multi-planetary conglomerate and military contractor performing secret experiments on interdimensional travel. Recently, the teleportation has shown signs of anomalies and instability, but the research continues nonetheless.\n\nSuddenly, something goes wrong and creatures from hell swarm out of the teleportation gates on Deimos and Phobos. A defensive response from base security fails to halt the invasion, and the bases are quickly overrun by monsters; all personnel are killed or turned into zombies\n\nA military detachment from Mars travels to Phobos to investigate the incident. The player is tasked with securing the perimeter, as the assault team and their heavy weapons are brought inside. Radio contact soon ceases and the player realizes that he is the only survivor. Being unable to pilot the shuttle off of Phobos by himself, the only way to escape is to go inside and fight through the complexes of the moon base.",
        "keywords": [
            "2.5d",
            "maze",
            "silent protagonist",
            "melee",
            "real-time combat",
            "invisibility"
        ],
        "release_date": 1993,
        "entry_point_module": "worlds.doom_1993",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_doom_1993-0.0.1-py3-none-any.whl#sha256=58057e79e148d8d8277e313ed944f17efa9699de0a0a88ab7d9ab51c8115470c",
        "disk_space_mb": 1
    },
    "doom_1993_beta": {
        "igdb_id": "673",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5rav.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar2fxj.png",
        "key_art_url": "",
        "game_name": "DOOM 1993 (Beta)",
        "igdb_name": "Doom",
        "age_rating": "16",
        "rating": [
            "Intense Violence",
            "Blood and Gore",
            "Violence",
            "Animated Violence",
            "Animated Blood and Gore"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Horror"
        ],
        "platforms": [
            "Windows Mobile",
            "PC-9800 Series",
            "Linux",
            "DOS"
        ],
        "storyline": "The player takes the role of a marine (unnamed to further represent the person playing), \"one of Earth's toughest, hardened in combat and trained for action\", who has been incarcerated on Mars after assaulting a senior officer when ordered to fire upon civilians. There, he works alongside the Union Aerospace Corporation (UAC), a multi-planetary conglomerate and military contractor performing secret experiments on interdimensional travel. Recently, the teleportation has shown signs of anomalies and instability, but the research continues nonetheless.\n\nSuddenly, something goes wrong and creatures from hell swarm out of the teleportation gates on Deimos and Phobos. A defensive response from base security fails to halt the invasion, and the bases are quickly overrun by monsters; all personnel are killed or turned into zombies\n\nA military detachment from Mars travels to Phobos to investigate the incident. The player is tasked with securing the perimeter, as the assault team and their heavy weapons are brought inside. Radio contact soon ceases and the player realizes that he is the only survivor. Being unable to pilot the shuttle off of Phobos by himself, the only way to escape is to go inside and fight through the complexes of the moon base.",
        "keywords": [
            "2.5d",
            "maze",
            "silent protagonist",
            "melee",
            "real-time combat",
            "invisibility"
        ],
        "release_date": 1993,
        "entry_point_module": "worlds.doom_1993_beta",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-13/worlds_doom_1993_beta-2.0.20260629-py3-none-any.whl#sha256=3d9b5aeb35b84f560eb72da9b485454c5ed07f92f4dc7c76d6f59c8fb4df0853",
        "disk_space_kb": 58
    },
    "doom_ii": {
        "igdb_id": "312",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co6iip.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar68g.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3nqk.png",
        "game_name": "DOOM II",
        "igdb_name": "Doom II: Hell on Earth",
        "age_rating": "16",
        "rating": [
            "Violence",
            "Blood and Gore"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Horror"
        ],
        "platforms": [
            "PC-9800 Series",
            "Tapwave Zodiac",
            "PC (Microsoft Windows)",
            "Mac",
            "DOS"
        ],
        "storyline": "Immediately following the events in Doom, the player once again assumes the role of the unnamed space marine. After defeating the demon invasion of the Mars moon bases and returning from Hell, Doomguy finds that Earth has also been invaded by the demons, who have killed billions of people.\n\nThe humans who survived the attack have developed a plan to build massive spaceships which will carry the remaining survivors into space. Once the ships are ready, the survivors prepare to evacuate Earth. Unfortunately, Earth's only ground spaceport gets taken over by the demons, who place a flame barrier over it, preventing any ships from leaving.",
        "keywords": [
            "bloody",
            "death",
            "2.5d",
            "run and gun",
            "achievements",
            "multiple endings",
            "traps",
            "artificial intelligence",
            "easter egg",
            "teleportation",
            "sequel",
            "darkness",
            "explosion",
            "digital distribution",
            "voice acting",
            "human",
            "breaking the fourth wall",
            "pop culture reference",
            "game reference",
            "unstable platforms",
            "melee",
            "real-time combat",
            "stat tracking",
            "secret area",
            "walking through walls",
            "difficulty level",
            "rock music",
            "sequence breaking",
            "temporary invincibility",
            "dimension travel",
            "boss assistance",
            "invisibility",
            "hidden room",
            "another world"
        ],
        "release_date": 1994,
        "entry_point_module": "worlds.doom_ii",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_doom_ii-0.0.1-py3-none-any.whl#sha256=73617438a4e5d14d20bddb983dd811d5c1ab9d6935e37d5cb4cbb6be24f5b665",
        "disk_space_mb": 1
    },
    "doom_ii_beta": {
        "igdb_id": "312",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co6iip.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar68g.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3nqk.png",
        "game_name": "DOOM II (Beta)",
        "igdb_name": "Doom II: Hell on Earth",
        "age_rating": "16",
        "rating": [
            "Violence",
            "Blood and Gore"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Horror"
        ],
        "platforms": [
            "PC-9800 Series",
            "Tapwave Zodiac",
            "PC (Microsoft Windows)",
            "Mac",
            "DOS"
        ],
        "storyline": "Immediately following the events in Doom, the player once again assumes the role of the unnamed space marine. After defeating the demon invasion of the Mars moon bases and returning from Hell, Doomguy finds that Earth has also been invaded by the demons, who have killed billions of people.\n\nThe humans who survived the attack have developed a plan to build massive spaceships which will carry the remaining survivors into space. Once the ships are ready, the survivors prepare to evacuate Earth. Unfortunately, Earth's only ground spaceport gets taken over by the demons, who place a flame barrier over it, preventing any ships from leaving.",
        "keywords": [
            "bloody",
            "death",
            "2.5d",
            "run and gun",
            "achievements",
            "multiple endings",
            "traps",
            "artificial intelligence",
            "easter egg",
            "teleportation",
            "sequel",
            "darkness",
            "explosion",
            "digital distribution",
            "voice acting",
            "human",
            "breaking the fourth wall",
            "pop culture reference",
            "game reference",
            "unstable platforms",
            "melee",
            "real-time combat",
            "stat tracking",
            "secret area",
            "walking through walls",
            "difficulty level",
            "rock music",
            "sequence breaking",
            "temporary invincibility",
            "dimension travel",
            "boss assistance",
            "invisibility",
            "hidden room",
            "another world"
        ],
        "release_date": 1994,
        "entry_point_module": "worlds.doom_ii_beta",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-13/worlds_doom_ii_beta-2.0.20260629-py3-none-any.whl#sha256=4888f867ad401f5ecd97a49aef3fcfba095a58ddc5e213355de50b6c7efb0022",
        "disk_space_kb": 56
    },
    "doronko_wanko": {
        "igdb_id": "290647",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7zj5.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar2t55.png",
        "key_art_url": "",
        "game_name": "DORONKO WANKO",
        "igdb_name": "Doronko Wanko",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Simulator"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "dog"
        ],
        "release_date": 2024,
        "entry_point_module": "worlds.doronko_wanko",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_doronko_wanko-0.0.1-py3-none-any.whl#sha256=1d5db19640f2d0ed4ecb0d458aacb8fe59262197e73ec6a8ce3bc783f67f6fbd",
        "disk_space_kb": 10
    },
    "dredge": {
        "igdb_id": "164867",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co9kyk.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar4dxp.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar4dxo.png",
        "game_name": "DREDGE",
        "igdb_name": "Dredge",
        "age_rating": "12",
        "rating": [
            "Use of Tobacco",
            "Mild Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Simulator",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Horror",
            "Open world",
            "Mystery"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Starting from your new home in the remote archipelago, \u2018The Marrows\u2019, take to the water and scour the depths for curious collectables and over 125 deep sea denizens. Explore each area while completing quests and visiting neighbouring island regions \u2013 each with their own unique opportunities, inhabitants, and secrets.",
        "keywords": [
            "exploration",
            "3d",
            "fishing",
            "stylized",
            "story rich",
            "digital distribution",
            "available on - luna plus"
        ],
        "release_date": 2023,
        "entry_point_module": "worlds.dredge",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-17/worlds_dredge-0.7.0-py3-none-any.whl#sha256=d75743ab1c1b4a12d07890ab239bcf74ebfb63acb43be59807893056cd273b6d",
        "disk_space_kb": 43
    },
    "dsr": {
        "igdb_id": "81085",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cobazz.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar77b0.png",
        "game_name": "Dark Souls Remastered",
        "igdb_name": "Dark Souls: Remastered",
        "age_rating": "16",
        "rating": [
            "Blood and Gore",
            "Partial Nudity",
            "Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Everlasting Dragons once ruled over the world during the \"Age of Ancients.\" A primordial fire known as the First Flame manifests in the world, establishing a distinction between life and death, and light and dark. A being known as Gwyn happens upon the First Flame and along with his allies use their new power to destroy the dragons and take control over the world, while the Furtive Pygmy is said to be forgotten, and thus begins the \"Age of Fire.\" Over time, as the First Flame begins to fade while humans rise in power, Gwyn sacrifices himself to prolong the Age of Fire. The main story takes place towards the end of this second Age of Fire, at which point humanity is said to be afflicted with an undead curse related to a symbol on their bodies known as the Darksign. Those humans afflicted with the undead curse perpetually resurrect after death until they eventually lose their minds, a process referred to as \"hollowing\".",
        "keywords": [
            "magic",
            "3d",
            "undead",
            "soulslike",
            "interconnected-world"
        ],
        "release_date": 2018,
        "entry_point_module": "worlds.dsr",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_dsr-0.3.3-py3-none-any.whl#sha256=26a57891de6343645d6777b6803112d72f2f2013d2af149bb280172e5030c4eb",
        "components": [
            {
                "name": "Revert DSR Patch",
                "type": "client"
            }
        ],
        "disk_space_kb": 79
    },
    "duke3d": {
        "igdb_id": "342",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1y7x.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Duke Nukem 3D",
        "igdb_name": "Duke Nukem 3D",
        "age_rating": "16",
        "rating": [
            "Animated Blood",
            "Animated Violence",
            "Suggestive Themes",
            "Animated Blood and Gore",
            "Violence",
            "Strong Sexual Content",
            "Blood and Gore"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter",
            "Puzzle"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Comedy"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac",
            "DOS"
        ],
        "storyline": "Returning to Earth in his space cruiser hoping for a vacation, action hero Duke Nukem is shot down over Los Angeles by unknown attackers. As he sends out a distress signal, he learns that aliens are invading the city and have mutated the local police. With his plans ruined, Duke ejects and vows to do whatever it takes to stop the invasion, fighting his way through a besieged city and beyond as he uncovers the scope of the alien threat.",
        "keywords": [
            "aliens",
            "bloody",
            "mascot",
            "2.5d",
            "run and gun",
            "spaceship",
            "flight",
            "achievements",
            "traps",
            "artificial intelligence",
            "easter egg",
            "dog",
            "nudity",
            "teleportation",
            "swimming",
            "darkness",
            "explosion",
            "digital distribution",
            "voice acting",
            "polygonal 3d",
            "breaking the fourth wall",
            "pop culture reference",
            "game reference",
            "sprinting mechanics",
            "falling damage",
            "saving the world",
            "melee",
            "real-time combat",
            "underwater gameplay",
            "stat tracking",
            "secret area",
            "walking through walls",
            "difficulty level",
            "self-referential humor",
            "conveyor belt",
            "destructible environment",
            "sequence breaking",
            "meme origin",
            "behind the waterfall",
            "hidden room"
        ],
        "release_date": 1996,
        "entry_point_module": "worlds.duke3d",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_duke3d-0.0.9-py3-none-any.whl#sha256=653d13044f47075520fd75da82bf812200e19c0682c4c4d31f00485a802ea02f",
        "disk_space_kb": 116
    },
    "dw1": {
        "igdb_id": "3878",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2dyy.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Digimon World",
        "igdb_name": "Digimon World 4",
        "age_rating": "E",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "Xbox",
            "Nintendo GameCube",
            "PlayStation 2"
        ],
        "storyline": "The Yamato Server disappears after the X-Virus attacks, and the Doom Server has taken it's place. It's up to the you and up to 3 of your friends, the Digital Security Guard (D.S.G.) to venture into the Doom Server, discover the source of the virus and deal with the infection before it can infect the Home server.\n\nYou will venture into the Dry Lands stop the virus from spreading, into the Venom Jungle to stop the Dread Note from launching and then the Machine Pit to destroy the final boss.\n\nAfter finishing the game for the first time, you unlock Hard mode, where the enemies are stronger, but you keep all of your levels, equipment and digivolutions. Do it again, and you unlock the hardest difficulty, Very Hard.",
        "keywords": [
            "anime",
            "sequel",
            "leveling up",
            "voice acting",
            "polygonal 3d",
            "shopping"
        ],
        "release_date": 2005,
        "entry_point_module": "worlds.dw1",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-16/worlds_dw1-0.5.1-py3-none-any.whl#sha256=fb81b23e261505571468973fe2f8a90ab04d14ce6e3ee1eae3b83518fd06ea87",
        "components": [
            {
                "name": "Digimon World Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 244
    },
    "earthbound": {
        "igdb_id": "2899",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co6v07.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1gd3.png",
        "key_art_url": "",
        "game_name": "EarthBound",
        "igdb_name": "EarthBound",
        "age_rating": "12",
        "rating": [],
        "player_perspectives": [
            "First person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Turn-based strategy (TBS)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Science fiction",
            "Drama"
        ],
        "platforms": [
            "Super Nintendo Entertainment System",
            "Wii U",
            "New Nintendo 3DS",
            "Game Boy Advance",
            "Super Famicom"
        ],
        "storyline": "The story begins when Ness is awakened by a meteor that has plummeted to the earth near his home, whereupon he proceeds to investigate the crash site. When Ness arrives at the crash site, he finds a police roadblock and Pokey Minch, his friend and neighbor, who tells him to go home. Later, Ness is woken up again by Pokey knocking at his door, demanding help to find his brother Picky.\n\nThey find him asleep behind a tree near the meteor and wake him. Then the three encounter an insect from the meteor named Buzz Buzz, who informs Ness that he is from the future, where the \"universal cosmic destroyer\" Giygas dominates the planet. Buzz Buzz senses great potential in Ness and instructs him to embark on a journey to seek out and record the melodies of eight \"sanctuaries,\" unite his own powers with the Earth's, and gain the strength required to confront Giygas.",
        "keywords": [
            "aliens",
            "ghosts",
            "dinosaurs",
            "time travel",
            "2d",
            "turn-based",
            "robots",
            "female protagonist",
            "multiple protagonists",
            "teleportation",
            "darkness",
            "nintendo power",
            "leveling up",
            "damsel in distress",
            "party system",
            "descendants of other characters",
            "save point",
            "saving the world",
            "royalty",
            "self-referential humor",
            "kidnapping",
            "fire manipulation",
            "status effects",
            "retroachievements"
        ],
        "release_date": 1994,
        "entry_point_module": "worlds.earthbound",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_earthbound-4.4.0-py3-none-any.whl#sha256=8e2d9a1ed30e1d093d99138c9bfb7120ee7190a64b7f4abf2d914c2077466747",
        "disk_space_kb": 369
    },
    "enderlilies": {
        "igdb_id": "138858",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co9s9e.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar96z.png",
        "key_art_url": "",
        "game_name": "Ender Lilies",
        "igdb_name": "Ender Lilies: Quietus of the Knights",
        "age_rating": "12",
        "rating": [
            "Violence",
            "Blood"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Once upon a time, in the End's Kingdom, the Dying Rain suddenly started to fall, transforming all living things it touched into bloodthirsty corpses. Following this tragedy, the kingdom quickly fell into chaos and soon, no one remained. The rain, as if cursed, would never stop falling on the land. In the depths of a forsaken church, Lily opens her eyes...",
        "keywords": [
            "metroidvania",
            "female protagonist",
            "forest",
            "witches",
            "soulslike"
        ],
        "release_date": 2021,
        "entry_point_module": "worlds.enderlilies",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_enderlilies-0.0.1-py3-none-any.whl#sha256=39d9431a80d81ace131ac71b794d914989630248c2cf259a4ff4b5338601a433",
        "disk_space_kb": 90
    },
    "factorio": {
        "igdb_id": "7046",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1tfy.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Factorio",
        "igdb_name": "Factorio",
        "age_rating": "7",
        "rating": [
            "Blood",
            "Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Real Time Strategy (RTS)",
            "Simulator",
            "Strategy",
            "Indie"
        ],
        "themes": [
            "Science fiction",
            "Survival",
            "Sandbox"
        ],
        "platforms": [
            "Linux",
            "Nintendo Switch 2",
            "PC (Microsoft Windows)",
            "Mac",
            "Nintendo Switch"
        ],
        "storyline": "You crash land on an alien planet and must research a way to get yourself a rocket out of the planet. Defend yourself from the natives who dislike the pollution your production generates.",
        "keywords": [
            "aliens",
            "crafting",
            "digital distribution"
        ],
        "release_date": 2020,
        "entry_point_module": "worlds.factorio",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_factorio-0.0.1-py3-none-any.whl#sha256=c58397acbace55891b2a0404b3da8f3f0d908160f29448da8519d1183e04eeb5",
        "components": [
            {
                "name": "Factorio Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 1061
    },
    "factorio_saws": {
        "igdb_id": "263344",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co91k3.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3845.png",
        "key_art_url": "",
        "game_name": "Factorio - Space Age Without Space",
        "igdb_name": "Factorio: Space Age",
        "age_rating": "T",
        "rating": [
            "Violence",
            "Blood"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Real Time Strategy (RTS)",
            "Simulator",
            "Strategy",
            "Indie"
        ],
        "themes": [
            "Science fiction",
            "Survival",
            "Sandbox"
        ],
        "platforms": [
            "Linux",
            "Nintendo Switch 2",
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "",
        "keywords": [
            "aliens",
            "crafting"
        ],
        "release_date": 2024,
        "entry_point_module": "worlds.factorio_saws",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_factorio_saws-0.9.5-py3-none-any.whl#sha256=79efd8bf5eddc11a1ae5980649d3a48251745b62ece906aa672381316226e0c6",
        "components": [
            {
                "name": "Factorio - Space Age Without Space Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 877
    },
    "faxanadu": {
        "igdb_id": "1974",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5jif.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1vkf.png",
        "key_art_url": "",
        "game_name": "Faxanadu",
        "igdb_name": "Faxanadu",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence",
            "Use of Tobacco"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Sandbox"
        ],
        "platforms": [
            "Wii",
            "Family Computer",
            "Nintendo Entertainment System"
        ],
        "storyline": "The player-controlled protagonist of is an unidentified wanderer. He has no name, though the Japanese version allows the player to choose one. The game begins when he approaches Eolis, his hometown, after an absence to find it in disrepair and virtually abandoned. Worse still, the town is under attack by Dwarves.The Elven king explains that the Elf fountain water, their life source, has stopped and provides the protagonist with 1500 golds, the games currency, to prepare for his journey to uncover the cause.As the story unfolds, it is revealed that Elves and Dwarfs lived in harmony among the World Tree until The Evil One emerged from a fallen meteorite. The Evil One then transformed the Dwarves into monsters against their will and set them against the Elves. The Dwarf King, Grieve, swallowed his magical sword before he was transformed, hiding it in his own body to prevent The Evil One from acquiring it. It is only with this sword that The Evil One can be destroyed.His journey takes him to four overworld areas: The tree's buttress, the inside of the trunk, the tree's branches and finally the Dwarves' mountain stronghold.",
        "keywords": [
            "magic",
            "metroidvania",
            "backtracking",
            "save point",
            "temporary invincibility",
            "merchants"
        ],
        "release_date": 1987,
        "entry_point_module": "worlds.faxanadu",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_faxanadu-0.3.0-py3-none-any.whl#sha256=6edd0fa6b7ee969eec45f6465ce652ad063b16b8d783071843ddb6380f45d45a",
        "disk_space_mb": 1
    },
    "ff1": {
        "igdb_id": "385",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2xv8.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar6646.png",
        "game_name": "Final Fantasy",
        "igdb_name": "Final Fantasy",
        "age_rating": "3",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Kids"
        ],
        "platforms": [
            "Nintendo 3DS",
            "Wii",
            "Family Computer",
            "Wii U",
            "Nintendo Entertainment System"
        ],
        "storyline": "The story follows four youths called the Light Warriors, who each carry one of their world's four elemental orbs which have been darkened by the four Elemental Fiends. Together, they quest to defeat these evil forces, restore light to the orbs, and save their world.",
        "keywords": [
            "jrpg"
        ],
        "release_date": 1987,
        "entry_point_module": "worlds.ff1",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_ff1-1.0.0-py3-none-any.whl#sha256=8fe0011852471f2cd7477cf3fafa455cc206214761d47eaa4df556cd1e1268a6",
        "disk_space_mb": 1
    },
    "ff4fe": {
        "igdb_id": "387",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2y6s.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar5x71.png",
        "game_name": "Final Fantasy IV Free Enterprise",
        "igdb_name": "Final Fantasy II",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence",
            "Mild Suggestive Themes"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Super Nintendo Entertainment System",
            "Wii"
        ],
        "storyline": "",
        "keywords": [
            "jrpg",
            "retroachievements"
        ],
        "release_date": 1991,
        "entry_point_module": "worlds.ff4fe",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-27/worlds_ff4fe-0.0.1-py3-none-any.whl#sha256=68a0146169c28d87466021ccd78baa472eae16062e2722789323f8accd4bc15d",
        "disk_space_kb": 56
    },
    "ffmq": {
        "igdb_id": "415",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2y0b.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar21za.png",
        "key_art_url": "",
        "game_name": "Final Fantasy Mystic Quest",
        "igdb_name": "Final Fantasy: Mystic Quest",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Super Nintendo Entertainment System",
            "Wii",
            "Wii U",
            "Super Famicom"
        ],
        "storyline": "",
        "keywords": [
            "ghosts",
            "casual",
            "turn-based",
            "jrpg",
            "overworld",
            "undead",
            "sword & sorcery",
            "explosion",
            "party system",
            "rock music",
            "retroachievements"
        ],
        "release_date": 1992,
        "entry_point_module": "worlds.ffmq",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_ffmq-0.0.1-py3-none-any.whl#sha256=7bd5a838b09d19ddf1d9c160868d7eb3f0a913440e8e1ec72dd3ca7127e5e8ca",
        "disk_space_kb": 92
    },
    "ffta": {
        "igdb_id": "414",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob8fn.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1kju.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3on9.png",
        "game_name": "Final Fantasy Tactics Advance",
        "igdb_name": "Final Fantasy Tactics Advance",
        "age_rating": "7",
        "rating": [
            "Mild Violence",
            "Alcohol Reference"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Turn-based strategy (TBS)",
            "Tactical"
        ],
        "themes": [
            "Fantasy"
        ],
        "platforms": [
            "Wii U",
            "Game Boy Advance"
        ],
        "storyline": "",
        "keywords": [
            "magic",
            "turn-based",
            "summoning support",
            "jrpg",
            "death",
            "management",
            "overworld",
            "backtracking",
            "snow",
            "sequel",
            "explosion",
            "bow and arrow",
            "breaking the fourth wall",
            "party system",
            "melee",
            "stat tracking",
            "rock music",
            "coming of age",
            "been here before",
            "androgyny",
            "damage over time"
        ],
        "release_date": 2003,
        "entry_point_module": "worlds.ffta",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_ffta-0.6.5-py3-none-any.whl#sha256=626bbf92ff3f7c10db5ba6a5c38437d757bac86ae79730637f32537f61e3d27b",
        "disk_space_kb": 194
    },
    "ffvcd": {
        "igdb_id": "419",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co9p6d.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/q2kwczviqdpy5jsy3nkc.png",
        "key_art_url": "",
        "game_name": "Final Fantasy V Career Day",
        "igdb_name": "Final Fantasy V",
        "age_rating": "T",
        "rating": [
            "Mild Fantasy Violence",
            "Partial Nudity"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Open world"
        ],
        "platforms": [
            "Wii",
            "Super Famicom"
        ],
        "storyline": "Embark on an epic adventure as four heroes are driven together by fate: Bartz and his chocobo companion, Princess Lenna of Castle Tycoon, the mysterious Galuf, and the pirate captain Faris. The crystals that bring peace and prosperity to the world \u2013 earth, water, fire, and wind \u2013 have lost their power and are on the verge of destruction. These Crystals acted as a seal on Exdeath, an evil sorcerer. Bartz and his party must keep the Crystals from being exploited by Exdeath's influence and prevent his resurgence.",
        "keywords": [
            "2d",
            "jrpg",
            "mercenary",
            "androgyny",
            "retroachievements"
        ],
        "release_date": 1992,
        "entry_point_module": "worlds.ffvcd",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_ffvcd-83.3.0-py3-none-any.whl#sha256=748884c158491688679b4fbdc8e8ded5b3eb241d1ffaece1fcfafda497f064fd",
        "disk_space_kb": 1484
    },
    "flipwitch": {
        "igdb_id": "361419",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Flipwitch Forbidden Sex Hex",
        "igdb_name": "",
        "age_rating": "AO",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.flipwitch",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_flipwitch-2.0.2-py3-none-any.whl#sha256=6977699d208bfe2403866fac901f94b66c0d64bf23dd9a9355c48ae8996d6c51",
        "disk_space_kb": 79
    },
    "fm": {
        "igdb_id": "4108",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1ui5.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Yu-Gi-Oh! Forbidden Memories",
        "igdb_name": "Yu-Gi-Oh! Forbidden Memories",
        "age_rating": "E",
        "rating": [
            "Violence"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Strategy",
            "Turn-based strategy (TBS)",
            "Card & Board Game"
        ],
        "themes": [
            "Fantasy",
            "Historical"
        ],
        "platforms": [
            "PlayStation"
        ],
        "storyline": "The game begins in ancient Egypt, with Prince Atem sneaking out of the palace to see his friends, Jono and Teana, at the dueling grounds. While there, they witness a ceremony performed by the mages, which is darker than the ceremonies that they normally perform. After the ceremony, Atem duels one of the priests, named Seto, and defeats him.\n\nWhen Atem returns to the palace, he is quickly sent to bed by Simon Muran, his tutor and advisor. As Simon walks away, he is informed by a guard that the high priest Heishin has invaded the palace, using a strange magic. Muran searches for Heishin. When Muran finds him, Heishin tells Muran that he has found the Dark Power, then uses the Millennium Rod to blast Muran. When Heishin finds Atem, he threatens to kill the Egyptian king and queen if he does not hand over the Millennium Puzzle. Muran appears behind Heishin and tells Atem to smash the puzzle. Atem obeys, and Muran seals himself and Atem inside the puzzle, to wait for someone to reassemble it.\n\nFive thousand years later, Yugi Mutou reassembles the puzzle. He speaks to Atem in the puzzle, and Atem gives Yugi six blank cards. Not sure what they are for, he carries them into a Dueling Tournament. After he defeats one of the duelists, one of the cards is filled with a Millennium item. Realizing what the cards are for, Yugi completes the tournament and fills all six cards with Millennium items. This allows Atem to return to his time.\n\nOnce in his own time, Muran tells Atem of what has happened since he was sealed away. Heishin and the mages have taken control of the kingdom with the Millennium items, and that the only way to free the kingdom is to recover the items from the mages guarding them. After passing this on, Muran dies.\n\nAfter he catches up with Jono and Teana, he goes to the destroyed palace and searches it. He finds Seto, who gives him a map with the locations of the mages and the Millennium items, and asks him to defeat the mages.\n\nAfter Atem recovers all of the Millennium items but one, Seto leads him to Heishin, who holds the Millennium Rod. Atem defeats Heishin, but discovers that Seto has the Millennium Rod, and merely wanted to use Atem to gather the items in one place. Atem duels Seto for the items and defeats him, but after the duel, Heishin grabs the items and uses them to summon the DarkNite. Hoping to use the DarkNite to destroy his enemies, he doesn't have the item to prove his authority and as a result, the DarkNite instead turns Heishin into a card. Heishin now turned into a playing card, DarkNite now mocks Heishin before incinerating the card. After Atem shows that he had the Millennium Items, DarkNite challenges him to a duel. Atem defeats him, and he transforms into Nitemare, who challenges Atem again. Atem defeats him again, and Nitemare begrudgingly returns from where he came. Atem then is able to take the throne and lead his people in peace.",
        "keywords": [
            "anime",
            "turn-based",
            "summoning support"
        ],
        "release_date": 1999,
        "entry_point_module": "worlds.fm",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_fm-0.0.1-py3-none-any.whl#sha256=4f4391a0609df028d1acbd02398e3cb6dbb1672d57499109af4b52e842f71a00",
        "disk_space_kb": 80
    },
    "fnafb1": {
        "igdb_id": "170035",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3tqa.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Five Nights at Fuckboy's",
        "igdb_name": "Five Nights at F***boy's: Final Mix",
        "age_rating": "AO",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Visual Novel"
        ],
        "themes": [
            "Fantasy",
            "Horror",
            "Thriller",
            "Comedy",
            "Romance"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "You control Freddy, who decided he wants to have a RADICAL NIGHT OF HARDCORE DEBAUCHERY, and the surveillance cameras of the pizzeria are the only thing standing in his way. With the help of Bonnie, Chica, and Foxy, Freddy must destroy the cameras so he can have the time of his life.",
        "keywords": [],
        "release_date": 2015,
        "entry_point_module": "worlds.fnafb1",
        "module_location": "https://github.com/Scrungip/FNaFBAP/releases/download/fnafb1-1.1.0/worlds_fnafb1-1.1.0-py3-none-any.whl#sha256=844656fb649b9ff1ead4b25a2a9e533041c06b88cffa3fc29812e7a2e7bd3ad8",
        "disk_space_mb": 1
    },
    "frogmonster": {
        "igdb_id": "187372",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7l4c.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1cq0.png",
        "key_art_url": "",
        "game_name": "Frogmonster",
        "igdb_name": "Frogmonster",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Open world"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "In a world, existing before and still, built through the powerful and cunning minds of the Creators, a new being emerges. The world, once flourishing with enriching creatures and plants, is changing rapidly and dangerously. Beasts, designed by a wicked and corrupt Creator, tear apart and threaten the creatures that still survive. You, the final hope from Melora, a na\u00efve and endangered creator, will journey though the unraveling, unique lands, battle the mindless beasts, and revive the world that once was.",
        "keywords": [
            "3d",
            "metroidvania",
            "atmospheric"
        ],
        "release_date": 2024,
        "entry_point_module": "worlds.frogmonster",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_frogmonster-0.2.5-py3-none-any.whl#sha256=482bc4adf3bc241170f9def648aae91784a3edc99a70aac256ff86877ca4a4e3",
        "disk_space_kb": 30
    },
    "funi_raccoon": {
        "igdb_id": "333975",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cobep6.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar57e3.png",
        "game_name": "Funi Raccoon Game",
        "igdb_name": "Funi Raccoon Game",
        "age_rating": "16",
        "rating": [
            "Sexual Themes",
            "Strong Language"
        ],
        "player_perspectives": [
            "First person",
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Comedy",
            "Sandbox"
        ],
        "platforms": [
            "Linux",
            "PC (Microsoft Windows)",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "funny",
            "interconnected-world"
        ],
        "release_date": 2026,
        "entry_point_module": "worlds.funi_raccoon",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_funi_raccoon-1.8.2-py3-none-any.whl#sha256=8abaccbe3fadd990422309c8325824708d0b8a6c216236daa922cb838838fcb2",
        "disk_space_kb": 23
    },
    "getting_over_it": {
        "igdb_id": "72373",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3wl5.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar6y0.png",
        "key_art_url": "",
        "game_name": "Getting Over It",
        "igdb_name": "Getting Over It with Bennett Foddy",
        "age_rating": "E",
        "rating": [],
        "player_perspectives": [
            "Third person",
            "Side view"
        ],
        "genres": [
            "Platform",
            "Simulator",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Horror",
            "Comedy"
        ],
        "platforms": [
            "Linux",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac"
        ],
        "storyline": "Climb up an enormous mountain with nothing but a hammer and a pot.",
        "keywords": [
            "casual",
            "difficult",
            "funny",
            "story rich",
            "great soundtrack",
            "digital distribution"
        ],
        "release_date": 2017,
        "entry_point_module": "worlds.getting_over_it",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_getting_over_it-0.0.1-py3-none-any.whl#sha256=37de8b74cf3a60fa73ca7bf0e90611295fc1468cc3b84ec7fe0d9c2d7b78aae6",
        "disk_space_kb": 8
    },
    "gl": {
        "igdb_id": "3501",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co91ob.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Gauntlet Legends",
        "igdb_name": "Gauntlet Legends",
        "age_rating": "T",
        "rating": [
            "Animated Blood",
            "Animated Violence",
            "Blood"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Hack and slash/Beat 'em up"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Arcade"
        ],
        "storyline": "",
        "keywords": [
            "magic",
            "death",
            "bow and arrow",
            "potion",
            "melee",
            "temporary invincibility",
            "invisibility"
        ],
        "release_date": 1998,
        "entry_point_module": "worlds.gl",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_gl-2.1.7-py3-none-any.whl#sha256=d7c04b98b41b2be7dc564b0657bcca6daf6c07508fbd643dbc0bf799e8a160eb",
        "components": [
            {
                "name": "Gauntlet Legends Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 377
    },
    "glassanimals": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Glass Animals Discography",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.glassanimals",
        "module_location": "https://github.com/benny-dreamly/Archipelago/releases/download/ga-1.1.0/worlds_glassanimals-1.1.0-py3-none-any.whl#sha256=e80b2e05d7adf2d8937c6d6bce7bd3bbe64f93e7dca7c35f17aa1beb95fc8acd",
        "disk_space_kb": 17
    },
    "grinch": {
        "igdb_id": "15487",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7t1v.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "The Grinch",
        "igdb_name": "The Grinch",
        "age_rating": "E",
        "rating": [
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Comedy",
            "Kids"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "PlayStation",
            "Dreamcast"
        ],
        "storyline": "",
        "keywords": [
            "action-adventure"
        ],
        "release_date": 2000,
        "entry_point_module": "worlds.grinch",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_grinch-1.6.7-py3-none-any.whl#sha256=0c451d1aa9f109add1007d7100cf1ad08880d5cc74853a45ec83fbdb1976a375",
        "disk_space_kb": 61
    },
    "gstla": {
        "igdb_id": "1173",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co25rt.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1kpa.png",
        "key_art_url": "",
        "game_name": "Golden Sun The Lost Age",
        "igdb_name": "Golden Sun: The Lost Age",
        "age_rating": "7",
        "rating": [
            "Violence"
        ],
        "player_perspectives": [
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Open world"
        ],
        "platforms": [
            "Wii U",
            "Game Boy Advance"
        ],
        "storyline": "\"It is the dawn of a new age...And the heroes of Golden Sun have been abandoned. Now, the world is falling into darkness. A new band of adventurers is the world's final hope...but they may also be its doom. Pursued by the heroes of the original Golden Sun, they must race to complete their quest before the world becomes lost to the ages.\"",
        "keywords": [
            "anime",
            "magic",
            "minigames",
            "turn-based",
            "summoning support",
            "death",
            "overworld",
            "snow",
            "sequel",
            "silent protagonist",
            "leveling up",
            "human",
            "party system",
            "save point",
            "potion",
            "melee",
            "rock music",
            "been here before",
            "sleeping",
            "androgyny",
            "fire manipulation",
            "battle screen",
            "behind the waterfall"
        ],
        "release_date": 2002,
        "entry_point_module": "worlds.gstla",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-16/worlds_gstla-0.2.4-py3-none-any.whl#sha256=226848640e1091d5473053eb414fbf165d3fab875c1f2d37acb72f6fc8e496e1",
        "disk_space_kb": 250
    },
    "hades": {
        "igdb_id": "113112",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob9kr.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3m4q.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3m4s.png",
        "game_name": "Hades",
        "igdb_name": "Hades",
        "age_rating": "12",
        "rating": [
            "Mild Language",
            "Alcohol Reference",
            "Violence",
            "Suggestive Themes",
            "Blood"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Hack and slash/Beat 'em up",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Drama"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "iOS",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Zagreus, the son of Hades, has discovered that his mother, which he was led to believe was Nyx, Night Incarnate, is actually someone else, and is outside Hell. He is now attempting to escape his father's domain, with the help of the other gods of Olympus, in an attempt to find his real mother.",
        "keywords": [
            "roguelike",
            "difficult",
            "stylized",
            "story rich",
            "roguelite",
            "you can pet the dog"
        ],
        "release_date": 2020,
        "entry_point_module": "worlds.hades",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_hades-0.16.3-py3-none-any.whl#sha256=6def3e6d01b0587a01dbdfe9b0fee1d6b734f085dcf888f9d0c1b2ebefa19b8e",
        "components": [
            {
                "name": "Hades Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "hades2rogue": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Hades2Rogue",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.hades2rogue",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-16/worlds_hades2rogue-0.11.0-py3-none-any.whl#sha256=846a5f87411f8e6dad8caba94e12d4445a0a8aed5e4a4643edf97aca6ca52aa9",
        "components": [
            {
                "name": "Hades 2 Rogue Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 165
    },
    "hcniko": {
        "igdb_id": "142405",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2o6i.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arz25.png",
        "key_art_url": "",
        "game_name": "Here Comes Niko!",
        "igdb_name": "Here Comes Niko!",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Puzzle",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "aliens",
            "exploration",
            "animals",
            "3d",
            "minigames",
            "fishing",
            "female protagonist",
            "forest",
            "stylized",
            "achievements",
            "cute",
            "pixel art",
            "snow",
            "dog",
            "relaxing",
            "talking animals",
            "3d platformer",
            "swimming",
            "anthropomorphism",
            "game reference",
            "secret area",
            "behind the waterfall",
            "controller support"
        ],
        "release_date": 2021,
        "entry_point_module": "worlds.hcniko",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_hcniko-0.8.8-py3-none-any.whl#sha256=52f56d4a3da55abdf8e35325ceb98ac0f2c25c0d6e766aaf96f1bb5ee6ecd30c",
        "disk_space_kb": 48
    },
    "heretic": {
        "igdb_id": "6362",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1mwz.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Heretic",
        "igdb_name": "Heretic",
        "age_rating": "M",
        "rating": [],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter"
        ],
        "themes": [
            "Fantasy",
            "Historical"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac",
            "DOS"
        ],
        "storyline": "",
        "keywords": [
            "bloody",
            "medieval",
            "magic",
            "death",
            "2.5d",
            "undead",
            "sword & sorcery",
            "digital distribution",
            "skeletons",
            "melee",
            "secret area",
            "hidden room"
        ],
        "release_date": 1994,
        "entry_point_module": "worlds.heretic",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_heretic-0.5.2-py3-none-any.whl#sha256=f92091f3d48e72a0ca240bdbcf9e199574962c47d06aed713549e0820636e36d",
        "disk_space_mb": 1
    },
    "heretic_beta": {
        "igdb_id": "6362",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1mwz.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Heretic (Beta)",
        "igdb_name": "Heretic",
        "age_rating": "M",
        "rating": [],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter"
        ],
        "themes": [
            "Fantasy",
            "Historical"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac",
            "DOS"
        ],
        "storyline": "",
        "keywords": [
            "bloody",
            "medieval",
            "magic",
            "death",
            "2.5d",
            "undead",
            "sword & sorcery",
            "digital distribution",
            "skeletons",
            "melee",
            "secret area",
            "hidden room"
        ],
        "release_date": 1994,
        "entry_point_module": "worlds.heretic_beta",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-13/worlds_heretic_beta-2.0.20260629-py3-none-any.whl#sha256=6b20e776e480de78699931dac84953d0a687fd7af0d7aff4de3b403e0b629a4f",
        "disk_space_kb": 74
    },
    "hitman_woa": {
        "igdb_id": "233571",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co620f.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar307p.png",
        "key_art_url": "",
        "game_name": "HITMAN World of Assassination",
        "igdb_name": "Hitman World of Assassination",
        "age_rating": "18",
        "rating": [
            "Drug Reference",
            "Intense Violence",
            "Sexual Themes",
            "Strong Language",
            "Use of Drugs and Alcohol",
            "Blood"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Shooter",
            "Tactical",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Thriller",
            "Stealth",
            "Sandbox"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PlayStation VR",
            "PC (Microsoft Windows)",
            "iOS",
            "SteamVR",
            "PlayStation 5",
            "Mac",
            "Xbox One"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2023,
        "entry_point_module": "worlds.hitman_woa",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_hitman_woa-0.8.2-py3-none-any.whl#sha256=7a62be45f0c055ee6509231e4297ef688e483d10d8d2fd5e45aacd41da5c448b",
        "components": [
            {
                "name": "HITMAN World of Assassination Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 8
    },
    "hk": {
        "igdb_id": "14593",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cobfzp.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3ptm.png",
        "key_art_url": "",
        "game_name": "Hollow Knight",
        "igdb_name": "Hollow Knight",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence",
            "Mild Blood"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "Linux",
            "Nintendo Switch 2",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Mac",
            "Wii U",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Beneath the fading town of Dirtmouth sleeps a vast, ancient kingdom. Many are drawn beneath the surface, searching for riches, or glory, or answers to old secrets.\n\nAs the enigmatic Knight, you\u2019ll traverse the depths, unravel its mysteries and conquer its evils.",
        "keywords": [
            "2d",
            "metroidvania",
            "action-adventure",
            "achievements",
            "atmospheric",
            "giant insects",
            "silent protagonist",
            "crowdfunding",
            "shielded enemies",
            "merchants",
            "fast traveling",
            "controller support",
            "interconnected-world",
            "available on - luna plus"
        ],
        "release_date": 2017,
        "entry_point_module": "worlds.hk",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_hk-1.1.4-py3-none-any.whl#sha256=8834a5d37b36aef1af69871529f6aaa3d571c16f51a61ebcd748091b51d9d6ce",
        "disk_space_mb": 1
    },
    "huniepop": {
        "igdb_id": "9655",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2sor.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Hunie Pop",
        "igdb_name": "HuniePop",
        "age_rating": "AO",
        "rating": [],
        "player_perspectives": [
            "First person",
            "Text"
        ],
        "genres": [
            "Puzzle",
            "Role-playing (RPG)",
            "Simulator",
            "Strategy",
            "Indie",
            "Visual Novel"
        ],
        "themes": [
            "Fantasy",
            "Comedy",
            "Erotic",
            "Romance"
        ],
        "platforms": [
            "Linux",
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "",
        "keywords": [
            "anime",
            "nudity"
        ],
        "release_date": 2015,
        "entry_point_module": "worlds.huniepop",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_huniepop-3.0.3-py3-none-any.whl#sha256=c2c2fd6113917d0460d756d9671135180ec24a2cc9310e487a871fa37744d0bf",
        "disk_space_kb": 38
    },
    "huniepop2": {
        "igdb_id": "72472",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5x87.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/are9g.png",
        "key_art_url": "",
        "game_name": "Hunie Pop 2",
        "igdb_name": "HuniePop 2: Double Date",
        "age_rating": "AO",
        "rating": [],
        "player_perspectives": [
            "First person",
            "Text"
        ],
        "genres": [
            "Puzzle",
            "Simulator",
            "Strategy",
            "Indie",
            "Visual Novel"
        ],
        "themes": [
            "Erotic",
            "Romance"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "An era of darkness and destruction draws near as an ancient evil of limitless lechery, the Nymphojinn, will soon be awoken by a cosmic super-period of unspeakable PMS. Reunite with Kyu, your old love fairy sidekick, and travel to the island of Inna De Poona to develop your double dating prowess and overcome the insatiable lust of the demonic pair.",
        "keywords": [
            "anime",
            "fairy",
            "achievements",
            "funny",
            "nudity",
            "digital distribution",
            "voice acting"
        ],
        "release_date": 2021,
        "entry_point_module": "worlds.huniepop2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_huniepop2-3.1.0-py3-none-any.whl#sha256=cf9e9ead2aca7593de303a86b6ea0842d45797c106c4b67752f7270db3c7be15",
        "disk_space_mb": 1
    },
    "hylics2": {
        "igdb_id": "98469",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co290q.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arjmn.png",
        "key_art_url": "",
        "game_name": "Hylics 2",
        "igdb_name": "Hylics 2",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "First person",
            "Third person",
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Turn-based strategy (TBS)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Fantasy"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "The tyrant Gibby\u2019s minions seek to reconstitute their long-presumed-annihilated master. It\u2019s up to our crescent headed protagonist Wayne to assemble a crew and put a stop to that sort of thing.",
        "keywords": [
            "exploration",
            "retro",
            "3d",
            "jrpg",
            "flight",
            "side-scrolling",
            "stylized",
            "atmospheric",
            "sequel",
            "story rich",
            "great soundtrack"
        ],
        "release_date": 2020,
        "entry_point_module": "worlds.hylics2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_hylics2-0.0.1-py3-none-any.whl#sha256=44d1112a24cc662ac59af242f21e46f1c834173570aba05e9f47e21226093936",
        "disk_space_kb": 14
    },
    "inscryption_beta": {
        "igdb_id": "139090",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co401c.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar6c9e.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar6dh3.png",
        "game_name": "Inscryption Beta",
        "igdb_name": "Inscryption",
        "age_rating": "16",
        "rating": [
            "Blood",
            "Strong Language",
            "Violence"
        ],
        "player_perspectives": [
            "First person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Strategy",
            "Adventure",
            "Indie",
            "Card & Board Game"
        ],
        "themes": [
            "Horror",
            "Mystery"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "From the creator of Pony Island and The Hex comes the latest mind melting, self-destructing love letter to video games. Inscryption is an inky black card-based odyssey that blends the deckbuilding roguelike, escape-room style puzzles, and psychological horror into a blood-laced smoothie. Darker still are the secrets inscrybed upon the cards...\nIn Inscryption you will...\n\nAcquire a deck of woodland creature cards by draft, surgery, and self mutilation\nUnlock the secrets lurking behind the walls of Leshy's cabin\nEmbark on an unexpected and deeply disturbing odyssey",
        "keywords": [],
        "release_date": 2021,
        "entry_point_module": "worlds.inscryption_beta",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_inscryption_beta-1.5.4-py3-none-any.whl#sha256=97c22ed06c573599e7e864a639165ee340841725429af16be3eb2e414732f84e",
        "disk_space_mb": 1
    },
    "into_the_breach": {
        "igdb_id": "27117",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2gjp.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar85n.png",
        "key_art_url": "",
        "game_name": "Into the Breach",
        "igdb_name": "Into the Breach",
        "age_rating": "12",
        "rating": [
            "Animated Blood",
            "Fantasy Violence",
            "Language",
            "Mild Language",
            "Mild Blood"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Role-playing (RPG)",
            "Simulator",
            "Strategy",
            "Turn-based strategy (TBS)",
            "Indie"
        ],
        "themes": [
            "Science fiction"
        ],
        "platforms": [
            "Google Stadia",
            "Linux",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "aliens",
            "monsters",
            "roguelike"
        ],
        "release_date": 2018,
        "entry_point_module": "worlds.into_the_breach",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_into_the_breach-0.15.18-py3-none-any.whl#sha256=994547bf04b5dea69ba1c1519ba0afc84aefb79f7da9d3111cfeac2b4738872b",
        "disk_space_mb": 1
    },
    "isles_of_trials": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Isles of Trials",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.isles_of_trials",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-16/worlds_isles_of_trials-0.2.0-py3-none-any.whl#sha256=f6c59e0154645562cb95e534f68509203f926591233a9687b9395c150d6b9a4e",
        "disk_space_kb": 7
    },
    "jakanddaxter": {
        "igdb_id": "1528",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1w7q.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/yvqffc6igxmvpzokkkf2.png",
        "key_art_url": "",
        "game_name": "Jak and Daxter: The Precursor Legacy",
        "igdb_name": "Jak and Daxter: The Precursor Legacy",
        "age_rating": "12",
        "rating": [
            "Fantasy Violence",
            "Mild Suggestive Themes"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Racing",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Comedy",
            "Open world"
        ],
        "platforms": [
            "PlayStation 4",
            "PlayStation 2"
        ],
        "storyline": "The opening sequence of the game features Jak and Daxter in a speedboat headed for Misty Island, an area prohibited by their watch over Samos. Upon arriving to the island, Daxter had second thoughts about straying from the village. The two perch on a large skeleton to observe a legion of lurkers crowded around two dark figures, Gol and Maia, who were commanding the lurkers to \"deal harshly with anyone who strays from the village,\" and to search for any precursor artifacts and eco near Sandover Village.[4] After the secret observation, Jak and Daxter continue searching the island. Daxter trips on a dark eco canister which he tosses to Jak after expressing his dislike for the item, and as Jak caught the object it lit up. Shortly afterwards a bone armor lurker suddenly confronted the two, where Jak threw the dark eco canister at the lurker, killing it, but inadvertently knocked Daxter into a dark eco silo behind him. When Daxter reemerged, he was in the form of an ottsel, and upon realizing the transformation he began to panic.",
        "keywords": [
            "exploration",
            "mascot",
            "backtracking",
            "artificial intelligence",
            "snow",
            "teleportation",
            "silent protagonist",
            "climbing",
            "swimming",
            "day/night cycle",
            "anthropomorphism",
            "world map",
            "voice acting",
            "polygonal 3d",
            "breaking the fourth wall",
            "cameo appearance",
            "descendants of other characters",
            "save point",
            "ice stage",
            "checkpoints",
            "coming of age",
            "moving platforms",
            "destructible environment",
            "temporary invincibility",
            "time paradox",
            "damage over time"
        ],
        "release_date": 2001,
        "entry_point_module": "worlds.jakanddaxter",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-27/worlds_jakanddaxter-1.1.7-py3-none-any.whl#sha256=931eed16da8998e21d7b404c90c2f77094726a50aef8a7ff3b8988f353f40a4b",
        "components": [
            {
                "name": "Jak and Daxter Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 111
    },
    "jigsaw": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Jigsaw",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.jigsaw",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_jigsaw-0.10.0-py3-none-any.whl#sha256=6b12b0d35923e0cdb8888de05278bbd01654806e51a0ca1ce10d1225090b89ef",
        "disk_space_mb": 1
    },
    "k64": {
        "igdb_id": "2713",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1wcz.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1krk.png",
        "key_art_url": "",
        "game_name": "Kirby 64 - The Crystal Shards",
        "igdb_name": "Kirby 64: The Crystal Shards",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Wii",
            "Nintendo 64",
            "Wii U"
        ],
        "storyline": "On the planet of Ripple Star, lives a group of kind and peaceful fairies. The planet itself is protected from danger by the power of the great Crystal, which watches over Ripple Star. This power, however, draws the attention of Dark Matter, who wishes to use the great Crystal for its own evil agenda. Its gigantic mass attacks and searches for the Crystal, blackening the sky and sending the fairies into panic. In response to the threat Dark Matter presents, the queen of Ripple Star orders a fairy named Ribbon to take the Crystal to a safe place. Ribbon tries to fly away with the Crystal in tow, but is stopped by three orbs sent by Dark Matter. The Crystal shatters into 74 shards, scattered throughout several planets, and Ribbon crashes onto Planet Popstar. Kirby finds one shard and gives it to Ribbon, whereupon the two set out to find the others. Once Kirby and his friends collect every Crystal Shard and defeat Miracle Matter, Dark Matter flees Ripple Star and explodes. The victory is cut short, however, as the Crystal detects a powerful presence of Dark Matter energy within the Fairy Queen and expels it from her, manifesting over the planet to create Dark Star. Kirby and his friends infiltrate Dark Star, and King Dedede launches them up to challenge 02. Kirby and Ribbon, armed with their Shard Gun, destroyed 02 and the Dark Star.",
        "keywords": [
            "minigames",
            "mascot",
            "2.5d",
            "side-scrolling",
            "fairy",
            "multiple endings",
            "kid friendly",
            "silent protagonist",
            "anthropomorphism",
            "polygonal 3d",
            "melee",
            "moving platforms",
            "shape-shifting",
            "auto-scrolling levels",
            "fireworks",
            "retroachievements"
        ],
        "release_date": 2000,
        "entry_point_module": "worlds.k64",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_k64-0.4.0-py3-none-any.whl#sha256=9d7e9b583bed1699228bb546f408cc7af5f5330b11af079ae7a4481e56834dd6",
        "disk_space_kb": 54
    },
    "kdl3": {
        "igdb_id": "3720",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cocikz.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1kr4.png",
        "key_art_url": "",
        "game_name": "Kirby's Dream Land 3",
        "igdb_name": "Kirby's Dream Land 3",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Super Nintendo Entertainment System",
            "Wii",
            "Wii U",
            "Super Famicom"
        ],
        "storyline": "",
        "keywords": [
            "mascot",
            "side-scrolling",
            "melee",
            "shape-shifting",
            "retroachievements"
        ],
        "release_date": 1997,
        "entry_point_module": "worlds.kdl3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_kdl3-0.0.1-py3-none-any.whl#sha256=594371a81e6ef977b1eca1724192ea26403fe657a8a906926ef4ae47305ff271",
        "disk_space_kb": 104
    },
    "kh1": {
        "igdb_id": "1219",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co30zf.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ndukilf3lsqrhnntwc6w.png",
        "key_art_url": "",
        "game_name": "Kingdom Hearts",
        "igdb_name": "Kingdom Hearts",
        "age_rating": "7",
        "rating": [
            "Violence",
            "Cartoon Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Comedy"
        ],
        "platforms": [
            "PlayStation 2"
        ],
        "storyline": "When his world is destroyed and his friends mysteriously disappear, a young boy named Sora is thrust into a quest to find his missing friends and prevent the armies of darkness from destroying many other worlds. During his quest, he meets many characters from classic Disney films and a handful from the Final Fantasy video game series.",
        "keywords": [
            "pirates",
            "minigames",
            "summoning support",
            "death",
            "action-adventure",
            "backtracking",
            "multiple endings",
            "princess",
            "swimming",
            "sword & sorcery",
            "anthropomorphism",
            "alternate costumes",
            "leveling up",
            "voice acting",
            "cat",
            "polygonal 3d",
            "damsel in distress",
            "party system",
            "save point",
            "potion",
            "melee",
            "real-time combat",
            "underwater gameplay",
            "a.i. companion",
            "stat tracking",
            "unbeatable enemies",
            "destructible environment",
            "villain",
            "recurring boss",
            "water level",
            "plot twist",
            "gliding"
        ],
        "release_date": 2002,
        "entry_point_module": "worlds.kh1",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_kh1-1.0.2-py3-none-any.whl#sha256=e7fd855f800ad7a831f6191d2884ed15a6bc711cc2d94f8af3d8bb02ea119022",
        "components": [
            {
                "name": "KH1 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 74
    },
    "kh2": {
        "igdb_id": "1221",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co30t1.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/jejzoffj4addmz0kff4y.png",
        "key_art_url": "",
        "game_name": "Kingdom Hearts 2",
        "igdb_name": "Kingdom Hearts II",
        "age_rating": "12",
        "rating": [
            "Mild Blood",
            "Violence",
            "Use of Alcohol"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "PlayStation 2"
        ],
        "storyline": "One year after the events of Kingdom Hearts: Chain of Memories, Sora, Donald and Goofy awaken in Twilight Town. Bent on the quest to find Riku and King Mickey Mouse, the three begin their journey. However, they soon discover that while they have been asleep, the Heartless are back. Not only that, but new enemies also showed up during their absence. Sora, Donald and Goofy set off on a quest to rid the world of the Heartless once more, uncovering the many secrets that linger about Ansem and the mysterious Organization XIII.",
        "keywords": [],
        "release_date": 2005,
        "entry_point_module": "worlds.kh2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-27/worlds_kh2-2.0.0-py3-none-any.whl#sha256=627057e78c9863f43e21b01e2e59d9237d9c000b958266f4d4116485de54fe2c",
        "components": [
            {
                "name": "KH2 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 297
    },
    "kh3": {
        "igdb_id": "306474",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cocb25.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar305a.png",
        "key_art_url": "",
        "game_name": "Kingdom Hearts III",
        "igdb_name": "Kingdom Hearts III + Re Mind",
        "age_rating": "12",
        "rating": [
            "Alcohol Reference",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Hack and slash/Beat 'em up",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Drama",
            "Kids"
        ],
        "platforms": [
            "Xbox Series X|S",
            "Nintendo Switch 2",
            "PC (Microsoft Windows)",
            "PlayStation 5"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2021,
        "entry_point_module": "worlds.kh3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_kh3-2.2.0-py3-none-any.whl#sha256=4614cd9bb7961d38efc92bb2db203cb814f92a107e8765ef5a23d9ad8245417c",
        "components": [
            {
                "name": "KH3 Client",
                "type": "client"
            },
            {
                "name": "KH3 YAML Creator",
                "type": "tool",
                "description": "Create, import and export KH3 player options with a native editor."
            },
            {
                "name": "KH3 Pak Generator",
                "type": "tool",
                "description": "Generate KH3 player .pak files from a KH3 seed file or generated AP zip."
            }
        ],
        "disk_space_kb": 757
    },
    "kindergarten_2": {
        "igdb_id": "118637",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2vk4.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arpoz.png",
        "key_art_url": "",
        "game_name": "Kindergarten 2",
        "igdb_name": "Kindergarten 2",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Adventure",
            "Indie"
        ],
        "themes": [],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2019,
        "entry_point_module": "worlds.kindergarten_2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_kindergarten_2-1.0.0-py3-none-any.whl#sha256=5a3e1e279d13bbd5e0f5d6283ca2facf44b89b0631c8fe7ae1fb3b9148babc62",
        "disk_space_mb": 1
    },
    "ladx": {
        "igdb_id": "1027",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4o47.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1kl1.png",
        "key_art_url": "",
        "game_name": "Links Awakening DX",
        "igdb_name": "The Legend of Zelda: Link's Awakening DX",
        "age_rating": "7",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Game Boy Color",
            "Nintendo 3DS"
        ],
        "storyline": "After the events of A Link to the Past, the hero Link travels by ship to other countries to train for further threats. After being attacked at sea, Link's ship sinks and he finds himself stranded on Koholint Island. He awakens to see a beautiful woman looking down at him and soon learns the island has a giant egg on top of a mountain that the Wind Fish inhabits deep inside. Link is told to awaken the wind fish and all will be answered, so he sets out on another quest.",
        "keywords": [
            "magic",
            "mascot",
            "fishing",
            "death",
            "maze",
            "action-adventure",
            "fairy",
            "backtracking",
            "undead",
            "campaign",
            "princess",
            "pixel art",
            "easter egg",
            "silent protagonist",
            "sword & sorcery",
            "darkness",
            "digital distribution",
            "monkey",
            "world map",
            "human",
            "bow and arrow",
            "breaking the fourth wall",
            "disorientation zone",
            "side quests",
            "potion",
            "real-time combat",
            "walking through walls",
            "moving platforms",
            "tentacles",
            "fetch quests",
            "status effects",
            "another world"
        ],
        "release_date": 1998,
        "entry_point_module": "worlds.ladx",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-27/worlds_ladx-2.0.2-py3-none-any.whl#sha256=0011c49ce2de5f6cef76a0891989306222320ea1f9262ec0f7d103877b6a3a23",
        "components": [
            {
                "name": "Links Awakening DX Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 357
    },
    "ladx_beta": {
        "igdb_id": "1028",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3nnt.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar6dmu.png",
        "key_art_url": "",
        "game_name": "Links Awakening DX Beta",
        "igdb_name": "The Legend of Zelda: Link's Awakening",
        "age_rating": "E",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Game Boy"
        ],
        "storyline": "After the events of A Link to the Past, the hero Link travels by ship to other countries to train for further threats. After being attacked at sea, Link's ship sinks and he finds himself stranded on Koholint Island. He awakens to see a beautiful woman looking down at him and soon learns the island has a giant egg on top of a mountain that the Wind Fish inhabits deep inside. Link is told to awaken the wind fish and all will be answered, so he sets out on another quest.",
        "keywords": [
            "magic",
            "mascot",
            "death",
            "maze",
            "action-adventure",
            "backtracking",
            "undead",
            "campaign",
            "princess",
            "pixel art",
            "amnesia",
            "silent protagonist",
            "sword & sorcery",
            "darkness",
            "monkey",
            "human",
            "shopping",
            "bow and arrow",
            "breaking the fourth wall",
            "disorientation zone",
            "side quests",
            "grapple",
            "real-time combat",
            "moving platforms",
            "tentacles",
            "fetch quests",
            "kidnapping",
            "poisoning",
            "another world",
            "damage over time",
            "monomyth",
            "bees"
        ],
        "release_date": 1993,
        "entry_point_module": "worlds.ladx_beta",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_ladx_beta-14.1.2-py3-none-any.whl#sha256=9da62d1f3fc51b0b717ee01c641c1e35b927dbb60a0e6c049bb38250618638a2",
        "components": [
            {
                "name": "Links Awakening DX Beta Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 514
    },
    "landstalker": {
        "igdb_id": "15072",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2kb9.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar30jm.png",
        "key_art_url": "",
        "game_name": "Landstalker - The Treasures of King Nole",
        "igdb_name": "Landstalker",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Sandbox"
        ],
        "platforms": [
            "Linux",
            "Wii",
            "Sega Mega Drive/Genesis",
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "",
        "keywords": [
            "action-adventure",
            "fairy",
            "leveling up",
            "real-time combat"
        ],
        "release_date": 1992,
        "entry_point_module": "worlds.landstalker",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_landstalker-1.8.7-py3-none-any.whl#sha256=e159a2cadb29bbb6bd71fbe3ab11dcfef53252fa9cde0720e4be52f9e343f5c7",
        "disk_space_mb": 1
    },
    "lego_star_wars_tcs": {
        "igdb_id": "2682",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1qrr.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arp30.png",
        "key_art_url": "",
        "game_name": "Lego Star Wars: The Complete Saga",
        "igdb_name": "LEGO Star Wars: The Complete Saga",
        "age_rating": "3",
        "rating": [
            "Fantasy Violence",
            "Crude Humor",
            "Cartoon Violence",
            "Animated Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Comedy",
            "Kids"
        ],
        "platforms": [
            "PlayStation 3",
            "Wii",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac",
            "Xbox 360"
        ],
        "storyline": "The game retells the story of the six-film Skywalker Saga through comedic, dialogue-free cutscenes rendered in Lego form. Its levels span the full arc of the saga, beginning with the Trade Federation's blockade and negotiations above the planet Naboo and continuing through to the Rebel assault on the second Death Star near the forest moon of Endor. Along the way, players step into the roles of the saga's many heroes and villains as the conflict between the galaxy's factions unfolds.",
        "keywords": [
            "aliens",
            "ghosts",
            "gravity",
            "robots",
            "flight",
            "multiple protagonists",
            "achievements",
            "princess",
            "kid friendly",
            "snow",
            "explosion",
            "alternate costumes",
            "customizable characters",
            "polygonal 3d",
            "shopping",
            "melee",
            "grapple",
            "liberation",
            "rpg elements",
            "destructible environment",
            "villain"
        ],
        "release_date": 2007,
        "entry_point_module": "worlds.lego_star_wars_tcs",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_lego_star_wars_tcs-2.0.1-py3-none-any.whl#sha256=ca45e23da3fe8708239965d58d419e45223a43f57e1f734a7aae5b289ef645b9",
        "components": [
            {
                "name": "Lego Star Wars: The Complete Saga Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 503
    },
    "lethal_company": {
        "igdb_id": "212089",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5ive.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1rug.png",
        "key_art_url": "",
        "game_name": "Lethal Company",
        "igdb_name": "Lethal Company",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Indie"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Horror",
            "Comedy"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "You are a contracted worker for the Company. Your job is to collect scrap from abandoned, industrialized moons to meet the Company's profit quota. You can use the cash you earn to travel to new moons with higher risks and rewards--or you can buy fancy suits and decorations for your ship. Experience nature, scanning any creature you find to add them to your bestiary. Explore the wondrous outdoors and rummage through their derelict, steel and concrete underbellies. Just never miss the quota.",
        "keywords": [
            "aliens",
            "exploration",
            "monsters"
        ],
        "release_date": 2023,
        "entry_point_module": "worlds.lethal_company",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_lethal_company-0.8.0-py3-none-any.whl#sha256=cfe555c3cebcca40fa2d205fea61dd12b105a7cde33c9dd41cc3a9e5e4531737",
        "disk_space_kb": 34
    },
    "lingo": {
        "igdb_id": "189169",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5iy5.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1f1q.png",
        "key_art_url": "",
        "game_name": "Lingo",
        "igdb_name": "Lingo",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Puzzle",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Open world"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "",
        "keywords": [
            "exploration",
            "3d"
        ],
        "release_date": 2021,
        "entry_point_module": "worlds.lingo",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_lingo-5.0.0-py3-none-any.whl#sha256=18135dc288ae8506fa86d1a498785385bbacd4ed63d95b274790ff153d7d0824",
        "disk_space_kb": 135
    },
    "lufia2ac": {
        "igdb_id": "1178",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co9mg3.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Lufia II Ancient Cave",
        "igdb_name": "Lufia II: Rise of the Sinistrals",
        "age_rating": "E",
        "rating": [
            "Mild Animated Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Puzzle",
            "Role-playing (RPG)"
        ],
        "themes": [
            "Fantasy"
        ],
        "platforms": [
            "Super Nintendo Entertainment System",
            "Super Famicom"
        ],
        "storyline": "",
        "keywords": [
            "retroachievements"
        ],
        "release_date": 1995,
        "entry_point_module": "worlds.lufia2ac",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_lufia2ac-0.0.1-py3-none-any.whl#sha256=29bf8d14adfa804eea995cb52583ceb073be2a2647ecd857ea00d463675703ac",
        "disk_space_kb": 58
    },
    "luigismansion": {
        "igdb_id": "2485",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1wr1.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3fnc.png",
        "key_art_url": "",
        "game_name": "Luigi's Mansion",
        "igdb_name": "Luigi's Mansion",
        "age_rating": "E",
        "rating": [],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Adventure"
        ],
        "themes": [
            "Action",
            "Horror",
            "Comedy"
        ],
        "platforms": [
            "Nintendo GameCube"
        ],
        "storyline": "One day, Luigi received an unexpected message: You've won a huge mansion! Naturally, He[sic] got very excited and called his brother, Mario. \"Mario? It's me, Luigi. I won myself a big mansion! Meet me there and we'll celebrate, what do you say?\"\n\nLuigi tried to follow the map to his new mansion, but the night was dark, and he became hopelessly lost in an eerie forest along the way. Finally, he came upon a gloomy mansion on the edge of the woods. According to the map, this mansion seemed to be the one Luigi was looking for. As soon as Luigi set foot in the mansion, he started to feel nervous. Mario, who should have arrived first, was nowhere to be seen. Not only that, but there were ghosts in the mansion!\n\nSuddenly, a ghost lunged at Luigi! \"Mario! Help meee!\" That's when a strange old man with a vacuum cleaner on his back appeared out of nowhere! This strange fellow managed to rescue Luigi from the ghosts, then the two of them escaped...\n\nIt just so happened that the old man, Professor Elvin Gadd, who lived near the house, was researching his favorite subject, ghosts. Luigi told Professor E. Gadd that his brother Mario was missing, so the Professor decided to give Luigi two inventions that would help him search for his brother.\n\nLuigi's not exactly known for his bravery. Can he get rid of all the prank-loving ghosts and find Mario?",
        "keywords": [
            "ghosts",
            "3d",
            "death",
            "action-adventure",
            "darkness",
            "polygonal 3d",
            "descendants of other characters",
            "save point",
            "interconnected-world"
        ],
        "release_date": 2001,
        "entry_point_module": "worlds.luigismansion",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_luigismansion-0.6.4-py3-none-any.whl#sha256=7dc738d77f081e0a3daf597e79e5d310c67e0b2e7a5a062dbd2dd5f62aa210b1",
        "components": [
            {
                "name": "Luigi's Mansion Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 238
    },
    "lunacid": {
        "igdb_id": "192291",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7cdv.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1i8t.png",
        "key_art_url": "",
        "game_name": "Lunacid",
        "igdb_name": "Lunacid",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Horror",
            "Open world"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "Long ago a great beast arose from the sea and covered the earth in a poison fog. Now those deemed undesirable are thrown into a great well, which has become a pit of chaos and disease. You awaken in a moonlit subterranean world, having been thrown into the Great Well for crimes unknown. The only way out is to go further down and confront the sleeping old one below. On the way there will be many creatures and secrets to discover.",
        "keywords": [],
        "release_date": 2023,
        "entry_point_module": "worlds.lunacid",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_lunacid-0.0.1-py3-none-any.whl#sha256=048212ab1a23f59a9b1335f75d9152c6513e41c1aa9e0ee1c79e49da338452f7",
        "disk_space_kb": 4795
    },
    "madou": {
        "igdb_id": "110397",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co40d9.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Madou Monogatari Hanamaru Daiyouchienji",
        "igdb_name": "Madou Monogatari: Hanamaru Daiyouchienji",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Third person",
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)"
        ],
        "themes": [
            "Fantasy"
        ],
        "platforms": [
            "Satellaview",
            "Super Famicom"
        ],
        "storyline": "Arle Nadja is 5 years old and is attending kindergarten, and it's final exam time. But in order to take her final exam, she needs to locate a Final Exam Certificate... In the meantime, a letter arrives which speaks of eight magical gems. Find all eight and take them to the Wizard's Mountain, and you will be granted one wish. Arle decides to search for the gems and wish for her final exam certificate, and along the way she'll have to fight off a gang of local bullies and other various characters you may recognize from the Puyo Puyo series of games!",
        "keywords": [],
        "release_date": 1995,
        "entry_point_module": "worlds.madou",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_madou-1.0.7-py3-none-any.whl#sha256=a1c256d2c16928e967177ded48ee86ea895e7fe326bcdc91b09b9c85a5fc0bcf",
        "disk_space_kb": 48
    },
    "mario_kart_double_dash": {
        "igdb_id": "2344",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7ndu.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3k91.png",
        "key_art_url": "",
        "game_name": "Mario Kart Double Dash",
        "igdb_name": "Mario Kart: Double Dash!!",
        "age_rating": "3",
        "rating": [
            "Mild Cartoon Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Racing",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Kids"
        ],
        "platforms": [
            "Nintendo GameCube"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2003,
        "entry_point_module": "worlds.mario_kart_double_dash",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_mario_kart_double_dash-1.0.1-py3-none-any.whl#sha256=c1467fa0e607204904a14935b7d8213d338526b9576c7171c2e011a7222902bd",
        "components": [
            {
                "name": "Mario Kart Double Dash Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "marioland2": {
        "igdb_id": "1071",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7gxg.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar4079.png",
        "game_name": "Super Mario Land 2",
        "igdb_name": "Super Mario Land 2: 6 Golden Coins",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Nintendo 3DS",
            "Game Boy"
        ],
        "storyline": "Danger! Danger!\n\nWhile I was away crusading against the mystery alien Tatanga in Sarasa Land, an evil creep took over my castle and put the people of Mario Land under his control with a magic spell. This intruder goes by the name of Wario. He mimics my appearance, and has tried to steal my castle many times. It seems he has succeeded this time.\n\nWario has scattered the 6 Golden Coins from my castle all over Mario Land. These Golden Coins are guarded by those under Wario's spell. Without these coins, we can't get into the castle to deal with Wario. We must collect the 6 coins, attack Wario in the castle, and save everybody!\n\nIt\u2019s time to set out on our mission!!",
        "keywords": [
            "turtle"
        ],
        "release_date": 1992,
        "entry_point_module": "worlds.marioland2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_marioland2-0.0.1-py3-none-any.whl#sha256=0886083c960a31ec97124b65698e680870b59bd5029349be3fb2e04b1280c6cf",
        "disk_space_kb": 46
    },
    "megamix": {
        "igdb_id": "120278",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coa4vr.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/araan.png",
        "key_art_url": "",
        "game_name": "Hatsune Miku Project Diva Mega Mix+",
        "igdb_name": "Hatsune Miku: Project Diva Mega Mix",
        "age_rating": "12",
        "rating": [
            "Blood",
            "Sexual Themes",
            "Violence"
        ],
        "player_perspectives": [
            "Third person",
            "Side view"
        ],
        "genres": [
            "Music",
            "Arcade"
        ],
        "themes": [],
        "platforms": [
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2020,
        "entry_point_module": "worlds.megamix",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_megamix-1.5.4-py3-none-any.whl#sha256=57f18ff97ee5d754e46aaf04c64be9c6a33006686e5e684b63c8bc37206f949e",
        "components": [
            {
                "name": "Mega Mix JSON Generator",
                "type": "adjuster"
            }
        ],
        "disk_space_kb": 45
    },
    "melee": {
        "igdb_id": "1627",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co21yv.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar2205.png",
        "key_art_url": "",
        "game_name": "Super Smash Bros. Melee",
        "igdb_name": "Super Smash Bros. Melee",
        "age_rating": "3",
        "rating": [
            "Comic Mischief",
            "Mild Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Fighting",
            "Platform"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Nintendo GameCube"
        ],
        "storyline": "",
        "keywords": [
            "mascot",
            "archery",
            "retroachievements"
        ],
        "release_date": 2001,
        "entry_point_module": "worlds.melee",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_melee-2.0.1-py3-none-any.whl#sha256=56f92fa763e7a087b256accd8cf78be962dd55637844f97c9a4342e0c1900675",
        "components": [
            {
                "name": "Super Smash Bros. Melee Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 73
    },
    "meritous": {
        "igdb_id": "78479",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/zkameytcg0na8alfswsp.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Meritous",
        "igdb_name": "Meritous",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)"
        ],
        "themes": [],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2008,
        "entry_point_module": "worlds.meritous",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_meritous-1.0.0-py3-none-any.whl#sha256=33355a4871c7e9d2afcdcc668e207063a78fa16a08471d4767f6e2feca26c2a8",
        "disk_space_mb": 1
    },
    "messenger": {
        "igdb_id": "71628",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob1th.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/iveud3ofup2sukkri0pc.png",
        "key_art_url": "",
        "game_name": "The Messenger",
        "igdb_name": "The Messenger",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence",
            "Language",
            "Crude Humor"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "In a village of ninjas, an ancient prophecy foretells that a \"Western Hero\" will one day arrive to save them from the demons that plague the land. When the Demon King attacks, the promised hero appears and repels him, then entrusts a young ninja with a sacred scroll \u2014 naming him the Messenger and charging him to carry it east, to the top of a distant mountain. Aided along the way by a mysterious blue-robed shopkeeper, the Messenger sets out across a perilous world, his simple delivery gradually drawing him into a far greater struggle that spans centuries and bends time itself.",
        "keywords": [
            "retro",
            "2d",
            "metroidvania",
            "difficult"
        ],
        "release_date": 2018,
        "entry_point_module": "worlds.messenger",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_messenger-0.16.0-py3-none-any.whl#sha256=da3348f541bfec0a6f1542b054237b641e7384ad9762ec8a604ff24b83ead0ad",
        "components": [
            {
                "name": "The Messenger",
                "type": "client",
                "description": "Launch The Messenger.\nInstalls and checks for updates for the randomizer."
            }
        ],
        "disk_space_kb": 87
    },
    "metroidfusion": {
        "igdb_id": "1104",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3w49.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1vh6.png",
        "key_art_url": "",
        "game_name": "Metroid Fusion",
        "igdb_name": "Metroid Fusion",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence",
            "Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "Nintendo 3DS",
            "Wii U",
            "Game Boy Advance"
        ],
        "storyline": "The game begins with Samus Aran acting as a bodyguard for the Biologic's research team on planet SR388. Eventually, a Hornoad confronts them and is killed by Samus. However, a globular yellow organism (an X) emerges from the Hornoad as it is destroyed and enters Samus's body.\nFeeling no initial effects, Samus continues escorting the researchers and completes the assignment. On the way back to the laboratory, however, Samus loses consciousness, and her gunship crashes into an asteroid belt. The ship's emergency systems automatically ejected Samus' escape pod, saving her from the crash, but her gunship is completely destroyed. Samus is quickly attended to by a medical crew, who discover that the creature that entered her body on SR388 was actually a parasitic organism that they soon named X.\n\nSamus Infected 2\nSamus, infected by the X Parasites.\nThe organic components of Samus's Power Suit had become so integrated with her system that it could not be removed while she was unconscious. Large portions of her infected suit had to be surgically removed, dramatically altering its appearance. However, the X in Samus's central nervous system were too embedded to be removed safely; Samus's chances of survival were lower than one percent.\nMetroids are the only known predator of the X; however, since Samus destroyed all the Metroids on SR388 in a previous mission, the X were able to multiply unchecked. Seeing this as the key to curing her, doctors proposed using a Metroid cell from Samus' dead Baby Metroid to make an anti-X vaccine. Apparently, the Federation had managed to preserve a cell culture from the Baby that saved Samus while she was on Zebes a second time. The serum was prepared and injected without delay, completely eradicating the X. There were, however, two side effects: Samus could no longer be hurt by normal X and could even absorb them to replenish health and ammunition, but she also inherited the Metroids' vulnerability to cold.\n\nUpon recovering, Samus is sent to investigate an explosion on the Biologic Space Laboratories research station, where the specimens from SR388 and the infected pieces of her Power Suit are being held. Once she arrives at the station, Samus immediately heads to the Quarantine Bay, where she encounters and kills a Hornoad that has been infected by an X parasite. Samus speaks with her new gunship's computer (whom she has named \"Adam\", as it reminds her of a former CO) and learns that the specimens brought back by the field team have become infected by the X. The computer also reveals that the X can use the DNA of its prey to create a perfect copy, meaning any organic life on the station may also be infected.\n\nSA-X 1\nThe SA-X.\nAs she continues to explore the station, Samus discovers that the X have used the infected portions of her Power Suit to create a copy of Samus herself, dubbed the SA-X (or Samus Aran-X). Since the SA-X arose from Samus's fully-upgraded Power Suit, it has all of her powered-up abilities, as evidenced by it using a Power Bomb to escape the Quarantine Bay. By exploding the bomb, the SA-X also destroyed the capsules holding the X specimens, releasing them all into the station. Well into her investigation of the station, Samus stumbles upon the facility's Restricted Lab. Here, she finds dozens of infant Metroids and several more Metroids in various stages of maturity, all in stasis; these were the results of a cloning project of which Samus was not previously aware. Shortly after Samus discovers them, the SA-X attempts to destroy its predators, but its plan backfires: the Metroids break free and the emergency fail-safes are activated as a result. Samus barely escapes before the lab locks down completely and is jettisoned from the station, exploding over SR388.\nAfter the incident at the Restricted Lab, Samus speaks with her ship's computer, who is angry about the discovery and subsequent destruction of the Metroids. The computer explains that the Federation had been secretly working on a Metroid breeding program, for \"peaceful applications\". The computer reveals that the station's SRX environment, a replica of the SR388 ecosystem, was ideal for raising Alpha, Gamma, Zeta, and even Omega Metroids. The research uncovered techniques for rapid growth, allowing an infant grow into an Omega Metroid in mere days. Unfortunately, the SA-X had been tracking Samus down and followed her to the lab's location. Much to Samus's surprise, the computer also mentions that the SA-X has been reproducing asexually and there are no fewer than 10 aboard the station.\n\nLater, the computer tells Samus that she has caused enough damage and instructs her to leave the rest of the investigation to the Federation. Apparently, the Federation has taken an interest in the X and SA-X and believe that this life-form has endless applications. Samus, having seen the SA-X's destructive capabilities firsthand, is strongly against this. She is convinced that the X will overwhelm the Federation troops as soon as they land, absorbing their powers and knowledge in the process. If this happens, they could easily spread throughout the galaxy and \"galactic civilization will end.\"\n\nAs an alternative, Samus decides to activate the station's self-destruct mechanism in order to destroy the X, risking her own life in the process. However, her ship's computer has locked Samus in a Navigation Room, as the Federation has ordered it to keep her confined until their arrival. Desperate, Samus yells at the computer: \"Don't let them do this. Can't you see what will happen, Adam?\" Puzzled at the use of the name, the computer inquires as to who this Adam was. Samus reveals that he had been her previous commanding officer and had died saving her life. Apparently moved by Samus's revelation, the computer agrees with the plan, and suggests that if Samus were to alter the station's orbit, then she might be able to include the planet in the explosion, thus ensuring the destruction of the X on planet SR388 as well as those on the station. At this point, Samus realizes that her ship's computer truly is Adam Malkovich, whose personality had been uploaded to a computer prior to his death.\n\nSamus hurries to the Operations Room, where she is confronted by an SA-X. She manages to defeat it, but its Core-X escapes before she can absorb it. Ignoring its escape, Samus initiates the self-destruct sequence and hurries back to her ship. However, she finds the docking bay in ruins and her ship gone. Before she can react to the situation, an Omega Metroid appears, apparently having escaped from the Restricted Lab before its destruction and grown to full size in record time. Samus possesses no weapon capable of damaging the Metroid, and a single swipe of its claw reduces her energy reserves to one unit. As the Omega Metroid prepares to finish her off, the SA-X returns, and attacks the Metroid with its Ice Beam, injuring it. However, it was greatly weakened from its fight with Samus and is quickly defeated by the Metroid. This time, the Core-X hovers over Samus, allowing her to absorb it and obtain the \"Unnamed Suit\" as well as the Ice Beam and restoring her genetic condition to its pre-vaccine state. Using her regained abilities, Samus fights and kills the Omega Metroid after a fierce struggle. After the battle, Samus's ship reenters the bay, having been piloted by the computer, Adam, and the same Etecoons and Dachoras she saved on the previous mission to Zebes and later on the Habitation Deck.\n\nAs Samus leaves the station, it is shown crashing into SR388, destroying both the station and the planet, ridding the universe of the X forever.\n\nReflecting on her actions, Samus doubts people will understand why she destroyed the X, nor will they realize the danger that was barely averted. Samus believes she will be held responsible for defying the Federation, but Adam comforts her, telling her: \"Do not worry. One of them will understand. One of them must.\" A final reflection, Samus goes on to say: \"we are all bound by our experiences. They are the limits of our consciousness. But in the end, the human soul will ever reach for the truth... This is what Adam taught me.\"",
        "keywords": [
            "aliens",
            "pirates",
            "exploration",
            "gravity",
            "metroidvania",
            "death",
            "robots",
            "spaceship",
            "female protagonist",
            "action-adventure",
            "side-scrolling",
            "backtracking",
            "time limit",
            "traps",
            "pixel art",
            "easter egg",
            "wall jump",
            "darkness",
            "explosion",
            "countdown timer",
            "alternate costumes",
            "human",
            "upgradeable weapons",
            "breaking the fourth wall",
            "save point",
            "ice stage",
            "melee",
            "underwater gameplay",
            "instant kill",
            "secret area",
            "unbeatable enemies",
            "self-referential humor",
            "rpg elements",
            "violent plants",
            "villain",
            "recurring boss",
            "speedrun",
            "plot twist",
            "completion percentage",
            "ambient music",
            "falling object",
            "foreshadowing",
            "hidden room",
            "isolation"
        ],
        "release_date": 2002,
        "entry_point_module": "worlds.metroidfusion",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_metroidfusion-1.23.3-py3-none-any.whl#sha256=463f60ba35a99897e73989f5bb3e190927f71b5fede5f4a084a9ef04dc69057d",
        "disk_space_kb": 445
    },
    "metroidprime": {
        "igdb_id": "1105",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3w4w.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ldmc7gvchecxihaozbqm.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3qxy.png",
        "game_name": "Metroid Prime",
        "igdb_name": "Metroid Prime",
        "age_rating": "12",
        "rating": [
            "Violence"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Open world"
        ],
        "platforms": [
            "Nintendo GameCube"
        ],
        "storyline": "After receiving a distress signal from a Space Pirate frigate in orbit, bounty hunter Samus Aran boards the vessel and discovers the Pirates have been conducting biological experiments. When the frigate is destroyed, Samus pursues her nemesis Ridley to the surface of the planet Tallon IV, where she uncovers the remains of the Chozo civilization and the source of a toxic substance called Phazon that is corrupting the planet's ecosystem.",
        "keywords": [
            "aliens",
            "pirates",
            "ghosts",
            "exploration",
            "bloody",
            "gravity",
            "metroidvania",
            "death",
            "spaceship",
            "female protagonist",
            "action-adventure",
            "backtracking",
            "time limit",
            "multiple endings",
            "artificial intelligence",
            "snow",
            "explosion",
            "countdown timer",
            "world map",
            "polygonal 3d",
            "damsel in distress",
            "upgradeable weapons",
            "save point",
            "ice stage",
            "falling damage",
            "unstable platforms",
            "auto-aim",
            "grapple",
            "real-time combat",
            "underwater gameplay",
            "difficulty level",
            "mercenary",
            "violent plants",
            "moving platforms",
            "sequence breaking",
            "shape-shifting",
            "tentacles",
            "speedrun",
            "boss assistance",
            "fetch quests",
            "completion percentage",
            "linear gameplay",
            "meme origin",
            "ambient music",
            "foreshadowing",
            "isolation",
            "retroachievements"
        ],
        "release_date": 2002,
        "entry_point_module": "worlds.metroidprime",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_metroidprime-0.5.4-py3-none-any.whl#sha256=d5caa10e11d9d263c1694ffd8bfa185a9caa8cf3f072113dfbb6836f92e4748b",
        "components": [
            {
                "name": "Metroid Prime Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "minecraft": {
        "igdb_id": "121",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coa77e.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar5fs7.png",
        "key_art_url": "",
        "game_name": "Minecraft",
        "igdb_name": "Minecraft: Java Edition",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "First person",
            "Third person",
            "Virtual Reality"
        ],
        "genres": [
            "Simulator",
            "Adventure"
        ],
        "themes": [
            "Fantasy",
            "Survival",
            "Sandbox",
            "Kids",
            "Open world"
        ],
        "platforms": [
            "Linux",
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "Minecraft: Java Edition (previously known as Minecraft) is the original version of Minecraft, developed by Mojang Studios for Windows, macOS, and Linux. Notch began development on May 10, 2009, publicly releasing Minecraft on May 17, 2009. The full release of the game was on November 18, 2011, at MINECON 2011.",
        "keywords": [
            "monsters",
            "animals",
            "3d",
            "fishing",
            "crafting",
            "death",
            "horse",
            "archery",
            "action-adventure",
            "witches",
            "bird",
            "achievements",
            "traps",
            "snow",
            "wolf",
            "dog",
            "swimming",
            "day/night cycle",
            "darkness",
            "explosion",
            "digital distribution",
            "spider",
            "cat",
            "polygonal 3d",
            "bow and arrow",
            "loot gathering",
            "skeletons",
            "deliberately retro",
            "falling damage",
            "potion",
            "real-time combat",
            "difficulty level",
            "rpg elements",
            "sleeping",
            "meme origin",
            "poisoning",
            "fire manipulation",
            "status effects",
            "bees"
        ],
        "release_date": 2011,
        "entry_point_module": "worlds.minecraft",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_minecraft-0.1.7-py3-none-any.whl#sha256=f3114fb0025ba59bcc9d11472e7134f0502647dfa506acec5204be036c62730b",
        "components": [
            {
                "name": "Minecraft Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "mk64": {
        "igdb_id": "2342",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co67hm.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar406h.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar406i.png",
        "game_name": "Mario Kart 64",
        "igdb_name": "Mario Kart 64",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Racing",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Kids",
            "Party"
        ],
        "platforms": [
            "Wii",
            "Nintendo 64",
            "Wii U"
        ],
        "storyline": "",
        "keywords": [
            "princess",
            "artificial intelligence",
            "snow",
            "sequel",
            "bats",
            "turtle",
            "explosion",
            "anthropomorphism",
            "monkey",
            "polygonal 3d",
            "ice stage",
            "difficulty level",
            "temporary invincibility",
            "time trials",
            "falling object",
            "retroachievements"
        ],
        "release_date": 1996,
        "entry_point_module": "worlds.mk64",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_mk64-0.2.7-py3-none-any.whl#sha256=a9dc1b5c21226f86afba4f77c6cdc80335d469f518a9b8c3e06888a8c92576b1",
        "disk_space_kb": 127
    },
    "mlss": {
        "igdb_id": "3351",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coba9f.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1vh3.png",
        "key_art_url": "",
        "game_name": "Mario & Luigi Superstar Saga",
        "igdb_name": "Mario & Luigi: Superstar Saga",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Comedy"
        ],
        "platforms": [
            "Wii U",
            "Game Boy Advance"
        ],
        "storyline": "",
        "keywords": [
            "ghosts",
            "turn-based",
            "multiple protagonists",
            "undead",
            "princess",
            "giant insects",
            "silent protagonist",
            "turtle",
            "digital distribution",
            "anthropomorphism",
            "shopping",
            "breaking the fourth wall",
            "party system",
            "save point",
            "royalty",
            "self-referential humor",
            "rpg elements",
            "tentacles",
            "fireworks",
            "battle screen"
        ],
        "release_date": 2003,
        "entry_point_module": "worlds.mlss",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_mlss-1.10.2-py3-none-any.whl#sha256=34c518b9289c0ba21403b3d019f49f87c9dfcce8e18a4ad431a6c37f7c21c8b8",
        "disk_space_mb": 1
    },
    "mm2": {
        "igdb_id": "1734",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5572.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1vk8.png",
        "key_art_url": "",
        "game_name": "Mega Man 2",
        "igdb_name": "Mega Man II",
        "age_rating": "7",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "Nintendo 3DS",
            "Game Boy"
        ],
        "storyline": "Even after his crushing defeat at the hands of Mega Man during the events of Mega Man: Dr. Wily's Revenge, Dr. Wily was already planning his next scheme. If he could get his hands on the time machine (named Time Skimmer in the American manual) that was being developed at the Time-Space Research Laboratory (named Chronos Institute in the American manual), he thought he just might be able to change the past.\n\nAfter stealing the time machine, Wily had wanted to set out immediately on a trip across time, but had to put an emergency brake down on his plans when he discovered that the time machine had a serious flaw.\n\nMeanwhile, Dr. Light had been dispatched to the time-space laboratory to investigate. With the help of Rush\u2019s super-sense of smell, he was able to deduce that it was none other than Dr. Wily behind the theft. Having a bad feeling about the incident, Dr. Light quickly called upon Mega Man and Rush to search out Dr. Wily\u2019s whereabouts.",
        "keywords": [
            "mascot",
            "death",
            "robots",
            "flight",
            "side-scrolling",
            "pixel art",
            "sequel",
            "explosion",
            "upgradeable weapons",
            "checkpoints",
            "underwater gameplay",
            "instant kill",
            "difficulty level",
            "moving platforms",
            "conveyor belt",
            "villain",
            "water level",
            "monomyth"
        ],
        "release_date": 1991,
        "entry_point_module": "worlds.mm2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_mm2-0.3.3-py3-none-any.whl#sha256=66ccd91d5fe72ce4a69bc363f67d0a7b8a30666fb85564f5588b33d880217e2a",
        "disk_space_mb": 1
    },
    "mm3": {
        "igdb_id": "1716",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co55ce.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3p52.png",
        "key_art_url": "",
        "game_name": "Mega Man 3",
        "igdb_name": "Mega Man 3",
        "age_rating": "7",
        "rating": [
            "Mild Cartoon Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Platform"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "Arcade",
            "Nintendo 3DS",
            "Wii",
            "Family Computer",
            "Wii U",
            "Nintendo Entertainment System"
        ],
        "storyline": "",
        "keywords": [
            "mascot",
            "death",
            "robots",
            "flight",
            "side-scrolling",
            "pixel art",
            "sequel",
            "darkness",
            "explosion",
            "checkpoints",
            "underwater gameplay",
            "moving platforms",
            "villain",
            "recurring boss",
            "multiple enemy boss fights",
            "falling object",
            "monomyth"
        ],
        "release_date": 1990,
        "entry_point_module": "worlds.mm3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-04/worlds_mm3-0.1.8-py3-none-any.whl#sha256=05334ac7da7127f732b0d68254515a8c67e05bc764931a67a4c920b62c402d14",
        "disk_space_kb": 44
    },
    "mm_recomp": {
        "igdb_id": "1030",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3pah.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3p8m.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3p8l.png",
        "game_name": "Majora's Mask Recompiled",
        "igdb_name": "The Legend of Zelda: Majora's Mask",
        "age_rating": "12",
        "rating": [
            "Animated Violence",
            "Cartoon Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Horror",
            "Open world"
        ],
        "platforms": [
            "Wii",
            "Nintendo 64",
            "64DD",
            "Wii U"
        ],
        "storyline": "After the events of The Legend of Zelda: Ocarina of Time, Link departs on his horse Epona in the Lost Woods and is assaulted by an imp named Skull Kid who dons a mysterious mask, accompanied by the fairies Tael and Tatl. Skull Kid turns Link into a small plant-like creature known as Deku Scrub and takes away his horse and his magical ocarina. Shortly afterward, Tatl joins Link and agrees to help him revert to his native form. A meeting with a wandering mask salesman reveals that the Skull Kid is wearing Majora's Mask, an ancient item used in hexing rituals, which calls forth a menacing moon hovering over the land of Termina. Link has exactly three days to find a way to prevent this from happening.",
        "keywords": [
            "time travel",
            "archery",
            "action-adventure",
            "fairy",
            "sequel",
            "day/night cycle",
            "sword & sorcery",
            "descendants of other characters",
            "sprinting mechanics",
            "auto-aim",
            "shape-shifting",
            "dimension travel",
            "boss assistance",
            "meme origin",
            "living inventory",
            "another world",
            "retroachievements"
        ],
        "release_date": 2000,
        "entry_point_module": "worlds.mm_recomp",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_mm_recomp-0.0.1-py3-none-any.whl#sha256=8753a2755c6f7c1a602c6a3c8ffacaa5f62403c2a069213377bbeb3f752c94a6",
        "disk_space_kb": 42
    },
    "mmbn3": {
        "igdb_id": "1758",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co203k.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1kmf.png",
        "key_art_url": "",
        "game_name": "MegaMan Battle Network 3",
        "igdb_name": "Mega Man Battle Network 3 Blue",
        "age_rating": "7",
        "rating": [
            "Mild Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Real Time Strategy (RTS)",
            "Role-playing (RPG)",
            "Tactical"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "Game Boy Advance"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2002,
        "entry_point_module": "worlds.mmbn3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_mmbn3-0.0.1-py3-none-any.whl#sha256=32224cf897587f6e234ca7d0a453d8f728e3807a635e865d36c4e2f9229586a3",
        "components": [
            {
                "name": "MMBN3 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 113
    },
    "mmx3": {
        "igdb_id": "1743",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co55pa.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar64rj.png",
        "game_name": "Mega Man X3",
        "igdb_name": "Mega Man X3",
        "age_rating": "7",
        "rating": [
            "Animated Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "Super Nintendo Entertainment System",
            "Wii U",
            "New Nintendo 3DS",
            "Legacy Mobile Device",
            "Super Famicom"
        ],
        "storyline": "Zero, who had returned as an irregular hunter, became the commander of the Zero Special Forces Unit and continued to sweep up irregulars together with X, who was active as the commander of the 17th Elite Unit, and other hunters in the unit.\nAt the same time, Dr. Doppler, a scientist-type repliloid, conducted research that revealed the fact that the computer virus \"Sigma Virus\" was the cause of irregularities, developed a special antibody virus, and proposed that it be injected into repliloids. As a result, the number of irregularities decreased. Furthermore, Dr. Doppler declared that he would build \"Doppeltown,\" a peaceful city where humans and replicants could coexist, and he gained the support of both humans and replicants.\nA few months later, however, Doppler and his Repliroids, who had been exposed to the antibody virus mentioned above, rebelled. The Irregular Hunters recognized Doppler and the participants in the rebellion as irregulars, and X and Zero were ordered to go into action.",
        "keywords": [
            "death",
            "robots",
            "run and gun",
            "side-scrolling",
            "multiple protagonists",
            "multiple endings",
            "sequel",
            "wall jump",
            "explosion",
            "upgradeable weapons",
            "checkpoints",
            "underwater gameplay",
            "moving platforms",
            "retroachievements"
        ],
        "release_date": 1995,
        "entry_point_module": "worlds.mmx3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_mmx3-1.5.2-py3-none-any.whl#sha256=5ad2e8e09d81a27db16692f6ff5ed77424c3ee79e67af1b162897ff92d9d5a59",
        "disk_space_mb": 1
    },
    "mmzero3": {
        "igdb_id": "1777",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co204h.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar64t9.png",
        "game_name": "Mega Man Zero 3",
        "igdb_name": "Mega Man Zero 3",
        "age_rating": "3",
        "rating": [
            "Cartoon Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Hack and slash/Beat 'em up"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "Wii U",
            "Game Boy Advance"
        ],
        "storyline": "With Ciel's Resistance he defeated Copy X, the ruler of Neo Arcadia.\nThe terror of the Neo Arcadian regime ended,\nbut the energy shortage remained a constant problem.\nCiel devoted herself to researching new forms of energy.\nAnd Elpizo became the newly appointed Resistance leader.\nHowever, overcome by his desire for power,\nElpizo awakened the Dark Elf, whose magic had once nearly destroyed the world.\nElpizo, thirsting for the power of the Dark Elf, lost sight of his true duty,\nand was finally defeated after a fierce battle.\nHowever, the Dark Elf fled, her destination unknown...\nThe battle over the Dark Elf had only just begun.\n\nTwo months after the events of Mega Man Zero 2, a spaceship that crashed only recently emits energy similar to the Dark Elf. Zero, Ciel and a pair of Resistance members set out to investigate. Not long into the mission Ciel and the two Resistance members are captured by Neo Arcadia as Zero enters the ship. However, they are not harmed, nor are they held prisoner, as an incident breaks out involving a giant Reploid named Omega that not even Leviathan and Fefnir combined can handle. Zero interrupts the battle and is left to handle things on his own. Soon thereafter Dr. Weil is introduced, with a seemingly ressurected Copy X in tow, who then reclaims leadership of Neo Arcadia, much to the chagrin of Harpuia.",
        "keywords": [],
        "release_date": 2004,
        "entry_point_module": "worlds.mmzero3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_mmzero3-0.5.0-py3-none-any.whl#sha256=be14201bb9ca9980e58916ba3fc21c01a05c216222948accdbca29ff192f06b3",
        "disk_space_kb": 846
    },
    "momodoramoonlitfarewell": {
        "igdb_id": "188088",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7mxs.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1rhx.png",
        "key_art_url": "",
        "game_name": "Momodora Moonlit Farewell",
        "igdb_name": "Momodora: Moonlit Farewell",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence",
            "Blood",
            "Suggestive Themes"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Nintendo Switch"
        ],
        "storyline": "Momodora: Moonlit Farewell presents the account of the greatest calamity to befall the village of Koho, five years after the events of Momodora III. Once the toll of an ominous bell is heard, the village is soon threatened by a demon invasion.\n\nThe village's matriarch sends Momo Reinol, their most capable priestess, to investigate the bell and find the bellringer responsible for summoning demons. It is their hope that by finding the culprit, they will also be able to secure the village's safety, and most importantly, the sacred Lun Tree's, a source of life and healing for Koho...",
        "keywords": [
            "metroidvania"
        ],
        "release_date": 2024,
        "entry_point_module": "worlds.momodoramoonlitfarewell",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-17/worlds_momodoramoonlitfarewell-1.8.1-py3-none-any.whl#sha256=4bf1552df419c11b921e95700a0fcb4e4c03a4040079694435a1e1a39dc85bfb",
        "disk_space_kb": 17
    },
    "monster_sanctuary": {
        "igdb_id": "89594",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1q3q.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar88x.png",
        "key_art_url": "",
        "game_name": "Monster Sanctuary",
        "igdb_name": "Monster Sanctuary",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence",
            "Mild Blood",
            "Tobacco Reference"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Strategy",
            "Turn-based strategy (TBS)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "metroidvania"
        ],
        "release_date": 2020,
        "entry_point_module": "worlds.monster_sanctuary",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_monster_sanctuary-0.3.3-py3-none-any.whl#sha256=d32b52272f8aa513fbdea17ef2e200f9c46dad3a516f94dd5d40f8d20d7a2dea",
        "disk_space_kb": 89
    },
    "musedash": {
        "igdb_id": "86316",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cocq09.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar5um.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar6gav.png",
        "game_name": "Muse Dash",
        "igdb_name": "Muse Dash",
        "age_rating": "12",
        "rating": [
            "Sexual Themes",
            "Mild Blood",
            "Mild Lyrics",
            "Fantasy Violence",
            "Suggestive Themes"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Music",
            "Indie"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "anime",
            "casual",
            "2d",
            "side-scrolling",
            "achievements",
            "cute",
            "nudity",
            "digital distribution",
            "difficulty level"
        ],
        "release_date": 2018,
        "entry_point_module": "worlds.musedash",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_musedash-1.5.40-py3-none-any.whl#sha256=eccba0cd1fa37348b0a347b9e55e43c742bb2b272e747d9d00f57e55653702a4",
        "disk_space_kb": 40
    },
    "mzm": {
        "igdb_id": "1107",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1vci.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1vh5.png",
        "key_art_url": "",
        "game_name": "Metroid: Zero Mission",
        "igdb_name": "Metroid: Zero Mission",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Open world"
        ],
        "platforms": [
            "Wii U",
            "Game Boy Advance"
        ],
        "storyline": "",
        "keywords": [
            "aliens",
            "pirates",
            "gravity",
            "collecting",
            "metroidvania",
            "death",
            "maze",
            "spaceship",
            "female protagonist",
            "side-scrolling",
            "backtracking",
            "multiple endings",
            "pixel art",
            "wall jump",
            "explosion",
            "countdown timer",
            "upgradeable weapons",
            "save point",
            "difficulty level",
            "rpg elements",
            "sequence breaking",
            "completion percentage",
            "ambient music",
            "foreshadowing",
            "isolation",
            "interconnected-world"
        ],
        "release_date": 2004,
        "entry_point_module": "worlds.mzm",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_mzm-0.5.3-py3-none-any.whl#sha256=5ce771e6cee3967e58bcaa322f11723b3e1868dad5e20ce257359bb12e47c8ca",
        "disk_space_mb": 1
    },
    "nine_sols": {
        "igdb_id": "194821",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4l2s.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1jha.png",
        "key_art_url": "",
        "game_name": "Nine Sols",
        "igdb_name": "Nine Sols",
        "age_rating": "16",
        "rating": [
            "Blood and Gore",
            "Use of Alcohol",
            "Language",
            "Violence",
            "Blood"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Hack and slash/Beat 'em up",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Science fiction"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "In New Kunlun, hero Yi has awakened the 9 rulers of this forsaken realm. To defeat the 9 Sols in the deserted city.\n\n\u201cBecomes one with the way of Tao\u2026\u201d\n\nNew Kunlun, the Solarian\u2019s last sanctuary, has remained quiet for centuries. Inside this vast realm, the ancient gods left mortals with a promised land that is forever protected by the sacred rituals, yet the truth of this world remains unknown to most. Everything changes when Yi, a long forgotten hero from the past, is awoken by a human child.\n\nFollow Yi on his vengeful quest against the 9 Sols, formidable rulers of this forsaken realm, and obliterate any obstacles blocking your way in Sekiro-lite style combat. Explore in unique \u201cTaopunk\u201d setting that blends cyberpunk elements with Taoism and far eastern mythology. Unravel the mysteries of an ancient alien race and learn about the fate of mankind.",
        "keywords": [
            "2d",
            "metroidvania",
            "soulslike"
        ],
        "release_date": 2024,
        "entry_point_module": "worlds.nine_sols",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_nine_sols-1.0.0-py3-none-any.whl#sha256=8e6374b4252a17bd0833317afe99404b8d223782fc0e9dbca2a26a9044f530a9",
        "disk_space_kb": 4188
    },
    "noita": {
        "igdb_id": "52006",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1qp1.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar7dm.png",
        "key_art_url": "",
        "game_name": "Noita",
        "igdb_name": "Noita",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Role-playing (RPG)",
            "Simulator",
            "Adventure",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Sandbox"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "",
        "keywords": [
            "magic",
            "roguelite"
        ],
        "release_date": 2020,
        "entry_point_module": "worlds.noita",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_noita-1.4.0-py3-none-any.whl#sha256=38735fb1b810af2323af3c27705e1e7b8e345d610140b2e6d54fe04e818b9b53",
        "disk_space_mb": 1
    },
    "oot": {
        "igdb_id": "1029",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3nnx.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3p2v.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3p2s.png",
        "game_name": "Ocarina of Time",
        "igdb_name": "The Legend of Zelda: Ocarina of Time",
        "age_rating": "12",
        "rating": [
            "Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Sandbox",
            "Open world"
        ],
        "platforms": [
            "Wii",
            "Nintendo 64",
            "64DD",
            "Wii U"
        ],
        "storyline": "A young boy named Link was raised in the village of the elf-like Kokiri people. One day a fairy named Navi introduces him to the village's guardian, the Great Deku Tree. It appears that a mysterious man has cursed the tree, and Link is sent to the Hyrule Castle to find out more. Princess Zelda tells Link that Ganondorf, the leader of the Gerudo tribe, seeks to obtain the Triforce, a holy relic that grants immense power to the one who possesses it. Link must do everything in his power to obtain the Triforce before Ganondorf does, and save Hyrule.",
        "keywords": [
            "gravity",
            "time travel",
            "minigames",
            "death",
            "horse",
            "archery",
            "action-adventure",
            "fairy",
            "backtracking",
            "undead",
            "campaign",
            "princess",
            "dog",
            "sequel",
            "silent protagonist",
            "swimming",
            "day/night cycle",
            "sword & sorcery",
            "digital distribution",
            "countdown timer",
            "world map",
            "polygonal 3d",
            "bow and arrow",
            "damsel in distress",
            "game reference",
            "cameo appearance",
            "disorientation zone",
            "descendants of other characters",
            "sprinting mechanics",
            "ice stage",
            "falling damage",
            "side quests",
            "auto-aim",
            "grapple",
            "real-time combat",
            "underwater gameplay",
            "a.i. companion",
            "walking through walls",
            "mercenary",
            "coming of age",
            "sequence breaking",
            "villain",
            "been here before",
            "water level",
            "plot twist",
            "boss assistance",
            "androgyny",
            "resized enemy",
            "time paradox",
            "fast traveling",
            "context sensitive",
            "living inventory",
            "damage over time",
            "retroachievements"
        ],
        "release_date": 1998,
        "entry_point_module": "worlds.oot",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-27/worlds_oot-9.1.0-py3-none-any.whl#sha256=3615622e73cfad71b9e287a6721521ee973be420d58923f27519f1f54631f210",
        "components": [
            {
                "name": "Ocarina of Time Client",
                "type": "client"
            },
            {
                "name": "Ocarina of Time Adjuster",
                "type": "adjuster"
            }
        ],
        "disk_space_kb": 3476
    },
    "openrct2": {
        "igdb_id": "80720",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1ngq.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "OpenRCT2",
        "igdb_name": "OpenRCT2",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Real Time Strategy (RTS)",
            "Simulator",
            "Strategy",
            "Indie"
        ],
        "themes": [
            "Business",
            "4X (explore, expand, exploit, and exterminate)"
        ],
        "platforms": [
            "Linux",
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "",
        "keywords": [
            "death",
            "maze",
            "kid friendly",
            "easter egg",
            "explosion",
            "kidnapping"
        ],
        "release_date": 2014,
        "entry_point_module": "worlds.openrct2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-07/worlds_openrct2-0.1.22-py3-none-any.whl#sha256=093cfacb3fafc4478a1db1e3b7b20105bf6525b4b82761a21afc77d7e167c98d",
        "components": [
            {
                "name": "OpenRCT2 Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 2
    },
    "ori_wotw": {
        "igdb_id": "37001",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cocjl7.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar89s.png",
        "key_art_url": "",
        "game_name": "Ori and the Will of the Wisps",
        "igdb_name": "Ori and the Will of the Wisps",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PC (Microsoft Windows)",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "The little spirit Ori is no stranger to peril, but when a fateful flight puts the owlet Ku in harm\u2019s way, it will take more than bravery to bring a family back together, heal a broken land, and discover Ori\u2019s true destiny. From the creators of the acclaimed action-platformer Ori and the Blind Forest comes the highly anticipated sequel. Embark on an all-new adventure in a vast world filled with new friends and foes that come to life in stunning, hand-painted artwork. Set to a fully orchestrated original score, Ori and the Will of the Wisps continues the Moon Studios tradition of tightly crafted platforming action and deeply emotional storytelling.",
        "keywords": [],
        "release_date": 2020,
        "entry_point_module": "worlds.ori_wotw",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_ori_wotw-0.6.5-py3-none-any.whl#sha256=48802d43c851627d0090fc380df6db428fc062b510cdd2407e2942318f517ec7",
        "disk_space_kb": 317
    },
    "oribf": {
        "igdb_id": "7344",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1y41.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/argmx.png",
        "key_art_url": "",
        "game_name": "Ori and the Blind Forest",
        "igdb_name": "Ori and the Blind Forest",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Thriller"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Ori, the protagonist of the game, falls from the Spirit Tree and is adopted by Naru, who raises Ori as her own. When a disastrous event occurs causing the forest to wither and Naru to die, Ori is left to explore the forest. Ori eventually encounters Sein, who begins to guide Ori on an adventure to restore the forest through the recovery of the light of three main elements supporting the balance of the forest: waters, winds and warmth.",
        "keywords": [
            "metroidvania",
            "forest",
            "achievements",
            "wall jump",
            "digital distribution",
            "spider",
            "unstable platforms",
            "rpg elements",
            "coming of age"
        ],
        "release_date": 2015,
        "entry_point_module": "worlds.oribf",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_oribf-0.0.1-py3-none-any.whl#sha256=76560362c6b0a6e1fafef48d18b9abb4ab6806a31b13df921706f030501eb094",
        "disk_space_kb": 33
    },
    "osrs": {
        "igdb_id": "79824",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1mo1.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar6cez.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar6cen.png",
        "game_name": "Old School Runescape",
        "igdb_name": "Old School RuneScape",
        "age_rating": "16",
        "rating": [
            "Crude Humor",
            "Fantasy Violence",
            "Use of Alcohol",
            "Users Interact"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Text"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Fantasy",
            "Sandbox",
            "Open world"
        ],
        "platforms": [
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2013,
        "entry_point_module": "worlds.osrs",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_osrs-0.0.1-py3-none-any.whl#sha256=388d803265c5f6266f5d8911e7fba94579961b2458deaefc3ff47aa8fe57a88a",
        "disk_space_kb": 32
    },
    "osu": {
        "igdb_id": "3012",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co8a4m.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar15xc.png",
        "key_art_url": "",
        "game_name": "osu!",
        "igdb_name": "Osu!",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Auditory"
        ],
        "genres": [
            "Music",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Linux",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac"
        ],
        "storyline": "",
        "keywords": [
            "anime",
            "stat tracking",
            "difficulty level"
        ],
        "release_date": 2007,
        "entry_point_module": "worlds.osu",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_osu-1.3.2-py3-none-any.whl#sha256=d0bf9665e62d2f755fbf1aa8a73d35c7e94430b1186be9d582d772deac8bc732",
        "components": [
            {
                "name": "osu! Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 477
    },
    "outer_wilds": {
        "igdb_id": "11737",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co65ac.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3nua.png",
        "game_name": "Outer Wilds",
        "igdb_name": "Outer Wilds",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence",
            "Alcohol Reference"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Puzzle",
            "Simulator",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Open world",
            "Mystery"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Welcome to the Space Program! You're the newest recruit of Outer Wilds Ventures, a fledgling space program searching for answers in a strange, constantly evolving solar system. What lurks in the heart of the ominous Dark Bramble? Who built the alien ruins on the Moon? Can the endless time loop be stopped? Answers await you in the most dangerous reaches of space.\n\nThe planets of Outer Wilds are packed with hidden locations that change with the passage of time. Visit an underground city of before it's swallowed by sand, or explore the surface of a planet as it crumbles beneath your feet. Every secret is guarded by hazardous environments and natural catastrophes.\n\nStrap on your hiking boots, check your oxygen levels, and get ready to venture into space. Use a variety of unique gadgets to probe your surroundings, track down mysterious signals, decipher ancient alien writing, and roast the perfect marshmallow.",
        "keywords": [
            "exploration",
            "time travel",
            "time limit"
        ],
        "release_date": 2019,
        "entry_point_module": "worlds.outer_wilds",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_outer_wilds-1.4.3-py3-none-any.whl#sha256=a1146b79574819554287d7161b9342a44ccf0eddc61f14f83ba4c5dbbd78af30",
        "disk_space_kb": 105
    },
    "overcooked2": {
        "igdb_id": "103341",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coasbb.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar89w.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar4tvb.png",
        "game_name": "Overcooked! 2",
        "igdb_name": "Overcooked! 2",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Simulator",
            "Strategy",
            "Tactical",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Comedy",
            "Kids",
            "Party"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "Nintendo Switch 2",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "In the Onion Kingdom, a culinary crisis unfolds as hordes of zombie toast, known as the Unbread, rise and threaten the land. The kingdom calls upon its team of chefs to travel across its diverse regions, battling through increasingly dangerous kitchens in an effort to stop the Unbread menace and save their world from being overrun.",
        "keywords": [
            "you can pet the dog",
            "available on - luna plus"
        ],
        "release_date": 2018,
        "entry_point_module": "worlds.overcooked2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_overcooked2-0.0.1-py3-none-any.whl#sha256=8812ae6026cf079a2671a7c78544369e5829eda401c6ab458cdd858ac35a6b50",
        "disk_space_kb": 29
    },
    "paint": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Paint",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.paint",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_paint-0.6.2-py3-none-any.whl#sha256=ad8c7856c71bacfdaaf9fea3cd8af2dbcc63deafd8b4bd8c99a71270218521ec",
        "disk_space_kb": 10
    },
    "papermario": {
        "igdb_id": "3340",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1qda.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Paper Mario",
        "igdb_name": "Paper Mario",
        "age_rating": "3",
        "rating": [
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Third person",
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Comedy"
        ],
        "platforms": [
            "Wii",
            "Nintendo 64",
            "Wii U"
        ],
        "storyline": "When Mario is invited to Princess Peach's Castle, it's hoisted up in the air thanks to Bowser stealing the Star Rod. With new partners in tow, Mario must journey around the Mushroom Kingdom, rescue the seven Star Spirits, and save Princess Peach.",
        "keywords": [
            "ghosts",
            "gravity",
            "mascot",
            "turn-based",
            "death",
            "maze",
            "gambling",
            "undead",
            "princess",
            "easter egg",
            "silent protagonist",
            "turtle",
            "anthropomorphism",
            "leveling up",
            "human",
            "damsel in distress",
            "breaking the fourth wall",
            "party system",
            "save point",
            "melee",
            "unbeatable enemies",
            "self-referential humor",
            "moving platforms",
            "villain",
            "recurring boss",
            "sleeping",
            "tentacles",
            "temporary invincibility",
            "boss assistance",
            "poisoning",
            "invisibility",
            "fire manipulation",
            "battle screen",
            "retroachievements"
        ],
        "release_date": 2000,
        "entry_point_module": "worlds.papermario",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_papermario-0.7.1-py3-none-any.whl#sha256=d7e9ba34d20bd6246eba799421ea75b60a04d84eb7b29d7d33120a8d16a64a06",
        "components": [
            {
                "name": "Paper Mario Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 2811
    },
    "peak": {
        "igdb_id": "360757",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob03o.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar5a6e.png",
        "key_art_url": "",
        "game_name": "PEAK",
        "igdb_name": "Peak",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Simulator",
            "Strategy",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2025,
        "entry_point_module": "worlds.peak",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_peak-0.0.1-py3-none-any.whl#sha256=e963ed16b4bcf2d05b2ae29cbe92339931e3bc7df26b6b6e8b977d244606e143",
        "disk_space_kb": 34
    },
    "peaks_of_yore": {
        "igdb_id": "238690",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co8zzc.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar2712.png",
        "key_art_url": "",
        "game_name": "Peaks of Yore",
        "igdb_name": "Peaks of Yore",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "",
        "keywords": [
            "climbing"
        ],
        "release_date": 2023,
        "entry_point_module": "worlds.peaks_of_yore",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_peaks_of_yore-0.0.1-py3-none-any.whl#sha256=da2f8ab3622e14b3fcf9d3e01eb09d051ed0fbbc81d473782b0e6166de8ead57",
        "disk_space_kb": 14
    },
    "peggle_deluxe": {
        "igdb_id": "28975",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2h9x.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arnz6.png",
        "key_art_url": "",
        "game_name": "Peggle Deluxe",
        "igdb_name": "Peggle Deluxe",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Puzzle"
        ],
        "themes": [],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2007,
        "entry_point_module": "worlds.peggle_deluxe",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_peggle_deluxe-2.2.1-py3-none-any.whl#sha256=9e13645e6efbf2bb0f529d73eb94bda0e7ef8193f180b618eefd21ab425cdc6f",
        "components": [
            {
                "name": "Peggle Deluxe Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 1869
    },
    "peggle_nights": {
        "igdb_id": "14813",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coalcm.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar23bl.png",
        "key_art_url": "",
        "game_name": "Peggle Nights",
        "igdb_name": "Peggle Nights",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Puzzle"
        ],
        "themes": [],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "",
        "keywords": [
            "talking animals",
            "fireworks"
        ],
        "release_date": 2008,
        "entry_point_module": "worlds.peggle_nights",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-20/worlds_peggle_nights-2.0.0-py3-none-any.whl#sha256=aac414d2e7ac22b436bc6fcc06da057573e6f68965553e004eb9723f52c8db6f",
        "components": [
            {
                "name": "Peggle Nights Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 2418
    },
    "phoa": {
        "igdb_id": "136805",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2n5s.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arc27.png",
        "key_art_url": "",
        "game_name": "Phoenotopia: Awakening",
        "igdb_name": "Phoenotopia: Awakening",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence",
            "Mild Language",
            "Use of Alcohol",
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Open world"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "The story follows the adventures of a girl named Gale, who sets out into the world to find out what happened to her village after a mysterious object descends from the sky and abducts almost everyone. Gale embarks on an epic quest that takes her to many different locations, solving puzzles, finding friends, and battling ferocious enemies, in order to find answers.",
        "keywords": [
            "metroidvania",
            "fishing",
            "side-scrolling",
            "world map"
        ],
        "release_date": 2020,
        "entry_point_module": "worlds.phoa",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_phoa-0.4.0-py3-none-any.whl#sha256=30f3f6c33de1974dc0433b1901391627d77048dd3b9d9ecac6d85f2874c13709",
        "disk_space_mb": 1
    },
    "pikuniku": {
        "igdb_id": "55190",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Pikuniku",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.pikuniku",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_pikuniku-0.3.1-py3-none-any.whl#sha256=40e0de406af0c56553ef51892549b4912fa2690a1277354b6ecf1b446047616e",
        "disk_space_mb": 1
    },
    "pinball_fx3": {
        "igdb_id": "41051",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1rio.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar97y.png",
        "key_art_url": "",
        "game_name": "Pinball FX3",
        "igdb_name": "Pinball FX3",
        "age_rating": "12",
        "rating": [
            "Mild Language",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Simulator",
            "Pinball",
            "Arcade"
        ],
        "themes": [
            "Fantasy",
            "Science fiction"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "achievements",
            "digital distribution",
            "leveling up",
            "voice acting"
        ],
        "release_date": 2017,
        "entry_point_module": "worlds.pinball_fx3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_pinball_fx3-1.3.0-py3-none-any.whl#sha256=ecc12e5b861de6de4fe640769c16b8b4a5bd78a58afd02afd884c944ac7b7e05",
        "components": [
            {
                "name": "Pinball FX3 Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 2
    },
    "placidplasticducksim": {
        "igdb_id": "204122",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4yq5.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1oc8.png",
        "key_art_url": "",
        "game_name": "Placid Plastic Duck Simulator",
        "igdb_name": "Placid Plastic Duck Simulator",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Music",
            "Puzzle",
            "Simulator"
        ],
        "themes": [
            "Comedy",
            "Sandbox",
            "Kids",
            "Party"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "casual",
            "pop culture reference"
        ],
        "release_date": 2022,
        "entry_point_module": "worlds.placidplasticducksim",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_placidplasticducksim-0.3.2-py3-none-any.whl#sha256=50286150d460af77a11ba693dd8246a8727093d8a6ba59bd9900bbc10e888cc3",
        "disk_space_mb": 1
    },
    "pmd_eos": {
        "igdb_id": "2323",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7ovf.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1kc2.png",
        "key_art_url": "",
        "game_name": "Pokemon Mystery Dungeon Explorers of Sky",
        "igdb_name": "Pok\u00e9mon Mystery Dungeon: Explorers of Sky",
        "age_rating": "3",
        "rating": [
            "Mild Cartoon Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Turn-based strategy (TBS)"
        ],
        "themes": [
            "Fantasy",
            "Kids"
        ],
        "platforms": [
            "Wii U",
            "Nintendo DS"
        ],
        "storyline": "",
        "keywords": [
            "time travel",
            "roguelike",
            "jrpg",
            "retroachievements"
        ],
        "release_date": 2009,
        "entry_point_module": "worlds.pmd_eos",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_pmd_eos-0.3.2-py3-none-any.whl#sha256=2d01d47b215c0c673e72808c2a53a207599eb207452cdf0df0e0622219f657ee",
        "disk_space_mb": 1
    },
    "poe": {
        "igdb_id": "1911",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1n6w.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arjpc.png",
        "key_art_url": "",
        "game_name": "Path of Exile",
        "igdb_name": "Path of Exile",
        "age_rating": "18",
        "rating": [
            "Intense Violence",
            "Blood and Gore",
            "Sexual Themes",
            "Language",
            "Nudity"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Hack and slash/Beat 'em up",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Horror"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Mac",
            "Xbox One"
        ],
        "storyline": "All exiles are given the same choice: to sink or swim. Those that don't drown will reach the forsaken shores of Wraeclast, where the only welcome is the clinging embrace of undeath. However, a small band of survivors has managed to hold fast in a ruined lighthouse, desperately repelling both the grasping undead and the manic scavengers that stubbornly cling to their last shreds of humanity. Under the commanding gaze of Axiom Prison, snarling goatmen roam the craggy bluffs, always keeping their cloven feet well clear of the rhoa-infested swamps in the lowlands. All along the coast, rotting shipwrecks litter the shoreline, the spirits of the stranded sailors still haunting the wreckages of their ill-fated ships, waiting to take out their sorrow and rage on those who yet live. All the while, the Siren herself continues her sweet, sad song, luring ever more ships to their watery graves.\n\nFarther inland, through the twisting caves and darkened forests, the ruins of civilisation become more apparent. The ravages of time have worn many buildings to rubble, and stripped away decaying flesh, leaving only grotesquely grinning bones. The dark, fetid caves and underground passages are a clattering refuge for these skeletal ranks, while the open forests and riverways brim with monstrous beasts with a taste for blood. Recently, ragtag groups of bloodthirsty bandits have built fortified camps in the forest, openly challenging one another while extorting food and supplies from the small, struggling village that sits between them atop a stone dam. Ignored by the squabbling bandits, strange newcomers clad in black armor have been seen skulking around various large ruins, their purpose both mysterious yet unsettling.\n\nAtop a sheer cliff of ruptured mantle, straddling the river feeding a mighty waterfall, lies the fallen capital of the Eternal Empire. Its former glory rots amid the ruins of a blasted cityscape, the buildings decrepit and mouldering. But Sarn is far from uninhabited. Many of the original citizens still lurk the dark recesses, their humanity washed clean by the cataclysm of centuries past. These Undying monsters roam the city at night and skulk the shadows during the day, for the naked sunlight is anathema to their shrivelled, leathery skin. The sun-scarred days are far from peaceful, however. A legion of soldiers from Oriath has occupied the area to the west of the river, and is fighting an all-out war against the multifarious denizens of the city. Every day their black-clad soldiers battle twisted insects that scuttle and breed, feasting on anything that moves. Every day they throw battalions against the army of floating, red Ribbons that eviscerate all who trespass on their domain. Every day they skirmish against a small group of exiles who have barricaded themselves on a small island in the middle of the river, caught between certain death on both sides.",
        "keywords": [
            "bloody",
            "magic",
            "3d",
            "leveling up",
            "bink video",
            "bow and arrow",
            "potion",
            "fast traveling"
        ],
        "release_date": 2013,
        "entry_point_module": "worlds.poe",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_poe-2.2.1-py3-none-any.whl#sha256=deaa603a093525497371fa5a1431c08712693c2c1b8d8f1d7d11ff0d3cf4f2a1",
        "disk_space_mb": 1
    },
    "pokemon_crystal": {
        "igdb_id": "1514",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5pil.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1ox5.png",
        "key_art_url": "",
        "game_name": "Pokemon Crystal",
        "igdb_name": "Pok\u00e9mon Crystal Version",
        "age_rating": "12",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Kids"
        ],
        "platforms": [
            "Game Boy Color",
            "Nintendo 3DS"
        ],
        "storyline": "In Pokemon Crystal, the player begins as a young Trainer in the Johto region, receiving a first partner Pokemon from Professor Elm before setting out on a journey. Traveling through Johto's towns and wilds, the player catches and trains Pokemon while aiming to earn the region's eight Gym Badges and take on its most skilled Trainers. A determined rival, who took one of Professor Elm's Pokemon, resurfaces throughout the adventure to challenge the player, and the criminal organization Team Rocket reappears with plans of its own. The player explores a world full of wild Pokemon while uncovering the region's secrets.",
        "keywords": [
            "exploration",
            "anime",
            "collecting",
            "minigames",
            "turn-based",
            "gambling",
            "kid friendly",
            "teleportation",
            "bats",
            "day/night cycle",
            "leveling up",
            "world map",
            "shopping",
            "party system",
            "sprinting mechanics",
            "side quests",
            "potion",
            "melee",
            "coming of age",
            "punctuation mark above head",
            "been here before",
            "sleeping",
            "tentacles",
            "poisoning",
            "fire manipulation",
            "battle screen",
            "status effects",
            "damage over time"
        ],
        "release_date": 2000,
        "entry_point_module": "worlds.pokemon_crystal",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_pokemon_crystal-6.0.11-py3-none-any.whl#sha256=5e91acd0c29c9a224f9f008037fa4ce4852c58fa248a2d60f9313b89599dc64b",
        "disk_space_kb": 997
    },
    "pokemon_emerald": {
        "igdb_id": "1517",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1zhr.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar21y7.png",
        "key_art_url": "",
        "game_name": "Pokemon Emerald",
        "igdb_name": "Pok\u00e9mon Emerald Version",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Turn-based strategy (TBS)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Kids"
        ],
        "platforms": [
            "Game Boy Advance"
        ],
        "storyline": "Both Team Magma and Team Aqua are featured as the villainous teams, each stirring trouble at different stages in the game. The objective of each team, to awaken Groudon and Kyogre, respectively, is eventually fulfilled.\nRayquaza is prominent plot-wise, awakened in order to stop the destructive battle between Groudon and Kyogre. It is now the one out of the three ancient Pok\u00e9mon that can be caught prior to the Elite Four challenge, while still at the same place and at the same high level as in Ruby and Sapphire.",
        "keywords": [
            "exploration",
            "anime",
            "collecting",
            "minigames",
            "turn-based",
            "gambling",
            "bird",
            "kid friendly",
            "teleportation",
            "giant insects",
            "silent protagonist",
            "leveling up",
            "shopping",
            "party system",
            "sprinting mechanics",
            "side quests",
            "potion",
            "melee",
            "coming of age",
            "punctuation mark above head",
            "recurring boss",
            "tentacles",
            "poisoning",
            "fire manipulation",
            "fast traveling",
            "battle screen",
            "status effects",
            "damage over time"
        ],
        "release_date": 2004,
        "entry_point_module": "worlds.pokemon_emerald",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_pokemon_emerald-2.6.0-py3-none-any.whl#sha256=4efc34fee851e2445fece0381ecdab02dd82d4814b6ab4b7d8f0f59e50f34a5d",
        "disk_space_kb": 531
    },
    "pokemon_frlg": {
        "igdb_id": "1516",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1zip.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Pokemon FireRed and LeafGreen",
        "igdb_name": "Pok\u00e9mon LeafGreen Version",
        "age_rating": "3",
        "rating": [
            "Simulated Gambling",
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Turn-based strategy (TBS)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Science fiction",
            "Kids"
        ],
        "platforms": [
            "Game Boy Advance",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "monsters",
            "collecting"
        ],
        "release_date": 2004,
        "entry_point_module": "worlds.pokemon_frlg",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_pokemon_frlg-1.1.5-py3-none-any.whl#sha256=182d68f802f0f77457b778c0939a2c4f71e7f1368e7a9345fe39dae39c7ffe1e",
        "disk_space_kb": 1544
    },
    "pokemon_rb": {
        "igdb_id": "1561",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5pi4.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar5mxx.png",
        "game_name": "Pokemon Red and Blue",
        "igdb_name": "Pok\u00e9mon Red Version",
        "age_rating": "12",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Turn-based strategy (TBS)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Kids",
            "Open world"
        ],
        "platforms": [
            "Nintendo 3DS",
            "Game Boy"
        ],
        "storyline": "The player character starts out in Pallet Town. When the player character tries to leave the town without a Pok\u00e9mon of their own, they are stopped in the nick of time by Professor Oak, who invites them to his lab. There, he gives them a Pok\u00e9mon of their own and a Pok\u00e9dex, telling them about his dream to make a complete guide on every Pok\u00e9mon in the world. After the player character battles their rival and leaves the lab, they are entitled to win every Gym Badge, compete in the Pok\u00e9mon League, and fulfill Oak's dream by catching every Pok\u00e9mon.",
        "keywords": [
            "collecting"
        ],
        "release_date": 1996,
        "entry_point_module": "worlds.pokemon_rb",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_pokemon_rb-0.0.1-py3-none-any.whl#sha256=801573e1316e674cdf377f4e4fb04c3de50302cf409e1734751ff3871ea484c3",
        "disk_space_kb": 250
    },
    "pokemon_snap": {
        "igdb_id": "2324",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4qiz.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Pokemon Snap",
        "igdb_name": "Pok\u00e9mon Snap",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Simulator"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Wii",
            "Nintendo 64",
            "64DD",
            "Wii U"
        ],
        "storyline": "Todd Snap, a fledgling Pok\u00e9mon photographer, is summoned by Professor Oak to Pok\u00e9mon Island to help him with a report. Oak needs quality pictures to accompany his scientific findings, and knows from past experience that Todd is the right person for the job. Pok\u00e9mon Island, which contains a variety of climatic and geographic regions, is a place where Pok\u00e9mon live relatively undisturbed by humans. Using a motorized, amphibious buggy named the ZERO-ONE, Todd explores the island and takes photographs of the wide variety of Pok\u00e9mon that inhabit its environments.",
        "keywords": [
            "anime",
            "kid friendly",
            "silent protagonist",
            "bats",
            "explosion",
            "polygonal 3d",
            "auto-scrolling levels",
            "retroachievements"
        ],
        "release_date": 1999,
        "entry_point_module": "worlds.pokemon_snap",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_pokemon_snap-0.11.0-py3-none-any.whl#sha256=b60757f94d4e81720a2886de10d47c517284ba9e924aae3311d159c19ce697c0",
        "components": [
            {
                "name": "Pokemon Snap Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 101
    },
    "portal2": {
        "igdb_id": "72",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1rs4.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arsj0.png",
        "key_art_url": "",
        "game_name": "Portal 2",
        "igdb_name": "Portal 2",
        "age_rating": "12",
        "rating": [
            "Mild Language",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Platform",
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Comedy"
        ],
        "platforms": [
            "PlayStation 3",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox 360",
            "Nintendo Switch"
        ],
        "storyline": "You lost your memory, you are alone in a world full of danger, and your mission is survive using your mind. The only way to get out from this hell is.....Hi i'm GLAdOS, and welcome to the amazing world of portal 2, here i will expose you to a lot of tests, and try to k.. help Aperture Science envolve in a new era.\nYour job is advance in the levels i propose and get better and better, you will have an portal gun to help you, and remember nothing is impossible if you try, and try again and again and again....\nThe puzzles are waiting for you!",
        "keywords": [
            "robots",
            "female protagonist",
            "fairy",
            "achievements",
            "artificial intelligence",
            "sequel",
            "digital distribution",
            "anthropomorphism",
            "alternate costumes",
            "bink video",
            "a.i. companion",
            "dimension travel",
            "linear gameplay",
            "ambient music",
            "another world"
        ],
        "release_date": 2011,
        "entry_point_module": "worlds.portal2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-20/worlds_portal2-0.8.2-py3-none-any.whl#sha256=2d4454e5a07238b0417f5ffb3df6a3c7b3d3c0a7ea197decefd9ab67afebf785",
        "components": [
            {
                "name": "Portal 2 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 57
    },
    "powerwashsimulator": {
        "igdb_id": "138590",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7gek.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar4q9x.png",
        "key_art_url": "",
        "game_name": "Powerwash Simulator",
        "igdb_name": "PowerWash Simulator",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Simulator",
            "Indie"
        ],
        "themes": [
            "Business",
            "Sandbox"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "iOS",
            "PlayStation 5",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "You're looking to start a business \u2013 but what? You decide power washing is super satisfying and you'd like to turn it into a full time gig. You put your good friend Harper Shaw, a bargain hunter and auction lot buyer up to the task of finding you the perfect vehicle for your new enterprise.\n\nThrough completing various jobs, you get to know the citizens of Muckingham, the small town in which the game is set, helping wash away their various problems. Figuratively... and literally!\n\nThe first client you are introduced to is Cal, Harper Shaw's new disgruntled neighbour. They are a volcanologist, who\u2019s moved back into town to study Mount Rushless, the local volcano, and to help look after his ageing parents. He's so worked up as he bought a house without even looking at a picture of the back garden. He thinks the previous owners might have even owned rhinos it's that dirty...",
        "keywords": [
            "3d",
            "funny",
            "atmospheric",
            "relaxing",
            "story rich"
        ],
        "release_date": 2022,
        "entry_point_module": "worlds.powerwashsimulator",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_powerwashsimulator-0.5.14-py3-none-any.whl#sha256=d011d1408ee86125e36e07ea40462a91cfae8f8f00ae804362b6c81bd78e17b0",
        "disk_space_mb": 1
    },
    "pseudoregalia": {
        "igdb_id": "259465",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co6vcy.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar2fmq.png",
        "key_art_url": "",
        "game_name": "Pseudoregalia",
        "igdb_name": "Pseudoregalia: Jam Ver.",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "",
        "keywords": [
            "metroidvania"
        ],
        "release_date": 2023,
        "entry_point_module": "worlds.pseudoregalia",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_pseudoregalia-0.11.0-py3-none-any.whl#sha256=3c26732a4bc5efc79aac1c035d68612fc484ed6bc3f4c0683faec1cccffad0bb",
        "disk_space_kb": 47
    },
    "quake": {
        "igdb_id": "333",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co9bg9.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arhee.png",
        "key_art_url": "",
        "game_name": "Quake 1",
        "igdb_name": "Quake",
        "age_rating": "T",
        "rating": [
            "Animated Blood and Gore",
            "Animated Violence"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Horror"
        ],
        "platforms": [
            "Zeebo",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "DOS",
            "Amiga",
            "Sega Saturn",
            "Legacy Mobile Device"
        ],
        "storyline": "The player takes the role of a protagonist known as Ranger who was sent into a portal in order to stop an enemy code-named \"Quake\". The government had been experimenting with teleportation technology and developed a working prototype called a \"Slipgate\"; the mysterious Quake compromised the Slipgate by connecting it with its own teleportation system, using it to send death squads to the \"Human\" dimension in order to test the martial capabilities of Humanity.",
        "keywords": [
            "aliens",
            "bloody",
            "medieval",
            "death",
            "run and gun",
            "backtracking",
            "silent protagonist",
            "swimming",
            "explosion",
            "digital distribution",
            "human",
            "polygonal 3d",
            "auto-aim",
            "melee",
            "real-time combat",
            "underwater gameplay",
            "mercenary",
            "moving platforms",
            "temporary invincibility",
            "speedrun",
            "invisibility",
            "retroachievements"
        ],
        "release_date": 1996,
        "entry_point_module": "worlds.quake",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-20/worlds_quake-1.2.3-py3-none-any.whl#sha256=88f299d84bd7f2078c05a3b210dbce4e3017cae9513a071f640aebe3b6dfacbe",
        "disk_space_kb": 537
    },
    "rabi_ribi": {
        "igdb_id": "28545",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4eck.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arb6h.png",
        "key_art_url": "",
        "game_name": "Rabi-Ribi",
        "igdb_name": "Rabi-Ribi",
        "age_rating": "12",
        "rating": [
            "Fantasy Violence",
            "Suggestive Themes",
            "Partial Nudity"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Adventure",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation Vita",
            "Nintendo Switch"
        ],
        "storyline": "The main character is Erina, formerly a normal rabbit who became transformed into a human bunny girl, and awakens in an unknown place. Shortly after she is magically sent back to Rabi Rabi Island, her home island. Lost and confused, searching for her master is the best thing to understand what's going on. Along the way, Erina befriends Ribbon, a fairy seeking freedom and independence and becomes Erina's sidekick.",
        "keywords": [
            "exploration",
            "anime",
            "magic",
            "2d",
            "metroidvania",
            "rabbit",
            "difficult",
            "female protagonist",
            "action-adventure",
            "fairy",
            "cute",
            "crowdfunding",
            "great soundtrack"
        ],
        "release_date": 2016,
        "entry_point_module": "worlds.rabi_ribi",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_rabi_ribi-1.5.3-py3-none-any.whl#sha256=233809bf67721434ce06bad53c972f3f791d3a2ebdb310373dd529abcf5ee12f",
        "components": [
            {
                "name": "Rabi-Ribi Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "rac2": {
        "igdb_id": "1770",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co230n.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Ratchet & Clank 2",
        "igdb_name": "Ratchet & Clank: Going Commando",
        "age_rating": "7",
        "rating": [
            "Animated Blood",
            "Comic Mischief",
            "Fantasy Violence",
            "Mild Language"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Comedy"
        ],
        "platforms": [
            "PlayStation 2"
        ],
        "storyline": "Having defeated Chairman Drek in their last intergalactic adventure, Ratchet and Clank find themselves returning to a more sedate lifestyle. That is, until they are approached by Abercrombie Fizzwidget, the CRO of Megacorp, who needs the duo to track down the company\u2019s most promising experimental project, which has been stolen by a mysterious masked figure. Initially, the mission seemed like a Sunday stroll in the park, but we soon find our heroes entangled in a colossal struggle for control of the galaxy. Along the way, the duo unleashes some of the coolest weapons and gadgets ever invented upon the most dangerous foes they have ever faced. Ratchet and Clanks set out to destroy anything and anyone who stands in their way of discovering the secrets that lie behind \u201cThe Experiment.\u201d",
        "keywords": [],
        "release_date": 2003,
        "entry_point_module": "worlds.rac2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_rac2-0.6.5-py3-none-any.whl#sha256=de9853ac0226beba00e990861bf72b019947185d8be92c0e30d557635bdc2538",
        "components": [
            {
                "name": "Ratchet & Clank 2 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 96
    },
    "rac3": {
        "igdb_id": "1773",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1oyn.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1t7h.png",
        "key_art_url": "",
        "game_name": "Ratchet and Clank 3",
        "igdb_name": "Ratchet & Clank: Up Your Arsenal",
        "age_rating": "7",
        "rating": [
            "Animated Blood",
            "Crude Humor",
            "Fantasy Violence",
            "Suggestive Themes",
            "Use of Tobacco",
            "Mild Language"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Comedy"
        ],
        "platforms": [
            "PlayStation 2"
        ],
        "storyline": "The third-installment invades the online universe with new, explosive weapons and unique gadgets that are out of this constellation. Ratchet and Clank return to planet Veldin, (the setting of the original Ratchet & Clank) where they\u2019ve been called upon by the president of the galaxy to stop Dr. Nefarious as he plots to exterminate all organic life. Together with the Q-Force and Captain Qwark, Ratchet and Clank set off on another intergalactic quest to uncover the schemes of the sinister Dr. Nefarious and save the galaxy again!",
        "keywords": [
            "pirates",
            "exploration",
            "minigames",
            "mascot",
            "robots",
            "run and gun",
            "action-adventure",
            "backtracking",
            "artificial intelligence",
            "teleportation",
            "wall jump",
            "explosion",
            "anthropomorphism",
            "voice acting",
            "polygonal 3d",
            "upgradeable weapons",
            "cameo appearance",
            "checkpoints",
            "auto-aim",
            "stat tracking",
            "moving platforms",
            "destructible environment",
            "gliding",
            "damage over time"
        ],
        "release_date": 2004,
        "entry_point_module": "worlds.rac3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_rac3-0.8.3-py3-none-any.whl#sha256=428f62f8e440e7b13e86d220e877db2562c07b69435cb9ad83c69ce7cecb4c4c",
        "components": [
            {
                "name": "Ratchet and Clank 3 Client",
                "type": "client",
                "description": "Launch the Client for connecting to Ratchet and Clank 3 [PlayStation 2]"
            }
        ],
        "disk_space_kb": 2986
    },
    "rac_odd_couple": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "rac_odd_couple",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.rac_odd_couple",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-13/worlds_rac_odd_couple-0.0.1-py3-none-any.whl#sha256=1ddea244ec63ab4d0bc4420ed5e4532894a9010a5304e6dac10e2a188b7a92ff",
        "components": [
            {
                "name": "Ratchet & Clank: The Odd Couple Client",
                "type": "client",
                "description": "Launch the Client for connecting to Ratchet & Clank: The Odd Couple"
            }
        ],
        "disk_space_kb": 28
    },
    "rac_size_matters": {
        "igdb_id": "1791",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coankv.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Ratchet & Clank: Size Matters",
        "igdb_name": "Ratchet & Clank: Size Matters",
        "age_rating": "7",
        "rating": [
            "Animated Blood",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "First person",
            "Third person"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Comedy"
        ],
        "platforms": [
            "PlayStation Portable",
            "PlayStation 2"
        ],
        "storyline": "While on a vacation in Pokitaru, Ratchet and Clank meet a little girl named Luna who is writing a school report on heroes. Shortly after they meet her, Luna is kidnapped by mysterious robots. Clank then stumbles upon a mysterious artefact from an ancient race, the Technomites. Although Ratchet is initially sceptical about their existence, Clank believes they do exist. Ratchet and Clank set out to save Luna and, in the process, encounter Captain Qwark, who is attempting to find his biological parents. Ratchet allows him to use his ship's computer to aid in his search to make him stop following them.\n\nOn Kalidon, Ratchet is kidnapped by Luna, who faked her kidnapping, and Clank is left in a junkyard on Metalis. However, Clank transforms into his Ultra-Mech form and sets off to destroy enemy troops and save Ratchet. Meanwhile, Ratchet's DNA was taken to produce an army of clones. Emperor Otto Destruct, leader of the Technomites, has recognized Ratchet's potential and hopes to use his DNA to make the ultimate soldier. Finding out that Luna is actually a robotic puppet and ship, the duo track it down to Dayni Moon, where Luna reveals the clone plot to Ratchet and Clank and explains the Technomites are bitter for never receiving credit from the general population for their technological advances.\n\nAfter destroying the Luna puppet, Clank tries to get the clone factory coordinates from it but is infected with a computer virus and malfunctions, allowing the Technomite soldiers inside the puppet to enter Clank. Ratchet uses his shrink ray to go inside Clank, meeting his internal security system, and they collaborate to eliminate the intruders and restart Clank's processor. Clank reveals that he obtained the factory coordinates before being deactivated, and they head to a planet known as Quodrona. After Ratchet kills dozens of clones, Otto reveals that what Luna told them was a \"cheesy story\", and his real plan is to steal the intelligence of every being in the galaxy, using a special machine that transfers the intelligence from one being to another.\n\nQwark, persuaded by Otto, thinks Otto is his father and temporarily fights on his side. Ratchet and Clank eventually beat Otto. Afterwards, they learn from Skrunch that Qwark's real parents had been killed by defective Technomite equipment. Qwark tries to use Otto's machine to give Otto his intelligence, but Skrunch interferes and causes Otto to gain his intelligence instead. Back in Ratchet and Clank's apartment, the shrunken Ratchet clones are sold as toys, and the two keep the shrunken Qwark company while watching an advertisement commercial for the new toy line.",
        "keywords": [
            "exploration",
            "mascot",
            "death",
            "robots",
            "spaceship",
            "action-adventure",
            "backtracking",
            "artificial intelligence",
            "teleportation",
            "wall jump",
            "climbing",
            "explosion",
            "digital distribution",
            "anthropomorphism",
            "voice acting",
            "polygonal 3d",
            "upgradeable weapons",
            "checkpoints",
            "auto-aim",
            "stat tracking",
            "moving platforms",
            "destructible environment",
            "gliding",
            "falling object",
            "damage over time"
        ],
        "release_date": 2007,
        "entry_point_module": "worlds.rac_size_matters",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_rac_size_matters-0.7.2-py3-none-any.whl#sha256=5ca825cf08013e8ee20f7c0d1fb815618ff4c79cc26bca12eac45a1fe53f6cd4",
        "components": [
            {
                "name": "Ratchet & Clank: Size Matters Client",
                "type": "client",
                "description": "Launch the Client for connecting to Ratchet & Clank: Size Matters"
            }
        ],
        "disk_space_kb": 1749
    },
    "raft": {
        "igdb_id": "27082",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1xdc.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ardgp.png",
        "key_art_url": "",
        "game_name": "Raft",
        "igdb_name": "Raft",
        "age_rating": "12",
        "rating": [
            "Violence",
            "Blood"
        ],
        "player_perspectives": [
            "First person",
            "Third person"
        ],
        "genres": [
            "Simulator",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Survival",
            "Sandbox",
            "Open world"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PC (Microsoft Windows)",
            "PlayStation 5"
        ],
        "storyline": "Trapped on a small raft with nothing but a hook made of old plastic, players awake on a vast, blue ocean totally alone and with no land in sight! With a dry throat and an empty stomach, survival will not be easy!\n\nResources are tough to come by at sea: Players will have to make sure to catch whatever debris floats by using their trusty hook and when possible, scavenge the reefs beneath the waves and the islands above. However, thirst and hunger is not the only danger in the ocean\u2026 watch out for the man-eating shark determined to end your voyage!",
        "keywords": [
            "crafting",
            "bees"
        ],
        "release_date": 2022,
        "entry_point_module": "worlds.raft",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-04/worlds_raft-0.0.1-py3-none-any.whl#sha256=230d673870173ce543120c7a6f9ccec60db8eaf4c8640d52eafd6d4cae963126",
        "disk_space_kb": 19
    },
    "refunct": {
        "igdb_id": "13542",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5s15.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arb0x.png",
        "key_art_url": "",
        "game_name": "Refunct",
        "igdb_name": "Refunct",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Platform",
            "Puzzle",
            "Adventure",
            "Indie",
            "Arcade"
        ],
        "themes": [],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "relaxing",
            "3d platformer",
            "great soundtrack"
        ],
        "release_date": 2015,
        "entry_point_module": "worlds.refunct",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_refunct-2.2.0-py3-none-any.whl#sha256=14d90fc85bbbb832698b692ed7175f57c602aba7ef98da248ff093e4ec79d4c0",
        "disk_space_kb": 32
    },
    "residentevil2remake": {
        "igdb_id": "19686",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1ir3.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/qqrtgvipdy3t5xgc5u6q.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar4owf.png",
        "game_name": "Resident Evil 2 Remake",
        "igdb_name": "Resident Evil 2",
        "age_rating": "18",
        "rating": [
            "Strong Language",
            "Intense Violence",
            "Blood and Gore"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Shooter",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Horror",
            "Survival"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "iOS",
            "PlayStation 5",
            "Mac",
            "Xbox One"
        ],
        "storyline": "Players join rookie police officer Leon Kennedy and college student Claire Redfield, who are thrust together by a disastrous outbreak in Raccoon City that transformed its population into deadly zombies. Both Leon and Claire have their own separate playable campaigns, allowing players to see the story from both characters\u2019 perspectives. The fate of these two fan favorite characters is in the player's hands as they work together to survive and get to the bottom of what is behind the terrifying attack on the city.",
        "keywords": [
            "bloody",
            "available on - luna plus"
        ],
        "release_date": 2019,
        "entry_point_module": "worlds.residentevil2remake",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_residentevil2remake-0.3.5-py3-none-any.whl#sha256=a713d96c84ff23eccb4c01bcddeae2d5ba46c254345eb41a5f06c9bc6123832d",
        "disk_space_kb": 103
    },
    "residentevil3remake": {
        "igdb_id": "115115",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co22l7.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar6e9.png",
        "key_art_url": "",
        "game_name": "Resident Evil 3 Remake",
        "igdb_name": "Resident Evil 3",
        "age_rating": "18",
        "rating": [
            "Intense Violence",
            "Strong Language",
            "Blood and Gore"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Shooter",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Horror",
            "Survival"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "iOS",
            "PlayStation 5",
            "Mac",
            "Xbox One"
        ],
        "storyline": "A series of strange disappearances have been occurring in the American Midwest within a place called Racoon City. A specialist squad of the police force known as S.T.A.R.S. has been investigating the case, and have determined that the pharmaceutical company Umbrella and their biological weapon, the T-Virus, are behind the incidents. Jill Valentine and the other surviving S.T.A.R.S. members try to make this truth known, but find that the police department itself is under Umbrella's sway and their reports are rejected out of hand. With the viral plague spreading through the town and to her very doorstep, Jill is determined to survive. However, an extremely powerful pursuer has already been dispatched to eliminate her.",
        "keywords": [
            "monsters",
            "female protagonist",
            "alternate costumes",
            "recurring boss"
        ],
        "release_date": 2020,
        "entry_point_module": "worlds.residentevil3remake",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_residentevil3remake-0.2.7-py3-none-any.whl#sha256=e7f5693a90333832dfa4eda5c2279961c89e69aee2defb5ba85f44d2a40d70e4",
        "disk_space_mb": 1
    },
    "rimworld": {
        "igdb_id": "9789",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coaaqj.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ardhk.png",
        "key_art_url": "",
        "game_name": "Rimworld",
        "igdb_name": "RimWorld",
        "age_rating": "16",
        "rating": [
            "Blood",
            "Suggestive Themes",
            "Violence",
            "Use of Drugs and Alcohol"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Real Time Strategy (RTS)",
            "Simulator",
            "Strategy",
            "Indie"
        ],
        "themes": [
            "Science fiction",
            "Survival"
        ],
        "platforms": [
            "Linux",
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "RimWorld follows three survivors from a crashed space liner as they build a colony on a frontier world at the rim of known space. Inspired by the space western vibe of Firefly, the deep simulation of Dwarf Fortress, and the epic scale of Dune and Warhammer 40,000.\n\nManage colonists' moods, needs, thoughts, individual wounds, and illnesses. Engage in deeply-simulated small-team gunplay. Fashion structures, weapons, and apparel from metal, wood, stone, cloth, or exotic, futuristic materials. Fight pirate raiders, hostile tribes, rampaging animals and ancient killing machines. Discover a new generated world each time you play. Build colonies in biomes ranging from desert to jungle to tundra, each with unique flora and fauna. Manage and develop colonists with unique backstories, traits, and skills. Learn to play easily with the help of an intelligent and unobtrusive AI tutor.",
        "keywords": [
            "management"
        ],
        "release_date": 2018,
        "entry_point_module": "worlds.rimworld",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_rimworld-1.0.0-py3-none-any.whl#sha256=30d28604c6c3f27640aa113e8447b9189d2b08b29d16fb18b9e78cd81e51ea3f",
        "disk_space_kb": 32
    },
    "rogue_legacy": {
        "igdb_id": "3221",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co27fi.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ard4c.png",
        "key_art_url": "",
        "game_name": "Rogue Legacy",
        "igdb_name": "Rogue Legacy",
        "age_rating": "12",
        "rating": [
            "Fantasy Violence",
            "Crude Humor"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Puzzle",
            "Role-playing (RPG)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Comedy"
        ],
        "platforms": [
            "PlayStation 3",
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "PlayStation Vita",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "A cursed and ever-shifting castle looms over the land, its halls rumored to hold untold treasure and terrible secrets. Generation after generation, a single family sends its bravest members through the gates in search of glory, fortune, and answers, only for each adventurer to fall to the dungeon's traps, monsters, and guardians. But death is never the end of the family's quest. When one hero perishes, a descendant takes up the fight, inheriting the gold, gear, and hard-won knowledge of those who came before, and adding their own quirks to the bloodline. Each heir is unique, shaped by peculiar traits passed down through the generations, and every journey into the castle looks different from the last. Building up their ancestral manor and growing stronger with each fallen relative, this endless lineage of knights, mages, and rogues presses ever deeper into the shifting halls, determined to conquer the castle at last.",
        "keywords": [
            "ghosts",
            "exploration",
            "medieval",
            "magic",
            "minigames",
            "roguelike",
            "metroidvania",
            "death",
            "horse",
            "gambling",
            "female protagonist",
            "flight",
            "action-adventure",
            "side-scrolling",
            "multiple protagonists",
            "bird",
            "time limit",
            "traps",
            "pixel art",
            "wolf",
            "easter egg",
            "teleportation",
            "darkness",
            "explosion",
            "digital distribution",
            "countdown timer",
            "bow and arrow",
            "breaking the fourth wall",
            "pop culture reference",
            "game reference",
            "descendants of other characters",
            "royalty",
            "potion",
            "stat tracking",
            "secret area",
            "shielded enemies",
            "violent plants",
            "punctuation mark above head",
            "temporary invincibility",
            "boss assistance",
            "fire manipulation",
            "resized enemy",
            "lgbtq+"
        ],
        "release_date": 2013,
        "entry_point_module": "worlds.rogue_legacy",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_rogue_legacy-0.0.1-py3-none-any.whl#sha256=7c984bb49e0d4eeb7d58887ba212a2b4a2cb2463a55273dfa657ceb691a8bed7",
        "disk_space_kb": 16
    },
    "ror1": {
        "igdb_id": "3173",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2k2z.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ard5n.png",
        "key_art_url": "",
        "game_name": "Risk of Rain",
        "igdb_name": "Risk of Rain",
        "age_rating": "7",
        "rating": [
            "Alcohol Reference",
            "Fantasy Violence",
            "Mild Blood",
            "Mild Language"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Role-playing (RPG)",
            "Hack and slash/Beat 'em up",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Science fiction",
            "Survival"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "PlayStation Vita",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "After a space freighter is attacked and crashes onto a strange, uncharted planet, a lone survivor is left stranded amid its hostile wilds. Cut off and hunted by the world's ever-growing swarms of monsters, the survivor must scavenge the ship's scattered cargo for gear and fight to stay alive. With danger mounting the longer they linger, the survivor races to locate a teleporter and find a way off the deadly planet before its horrors overwhelm them.",
        "keywords": [
            "roguelike",
            "difficult",
            "time limit",
            "pixel art",
            "crowdfunding",
            "bow and arrow",
            "roguelite"
        ],
        "release_date": 2013,
        "entry_point_module": "worlds.ror1",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_ror1-0.0.1-py3-none-any.whl#sha256=68ca0cbd69203a624fe9372a5f7ba4f70d58ea11bc845f591ec32c4a17533b16",
        "disk_space_kb": 14
    },
    "ror2": {
        "igdb_id": "28512",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coaavb.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar758.png",
        "key_art_url": "",
        "game_name": "Risk of Rain 2",
        "igdb_name": "Risk of Rain 2",
        "age_rating": "12",
        "rating": [
            "Blood",
            "Drug Reference",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Shooter",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Survival"
        ],
        "platforms": [
            "Google Stadia",
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Risk of Rain 2 follows the crew of UES: Safe Travels as they try to find UES: Contact Light and any survivors along their path. They have to try and survive the hostile wildlife and environment as difficulty increases over time, navigating Petrichor V via the teleporters strewn across the entire planet. The crew loop endlessly through many distinct environments, but end upon the moon to defeat the final boss.\n\nWith each run, you\u2019ll learn the patterns of your foes, and even the longest odds can be overcome with enough skill. A unique scaling system means both you and your foes limitlessly increase in power over the course of a game\u2013what once was a bossfight will in time become a common enemy.\n\nMyriad survivors, items, enemies, and bosses return to Risk 2, and many new ones are joining the fight. Brand new survivors like the Artificer and MUL-T debut alongside classic survivors such as the Engineer, Huntress, and\u2013of course\u2013the Commando. With over 75 items to unlock and exploit, each run will keep you cleverly strategizing your way out of sticky situations.",
        "keywords": [
            "roguelite"
        ],
        "release_date": 2020,
        "entry_point_module": "worlds.ror2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_ror2-1.5.0-py3-none-any.whl#sha256=bd72c2859410de2a1c0e17ad9bac1f9d377ad114f129d9e217bb81097508e4c9",
        "disk_space_mb": 1
    },
    "rotn": {
        "igdb_id": "214492",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co94p5.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3ego.png",
        "key_art_url": "",
        "game_name": "Rift of the Necrodancer",
        "igdb_name": "Rift of the NecroDancer",
        "age_rating": "12",
        "rating": [],
        "player_perspectives": [
            "Side view",
            "Auditory"
        ],
        "genres": [
            "Music",
            "Role-playing (RPG)",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "minigames",
            "female protagonist",
            "cute"
        ],
        "release_date": 2025,
        "entry_point_module": "worlds.rotn",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_rotn-2.2.3-py3-none-any.whl#sha256=acc6fb1487a6426590cc120782ce79e25c4bf472f38e81e1e40276d55a248d06",
        "disk_space_kb": 22
    },
    "sadx": {
        "igdb_id": "192114",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4iln.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1nly.png",
        "key_art_url": "",
        "game_name": "Sonic Adventure DX",
        "igdb_name": "Sonic Adventure: Sonic Adventure DX Upgrade",
        "age_rating": "E",
        "rating": [
            "Animated Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "PlayStation 3",
            "PC (Microsoft Windows)",
            "Xbox 360"
        ],
        "storyline": "Doctor Robotnik seeks a new way to defeat his longtime nemesis Sonic and conquer the world. During his research, he learns about an entity called Chaos\u2014a creature that, thousands of years ago, helped to protect the Chao and the all-powerful Master Emerald, which balances the power of the seven Chaos Emeralds. When a tribe of echidnas sought to steal the power of the Emeralds, breaking the harmony they had with the Chao, Chaos retaliated by using the Emeralds' power to transform into a monstrous beast, Perfect Chaos, and wipe them out. Before it could destroy the world, Tikal, a young echidna who befriended Chaos, imprisoned it in the Master Emerald along with herself. Eggman releases Chaos and Sonic and his friends must act against Eggman's plans and prevent the monster from becoming more powerful.",
        "keywords": [],
        "release_date": 2010,
        "entry_point_module": "worlds.sadx",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_sadx-1.2.2-py3-none-any.whl#sha256=6799fd3b856cfa2ecc9a6058875e897a12aaeb8929638094bc6ce6a86a86adfe",
        "disk_space_mb": 4
    },
    "satisfactory": {
        "igdb_id": "90558",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co8tfy.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar57j.png",
        "key_art_url": "",
        "game_name": "Satisfactory",
        "igdb_name": "Satisfactory",
        "age_rating": "3",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Simulator",
            "Strategy",
            "Adventure"
        ],
        "themes": [
            "Science fiction",
            "Sandbox",
            "Open world"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PC (Microsoft Windows)",
            "PlayStation 5"
        ],
        "storyline": "An unnamed Pioneer employed by the megacorporation FICSIT Inc. is dropped from orbit onto the surface of an alien planet designated MASSAGE-2(AB)b. The drop pod malfunctions, and the Pioneer barely survives the landing, awakening with no memories. Guided by FICSIT's artificial intelligence, ADA, the Pioneer learns she is one of few to have landed successfully in the region. ADA instructs her to begin constructing infrastructure for \"\"Project Assembly,\"\" described only as part of a larger initiative called the Save the Day Program, intended to rescue Earth from an unspecified catastrophe.\n\nAs the Pioneer builds deeper into the planet's wilderness, she discovers mysterious alien artifacts that trigger strange mental contact with an unknown intelligence. Something on this world is trying to communicate, and the true nature of both the planet and FICSIT's mission may be more complex than a simple resource extraction operation.",
        "keywords": [
            "crafting"
        ],
        "release_date": 2024,
        "entry_point_module": "worlds.satisfactory",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_satisfactory-2.3.1-py3-none-any.whl#sha256=63a0a303d59a21bf36851d6016fc66c69cc25ab06656079c727a27f08e6bed68",
        "disk_space_mb": 1
    },
    "saving_princess": {
        "igdb_id": "358859",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coa7qr.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Saving Princess",
        "igdb_name": "Saving Princess",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform"
        ],
        "themes": [
            "Science fiction"
        ],
        "platforms": [
            "Android",
            "PC (Microsoft Windows)"
        ],
        "storyline": "",
        "keywords": [
            "metroidvania"
        ],
        "release_date": 2016,
        "entry_point_module": "worlds.saving_princess",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_saving_princess-1.0.0-py3-none-any.whl#sha256=3f1d6dbef13b4c35df0097dc810b42a80747ccd5e5370c16c01e4bffdea72fb1",
        "components": [
            {
                "name": "Saving Princess Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "sc2": {
        "igdb_id": "239",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1tnn.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/quwrneuc9810sa6hxsjo.png",
        "key_art_url": "",
        "game_name": "Starcraft 2",
        "igdb_name": "StarCraft II: Wings of Liberty",
        "age_rating": "16",
        "rating": [
            "Blood and Gore",
            "Language",
            "Suggestive Themes",
            "Use of Alcohol and Tobacco",
            "Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Real Time Strategy (RTS)",
            "Strategy"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Warfare"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "Jim Raynor, a marshal turned rebel, leads a vigilante crusade against the Terran Dominion and its ruler Arcturus Mengsk. Haunted by betrayal and the memory of allies lost, Raynor operates on the fringes of space, building his forces and searching for a way to bring down the regime.\n\nWhen old promises and new threats converge, Raynor is drawn into a conflict that stretches beyond the politics of the Dominion, forcing him to confront enemies both human and alien in a war that will determine the fate of the sector.",
        "keywords": [
            "aliens",
            "human",
            "side quests",
            "mercenary"
        ],
        "release_date": 2010,
        "entry_point_module": "worlds.sc2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_sc2-4.0.0-py3-none-any.whl#sha256=2838453149cca07c2e9bcd67cd2fc49dc04fe05fea4062516d690cea516b26d8",
        "components": [
            {
                "name": "Starcraft 2 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 336
    },
    "schedule_i": {
        "igdb_id": "328373",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co9adi.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3sas.png",
        "key_art_url": "",
        "game_name": "Schedule I",
        "igdb_name": "Schedule I",
        "age_rating": "18",
        "rating": [
            "Language",
            "Simulated Gambling",
            "Use of Drugs",
            "Violence"
        ],
        "player_perspectives": [
            "First person",
            "Third person"
        ],
        "genres": [
            "Simulator",
            "Strategy",
            "Indie"
        ],
        "themes": [
            "Action",
            "Open world"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PC (Microsoft Windows)"
        ],
        "storyline": "The player arrives in Hyland Point after their uncle Nelson is arrested by police and their RV is destroyed by a rival cartel called the Benzies. Left with nothing but a motel room, the player begins building a drug operation from scratch while receiving guidance from Nelson over payphone calls from prison. As the player's enterprise grows, the Benzies continue to threaten and attack, forcing a choice between paying tribute to the cartel or fighting back to reclaim the city territory by territory.",
        "keywords": [
            "3d",
            "crafting",
            "gambling",
            "management",
            "action-adventure"
        ],
        "release_date": 2025,
        "entry_point_module": "worlds.schedule_i",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_schedule_i-3.6.6-py3-none-any.whl#sha256=8a66cefba14088eb28f838b18a81c8dfd157c9d1821fe8d8c7b1882642ff4446",
        "disk_space_kb": 38
    },
    "shapez": {
        "igdb_id": "134826",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4tfx.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arxzw.png",
        "key_art_url": "",
        "game_name": "shapez",
        "igdb_name": "Shapez",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Simulator",
            "Strategy",
            "Indie"
        ],
        "themes": [
            "Sandbox"
        ],
        "platforms": [
            "Linux",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2020,
        "entry_point_module": "worlds.shapez",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_shapez-0.0.1-py3-none-any.whl#sha256=1e7615c9a93d15f607663db5471ce2c895b47607b040652d32f47a7038f73932",
        "disk_space_kb": 392
    },
    "shivers": {
        "igdb_id": "12477",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7a5z.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/aruss.png",
        "key_art_url": "",
        "game_name": "Shivers",
        "igdb_name": "Shivers",
        "age_rating": "7",
        "rating": [
            "Realistic Blood and Gore",
            "Realistic Blood"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Point-and-click",
            "Puzzle",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Horror"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 1995,
        "entry_point_module": "worlds.shivers",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_shivers-2.7.5-py3-none-any.whl#sha256=aacc4fd600d1b12b25ff25146118f7cf03229955fde19be76e2d36adde6c01c0",
        "disk_space_mb": 1
    },
    "shorthike": {
        "igdb_id": "116753",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co6e83.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar58k0.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar4l4d.png",
        "game_name": "A Short Hike",
        "igdb_name": "A Short Hike",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Fantasy",
            "Open world"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "The main character is Claire, a young anthropomorphic bird who travels to Hawk Peak Provincial Park, where her Aunt May works as a ranger, to spend days off. However, Claire cannot get cellphone reception unless she reaches the top of the peak, and is expecting an important call. For this reason, she decides to reach the highest point in the park.",
        "keywords": [
            "exploration",
            "casual",
            "3d",
            "fishing",
            "female protagonist",
            "flight",
            "forest",
            "stylized",
            "bird",
            "achievements",
            "time limit",
            "cute",
            "funny",
            "atmospheric",
            "snow",
            "relaxing",
            "3d platformer",
            "climbing",
            "great soundtrack",
            "anthropomorphism",
            "gliding",
            "controller support"
        ],
        "release_date": 2019,
        "entry_point_module": "worlds.shorthike",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_shorthike-0.0.1-py3-none-any.whl#sha256=b94a03339bb0b291b291db253d3af85e135538bbab0235d33ff0364e2a838637",
        "disk_space_kb": 13
    },
    "silksong": {
        "igdb_id": "115289",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cobebu.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar41sh.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar4pri.png",
        "game_name": "Hollow Knight: Silksong",
        "igdb_name": "Hollow Knight: Silksong",
        "age_rating": "7",
        "rating": [
            "Animated Blood",
            "Mild Language",
            "Fantasy Violence",
            "Mild Blood"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "Linux",
            "Nintendo Switch 2",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Play as Hornet, princess-protector of Hallownest, and adventure through a whole new kingdom ruled by silk and song! Captured and brought to this unfamiliar world, Hornet must battle foes and solve mysteries as she ascends on a deadly pilgrimage to the kingdom\u2019s peak.",
        "keywords": [
            "exploration",
            "2d",
            "metroidvania",
            "female protagonist",
            "side-scrolling",
            "achievements",
            "atmospheric",
            "sequel",
            "melee",
            "controller support",
            "interconnected-world"
        ],
        "release_date": 2025,
        "entry_point_module": "worlds.silksong",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_silksong-0.6.1-py3-none-any.whl#sha256=f83517c1874d949badfd8d241b2ce7035819149c013af87f6b07ae4fa7eaf09f",
        "disk_space_kb": 6663
    },
    "simpsonshitnrun": {
        "igdb_id": "2844",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2uk7.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar6gap.png",
        "game_name": "Simpsons Hit and Run",
        "igdb_name": "The Simpsons: Hit & Run",
        "age_rating": "T",
        "rating": [
            "Comic Mischief",
            "Mild Language",
            "Violence",
            "Crude Humor",
            "Alcohol Reference",
            "Cartoon Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Racing",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Comedy",
            "Open world"
        ],
        "platforms": [
            "Xbox",
            "Nintendo GameCube",
            "PC (Microsoft Windows)",
            "PlayStation 2"
        ],
        "storyline": "",
        "keywords": [
            "aliens",
            "ghosts",
            "time limit",
            "wall jump",
            "explosion",
            "countdown timer",
            "alternate costumes",
            "voice acting",
            "bink video",
            "human",
            "polygonal 3d",
            "breaking the fourth wall",
            "pop culture reference",
            "stat tracking",
            "destructible environment",
            "punctuation mark above head",
            "been here before",
            "fireworks",
            "lgbtq+"
        ],
        "release_date": 2003,
        "entry_point_module": "worlds.simpsonshitnrun",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-04/worlds_simpsonshitnrun-0.5.5-py3-none-any.whl#sha256=26f0f8a512684a695e0dd06b252d007d32c41da5f8446fa9700ae47f73d108b2",
        "components": [
            {
                "name": "Simpsons Hit & Run Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 583
    },
    "sims4": {
        "igdb_id": "3212",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3h3l.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ary47.png",
        "key_art_url": "",
        "game_name": "The Sims 4",
        "igdb_name": "The Sims 4",
        "age_rating": "12",
        "rating": [
            "Sexual Themes",
            "Crude Humor",
            "Violence"
        ],
        "player_perspectives": [
            "First person",
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Simulator"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Comedy",
            "Sandbox",
            "Romance"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One"
        ],
        "storyline": "Choose how Sims look, act, and dress. Determine how they\u2019ll live out each day. Design and build incredible homes for every family, then decorate with your favorite furnishings and d\u00e9cor. Travel to different neighborhoods where you can meet other Sims and learn about their lives. Discover beautiful locations with distinctive environments, and go on spontaneous adventures. Manage the ups and downs of Sims\u2019 everyday lives and see what happens when you play out realistic or fantastical scenarios. Tell your stories your way while developing relationships, pursuing careers and life aspirations, and immersing yourself in an extraordinary game where the possibilities are endless.",
        "keywords": [
            "casual",
            "management",
            "cute",
            "funny",
            "relaxing",
            "lgbtq+",
            "you can pet the dog"
        ],
        "release_date": 2014,
        "entry_point_module": "worlds.sims4",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_sims4-2.0.1-py3-none-any.whl#sha256=75db31b0754bfacdaded50e5d7ddc47feb2661d66024af8b375e5c1fa8f97eff",
        "components": [
            {
                "name": "The Sims 4 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 250
    },
    "skul": {
        "igdb_id": "127842",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Skul: The Hero Slayer",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.skul",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_skul-1.0.2-py3-none-any.whl#sha256=777f2254c82822de15b4a97f6b63341d03cb279ed2d8536739791c23af89768c",
        "disk_space_mb": 1
    },
    "slime_rancher": {
        "igdb_id": "16287",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co73i2.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar5ub7.png",
        "game_name": "Slime Rancher",
        "igdb_name": "Slime Rancher",
        "age_rating": "3",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter",
            "Simulator",
            "Strategy",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Open world"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One"
        ],
        "storyline": "Slime Rancher is the tale of Beatrix LeBeau, a plucky, young rancher who sets out for a life a thousand light years away from Earth on the \u2018Far, Far Range\u2019 where she tries her hand at making a living wrangling slimes.",
        "keywords": [
            "exploration",
            "female protagonist",
            "cute"
        ],
        "release_date": 2017,
        "entry_point_module": "worlds.slime_rancher",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-07/worlds_slime_rancher-0.3.2-py3-none-any.whl#sha256=df7b044f1988a4029608cb67331990c5541aac5ed1dd05b98eb413ddd9557d80",
        "disk_space_mb": 1
    },
    "sly1": {
        "igdb_id": "1798",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1p0r.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Sly Cooper and the Thievius Raccoonus",
        "igdb_name": "Sly Cooper and the Thievius Raccoonus",
        "age_rating": "7",
        "rating": [
            "Mild Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Stealth",
            "Comedy"
        ],
        "platforms": [
            "PlayStation 2"
        ],
        "storyline": "Sly Cooper comes from a long line of master thieves (the Cooper Clan) who only steal from other criminals, thus making them vigilantes. The Cooper family's heirloom, an ancient book by the name The Thievius Raccoonus, records all the secret moves and techniques from every member in the clan. On his 8th birthday, Sly was supposed to inherit the book and learn all of his family's ancient secrets which was supposed to help him become a master thief, however, a group of thugs by the name \"The Fiendish Five\" (led by Clockwerk, who is the arch-nemesis of the family clan) attack the Cooper household and kills Sly's parents and stole all of the pages from the Thievius Raccoonus. After that, the ruthless gang go their separate ways to commit dastardly crimes around the world. Sly is sent to an orphanage where he meets and teams up and forms a gang with two guys who become his lifelong best friends, Bentley, a technician, inventor and a talented mathematical hacker with encyclopedic knowledge who plays the role as the brains of the gang, and Murray, a huge husky cowardly guy with a ginormous appetite who plays the role as the brawns and the getaway driver of the gang. The three leave the orphanage together at age 16 to start their lives becoming international vigilante criminals together, naming themselves \"The Cooper Gang\". Sly swears one day to avenge his family and track down the Fiendish Five and steal back the Thievius Raccoonus. Two years later, the Cooper Gang head to Paris, France, to infiltrate Itnerpol (a police headquarters) in order to find the secret police file which stores details and information about the Fiendish Five but during the heist they are ambushed by Inspector Carmelita Fox (towards whom Sly develops a romantic attraction), a police officer who is affiliated with Interpol and is after the Cooper Gang. The gang manage to steal the police file and successfully escapes from her and the rest of the cops. With the secret police file finally in their hands, the Cooper Gang manage to track down the Fiendish Five.",
        "keywords": [
            "ghosts",
            "mascot",
            "death",
            "artificial intelligence",
            "dog",
            "talking animals",
            "climbing",
            "turtle",
            "anthropomorphism",
            "spider",
            "voice acting",
            "polygonal 3d",
            "skeletons",
            "descendants of other characters",
            "checkpoints",
            "unstable platforms",
            "melee",
            "moving platforms",
            "destructible environment",
            "gliding",
            "invisibility",
            "time trials",
            "fireworks"
        ],
        "release_date": 2002,
        "entry_point_module": "worlds.sly1",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_sly1-0.3.5-py3-none-any.whl#sha256=953526fc50e1f96c1d781256e2cb52871cbb27869bcf93a6f49ebcd17eafa5fe",
        "components": [
            {
                "name": "Sly 1 Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "sm": {
        "igdb_id": "1103",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5osy.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar5p7i.png",
        "game_name": "Super Metroid",
        "igdb_name": "Super Metroid",
        "age_rating": "7",
        "rating": [
            "Mild Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Thriller"
        ],
        "platforms": [
            "Super Nintendo Entertainment System",
            "Wii",
            "Wii U",
            "New Nintendo 3DS",
            "Super Famicom"
        ],
        "storyline": "After Samus completed her mission and eradicated the entire Metroid population on SR388 as commanded by the Galactic Federation (sans the Metroid Hatchling, which she nicknamed \"Baby\"), she brought the Hatchling to the Ceres Space Colony for research. However, shortly after she left, she received a distress signal from the Station and returned to investigate.\n\nWhen Samus arrives at the Space Science Academy where the Baby was being studied, she finds all the scientists slaughtered and the containment unit that held the Baby missing. Upon further exploration of the Station, she finds the Baby in a small capsule. As she approaches, Ridley appears and grabs the capsule. After a brief battle, Samus repels Ridley, and he activates a self-destruct sequence to destroy Ceres.\n\nAfter escaping the explosion, Ridley flees to Zebes, and Samus goes after him.",
        "keywords": [
            "aliens",
            "exploration",
            "2d",
            "metroidvania",
            "female protagonist",
            "action-adventure",
            "side-scrolling",
            "time limit",
            "pixel art",
            "wall jump",
            "darkness",
            "explosion",
            "countdown timer",
            "nintendo power",
            "damsel in distress",
            "save point",
            "unstable platforms",
            "real-time combat",
            "secret area",
            "liberation",
            "mercenary",
            "sequence breaking",
            "isolation",
            "interconnected-world"
        ],
        "release_date": 1994,
        "entry_point_module": "worlds.sm",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_sm-0.0.1-py3-none-any.whl#sha256=8051bd6addc9c859d25fe481b98255c2c350ea8a4bfce8c2421bf781e053801b",
        "disk_space_kb": 335
    },
    "sm64ex": {
        "igdb_id": "1074",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co721v.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3nab.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3na7.png",
        "game_name": "Super Mario 64",
        "igdb_name": "Super Mario 64",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Open world"
        ],
        "platforms": [
            "Wii",
            "Nintendo 64",
            "Wii U"
        ],
        "storyline": "On a bright, sunny day in the Mushroom Kingdom, Mario goes to visit the princess but finds her castle eerily empty. Leaping through pictures hanging from the walls, he enters 15 magical worlds in a quest to collect the 120 Power Stars pilfered by evil Bowser and save the day. The game's vast worlds teem with daunting obstacle courses, hidden items, puzzles, and more than 30 types of enemies. Take advantage of Mario's large selection of moves, including running, jumping, swimming, stomping, punching, and even backward somersaulting! Special caps give him short-lived powers, including the ability to fly.",
        "keywords": [
            "animals",
            "3d",
            "rabbit",
            "snow",
            "wall jump",
            "3d platformer",
            "climbing",
            "swimming",
            "digital distribution",
            "sprinting mechanics",
            "real-time combat",
            "underwater gameplay",
            "moving platforms",
            "speedrun",
            "linear gameplay",
            "retroachievements"
        ],
        "release_date": 1996,
        "entry_point_module": "worlds.sm64ex",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_sm64ex-0.0.1-py3-none-any.whl#sha256=e189d1f8acf4292a2ef836d06792f31a134fda6461c735b6c7ae071e5581c9f7",
        "disk_space_kb": 30
    },
    "sm64hacks": {
        "igdb_id": "1074",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co721v.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3nab.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3na7.png",
        "game_name": "SM64 Romhack",
        "igdb_name": "Super Mario 64",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Open world"
        ],
        "platforms": [
            "Wii",
            "Nintendo 64",
            "Wii U"
        ],
        "storyline": "On a bright, sunny day in the Mushroom Kingdom, Mario goes to visit the princess but finds her castle eerily empty. Leaping through pictures hanging from the walls, he enters 15 magical worlds in a quest to collect the 120 Power Stars pilfered by evil Bowser and save the day. The game's vast worlds teem with daunting obstacle courses, hidden items, puzzles, and more than 30 types of enemies. Take advantage of Mario's large selection of moves, including running, jumping, swimming, stomping, punching, and even backward somersaulting! Special caps give him short-lived powers, including the ability to fly.",
        "keywords": [
            "animals",
            "3d",
            "rabbit",
            "snow",
            "wall jump",
            "3d platformer",
            "climbing",
            "swimming",
            "digital distribution",
            "sprinting mechanics",
            "real-time combat",
            "underwater gameplay",
            "moving platforms",
            "speedrun",
            "linear gameplay",
            "retroachievements"
        ],
        "release_date": 1996,
        "entry_point_module": "worlds.sm64hacks",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_sm64hacks-1.1.15-py3-none-any.whl#sha256=0a22152c4be3df87295de4c946a72616414018b5dbebc26818796be4631f9f62",
        "disk_space_kb": 306
    },
    "sm_map_rando": {
        "igdb_id": "1103",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5osy.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar5p7i.png",
        "game_name": "Super Metroid Map Rando",
        "igdb_name": "Super Metroid",
        "age_rating": "7",
        "rating": [
            "Mild Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Thriller"
        ],
        "platforms": [
            "Super Nintendo Entertainment System",
            "Wii",
            "Wii U",
            "New Nintendo 3DS",
            "Super Famicom"
        ],
        "storyline": "After Samus completed her mission and eradicated the entire Metroid population on SR388 as commanded by the Galactic Federation (sans the Metroid Hatchling, which she nicknamed \"Baby\"), she brought the Hatchling to the Ceres Space Colony for research. However, shortly after she left, she received a distress signal from the Station and returned to investigate.\n\nWhen Samus arrives at the Space Science Academy where the Baby was being studied, she finds all the scientists slaughtered and the containment unit that held the Baby missing. Upon further exploration of the Station, she finds the Baby in a small capsule. As she approaches, Ridley appears and grabs the capsule. After a brief battle, Samus repels Ridley, and he activates a self-destruct sequence to destroy Ceres.\n\nAfter escaping the explosion, Ridley flees to Zebes, and Samus goes after him.",
        "keywords": [
            "aliens",
            "exploration",
            "2d",
            "metroidvania",
            "female protagonist",
            "action-adventure",
            "side-scrolling",
            "time limit",
            "pixel art",
            "wall jump",
            "darkness",
            "explosion",
            "countdown timer",
            "nintendo power",
            "damsel in distress",
            "save point",
            "unstable platforms",
            "real-time combat",
            "secret area",
            "liberation",
            "mercenary",
            "sequence breaking",
            "isolation",
            "interconnected-world"
        ],
        "release_date": 1994,
        "entry_point_module": "worlds.sm_map_rando",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_sm_map_rando-0.119.4-py3-none-any.whl#sha256=8974379985a8c1939b9e2daa81f2f1ba7e41b9c7d85640b19338d484957c5944",
        "disk_space_kb": 8100
    },
    "smo": {
        "igdb_id": "26758",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1mxf.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar4mb8.png",
        "key_art_url": "",
        "game_name": "Super Mario Odyssey",
        "igdb_name": "Super Mario Odyssey",
        "age_rating": "7",
        "rating": [
            "Cartoon Violence",
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Sandbox",
            "Open world"
        ],
        "platforms": [
            "Nintendo Switch 2",
            "Nintendo Switch"
        ],
        "storyline": "Bowser has kidnapped Princess Peach once again, but this time, he plans to force her into a royal wedding! Mario sets off on a globe-trotting adventure beyond the Mushroom Kingdom, teaming up with Cappy, a mysterious hat-shaped spirit from the Cap Kingdom whose sister Tiara was also taken by Bowser.\n\nTogether, they travel across vast and colorful kingdoms aboard the airship Odyssey, collecting Power Moons to fuel their journey. Using Cappy\u2019s powers, Mario can \u201ccapture\u201d enemies, objects, and creatures to gain their abilities, from a Goomba stack to a mighty T-Rex.\n\nFrom the bustling streets of New Donk City to the frozen peaks of the Snow Kingdom, Mario and Cappy must chase Bowser across the world to stop his forced wedding and rescue Peach and Tiara before it\u2019s too late.",
        "keywords": [
            "dinosaurs",
            "3d",
            "rabbit",
            "dog",
            "sequel",
            "wall jump",
            "3d platformer",
            "swimming",
            "alternate costumes",
            "deliberately retro",
            "checkpoints",
            "underwater gameplay",
            "behind the waterfall"
        ],
        "release_date": 2017,
        "entry_point_module": "worlds.smo",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_smo-1.7.7-py3-none-any.whl#sha256=0ec8d7855938dc6989bae46efc57439d44a959b4aa7992b4f89516e90457ed3e",
        "components": [
            {
                "name": "Super Mario Odyssey",
                "type": "client"
            }
        ],
        "disk_space_kb": 74
    },
    "sms": {
        "igdb_id": "1075",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob8q1.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3nbc.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3nb8.png",
        "game_name": "Super Mario Sunshine",
        "igdb_name": "Super Mario Sunshine",
        "age_rating": "3",
        "rating": [
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Sandbox"
        ],
        "platforms": [
            "Nintendo GameCube"
        ],
        "storyline": "Close your eyes and imagine\u2026soothing sunshine accompanied by the sound of waves gently breaking on the shore. High above, seagulls turn lazy circles in a clear blue sky. This is Isle Delfino.\n\nFar from the hustle and bustle of the Mushroom Kingdom, this island resort glitters like a gem in the waters of a southern sea.\n\nMario, Peach, and an entourage of Toads have come to Isle Delfino to relax and unwind. At least, that\u2019s their plan\u2026but when they arrive, they find things have gone horribly wrong...\n\nAccording to the island inhabitants, the person responsible for the mess has a round nose, a thick mustache, and a cap\u2026\n\nWhat? But\u2026that sounds like Mario!!\n\nThe islanders are saying that Mario's mess has polluted the island and caused their energy source, the Shine Sprites, to vanish.\n\nNow the falsely accused Mario has promised to clean up the island, but...how?\n\nNever fear! FLUDD, the latest invention from Gadd Science, Inc., can help Mario tidy up the island, take on baddies, and lend a nozzle in all kinds of sticky situations.\n\nCan Mario clean the island, capture the villain, and clear his good name? It\u2019s time for another Mario adventure to get started!",
        "keywords": [
            "ghosts",
            "dinosaurs",
            "3d",
            "death",
            "robots",
            "action-adventure",
            "time limit",
            "sequel",
            "giant insects",
            "wall jump",
            "3d platformer",
            "climbing",
            "swimming",
            "turtle",
            "explosion",
            "anthropomorphism",
            "alternate costumes",
            "voice acting",
            "human",
            "polygonal 3d",
            "damsel in distress",
            "descendants of other characters",
            "sprinting mechanics",
            "unstable platforms",
            "real-time combat",
            "underwater gameplay",
            "violent plants",
            "moving platforms",
            "been here before",
            "water level",
            "sleeping",
            "tentacles",
            "boss assistance",
            "linear gameplay",
            "gliding",
            "kidnapping",
            "foreshadowing",
            "retroachievements"
        ],
        "release_date": 2002,
        "entry_point_module": "worlds.sms",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_sms-0.6.6-py3-none-any.whl#sha256=4a929f99eed759216150b1f07a429cf36307264922f5f5be76714bd8ee4bef39",
        "components": [
            {
                "name": "Super Mario Sunshine Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 132
    },
    "smz3": {
        "igdb_id": "210231",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5zep.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "SMZ3",
        "igdb_name": "Super Metroid and A Link to the Past Crossover Randomizer",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Open world"
        ],
        "platforms": [
            "Super Nintendo Entertainment System"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2018,
        "entry_point_module": "worlds.smz3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_smz3-11.2.0-py3-none-any.whl#sha256=0c1c882e2923c25ddad23c4a20ad7b1b6ad578b85d11378b933a647dd3bd6b42",
        "disk_space_mb": 1
    },
    "soe": {
        "igdb_id": "1359",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co8kz6.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar5du7.png",
        "game_name": "Secret of Evermore",
        "igdb_name": "Secret of Evermore",
        "age_rating": "E",
        "rating": [
            "Mild Animated Violence"
        ],
        "player_perspectives": [
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Historical"
        ],
        "platforms": [
            "Super Nintendo Entertainment System"
        ],
        "storyline": "In Dr. Sidney Ruffleberg's old, decaying mansion, a boy and his dog stumble upon a mysterious machine. By sheer accident they are propelled into Evermore, a one-time utopia that now has become a confounding and deadly world. A world of prehistoric jungles, ancient civilizations, medieval kingdoms and futuristic cities. During his odyssey, the boy must master a variety of weapons, learn to harness the forces of alchemy, and make powerful allies to battle Evermore's diabolical monsters. What's more, his dog masters shape-changing to aid the quest. But even if they can muster enough skill and courage, even if they can uncover the mysterious clues, they can only find their way home by discovering the Secret of Evermore.",
        "keywords": [
            "medieval",
            "dog",
            "giant insects",
            "sprinting mechanics",
            "ambient music"
        ],
        "release_date": 1995,
        "entry_point_module": "worlds.soe",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_soe-0.50.1-py3-none-any.whl#sha256=0887b854e1181c17e662474190533f186b593a9169bb033c2f190b3b4426ca6e",
        "disk_space_mb": 1
    },
    "sonic_heroes": {
        "igdb_id": "4156",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co9olx.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar4l4l.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar4lch.png",
        "game_name": "Sonic Heroes",
        "igdb_name": "Sonic Heroes",
        "age_rating": "3",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Xbox",
            "PlayStation 3",
            "Nintendo GameCube",
            "PC (Microsoft Windows)",
            "PlayStation 2"
        ],
        "storyline": "Dr. Eggman has come back to challenge Sonic and crew again to defeat his new scheme. Sonic the Hedgehog, Miles \"Tails\" Prower, and Knuckles the Echidna gladly accept and race off to tackle the doctor's latest plan. Meanwhile, Rouge the Bat swings in on one of Eggman's old fortresses and discovers Shadow the Hedgehog encapsuled. After an odd encounter, Rouge, Shadow, and E-123 Omega join up to find out what happened to Shadow and to get revenge on Eggman.\nAt a resort, Amy Rose looks at an ad that shows Sonic in it with Chocola and Froggy, Cheese's and Big's best friends respectively. After getting over boredom, Amy, Cream the Rabbit, and Big the Cat decide to find Sonic and get what they want back. Elsewhere, in a run down building, the Chaotix Detective Agency receive a package that contains a walkie-talkie. Tempting them, Vector the Crocodile, Espio the Chameleon and Charmy Bee decide to work for this mysterious person, so they can earn some money.",
        "keywords": [
            "3d",
            "robots",
            "rabbit",
            "multiple protagonists",
            "achievements",
            "amnesia",
            "3d platformer",
            "explosion",
            "anthropomorphism",
            "voice acting",
            "checkpoints",
            "rock music",
            "moving platforms",
            "temporary invincibility",
            "retroachievements"
        ],
        "release_date": 2003,
        "entry_point_module": "worlds.sonic_heroes",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_sonic_heroes-2.2.0-py3-none-any.whl#sha256=e9d4e98c652076312f22fc0fce88c6067f7f6e1496e16322c47a180c7ca70dec",
        "disk_space_kb": 215
    },
    "sotn": {
        "igdb_id": "1128",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co53m8.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1nj5.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar52ms.png",
        "game_name": "Symphony of the Night",
        "igdb_name": "Castlevania: Symphony of the Night",
        "age_rating": "12",
        "rating": [
            "Animated Blood and Gore",
            "Animated Violence",
            "Violence",
            "Blood and Gore",
            "Cartoon Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Horror",
            "Open world"
        ],
        "platforms": [
            "PlayStation 3",
            "PlayStation",
            "PlayStation Portable",
            "Xbox 360"
        ],
        "storyline": "The game's story takes place during the year 1797, 5 years after the events of Rondo of Blood and begins with Richter Belmont's defeat of Count Dracula, mirroring the end of the former game. However, despite Dracula being defeated, Richter vanishes without a trace. Castlevania rises again five years later, and while there are no Belmonts to storm the castle, Alucard, the son of Dracula, awakens from his self-induced sleep, and decides to investigate what transpired during his slumber.\n\nMeanwhile, Maria Renard, Richter's sister-in-law, enters Castlevania herself to search for the missing Richter. She assists Alucard multiple times throughout the game.",
        "keywords": [
            "ghosts",
            "bloody",
            "gravity",
            "magic",
            "2d",
            "metroidvania",
            "death",
            "horse",
            "action-adventure",
            "side-scrolling",
            "multiple protagonists",
            "backtracking",
            "achievements",
            "multiple endings",
            "undead",
            "pixel art",
            "wolf",
            "nudity",
            "bats",
            "day/night cycle",
            "explosion",
            "digital distribution",
            "leveling up",
            "human",
            "polygonal 3d",
            "shopping",
            "skeletons",
            "descendants of other characters",
            "save point",
            "melee",
            "real-time combat",
            "a.i. companion",
            "secret area",
            "rock music",
            "rpg elements",
            "moving platforms",
            "sequence breaking",
            "villain",
            "shape-shifting",
            "speedrun",
            "completion percentage",
            "meme origin",
            "androgyny",
            "behind the waterfall",
            "isolation",
            "interconnected-world"
        ],
        "release_date": 1997,
        "entry_point_module": "worlds.sotn",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_sotn-0.8.16-py3-none-any.whl#sha256=57c50f1e7a053f719023beb151af3aeac43bde098b729b6d09975770c1660c6b",
        "disk_space_mb": 1
    },
    "spire": {
        "igdb_id": "296831",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co82c5.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar2w86.png",
        "key_art_url": "",
        "game_name": "Slay the Spire",
        "igdb_name": "Slay the Spire II",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Strategy",
            "Indie",
            "Card & Board Game"
        ],
        "themes": [
            "Fantasy"
        ],
        "platforms": [
            "Linux",
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "",
        "keywords": [
            "roguelike"
        ],
        "release_date": 2026,
        "entry_point_module": "worlds.spire",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_spire-2.3.5-py3-none-any.whl#sha256=c47e4edbb86d13c09b408aa49ff25ce85e160dcbd350fa277a597efe5a34e93c",
        "disk_space_mb": 1
    },
    "spyro3": {
        "igdb_id": "1578",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7t4m.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Spyro 3",
        "igdb_name": "Spyro: Year of the Dragon",
        "age_rating": "7",
        "rating": [
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Third person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Platform",
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "PlayStation 3",
            "PlayStation",
            "PlayStation Portable"
        ],
        "storyline": "The game follows the titular purple dragon Spyro as he travels to the Forgotten Worlds after 150 magical dragon eggs are stolen from the land of the dragons by an evil sorceress.",
        "keywords": [
            "minigames",
            "mascot",
            "flight",
            "multiple protagonists",
            "swimming",
            "sword & sorcery",
            "anthropomorphism",
            "polygonal 3d",
            "game reference",
            "cameo appearance",
            "real-time combat",
            "moving platforms",
            "gliding",
            "time trials"
        ],
        "release_date": 2000,
        "entry_point_module": "worlds.spyro3",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_spyro3-1.4.0-py3-none-any.whl#sha256=9292d1a90a2bfea864215e91e68a5572931d5f10a98b9699a662c381b552e6b0",
        "disk_space_kb": 73
    },
    "srb2": {
        "igdb_id": "341762",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coc442.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Sonic Robo Blast 2",
        "igdb_name": "Sonic Robo Blast 2",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Sega 32X"
        ],
        "storyline": "",
        "keywords": [
            "retroachievements"
        ],
        "release_date": 2024,
        "entry_point_module": "worlds.srb2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_srb2-1.7.3-py3-none-any.whl#sha256=54f259afeb4ba39705dee4eedc98257775c44d11716661b1b7a93a836687192a",
        "components": [
            {
                "name": "Sonic Robo Blast 2 Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 3
    },
    "ss": {
        "igdb_id": "534",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5wrj.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ljw0b0vf53aj3puyalvh.png",
        "key_art_url": "",
        "game_name": "Skyward Sword",
        "igdb_name": "The Legend of Zelda: Skyward Sword",
        "age_rating": "12",
        "rating": [
            "Fantasy Violence",
            "Animated Blood",
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Historical",
            "Open world"
        ],
        "platforms": [
            "Wii",
            "Wii U"
        ],
        "storyline": "In the floating island community of Skyloft, a young knight-in-training named Link lives above an endless sea of clouds, unaware of the surface world below. When his childhood friend Zelda is swept away by a mysterious dark tornado and pulled beneath the cloud barrier, Link is drawn to a sacred sword hidden within a statue of the goddess. The blade's spirit, Fi, reveals Link is the prophesied hero destined to confront a rising evil. He must descend to the long-abandoned surface lands to find Zelda before the self-proclaimed Demon Lord Ghirahim can use her to revive his imprisoned master, the ancient Demon King Demise, whose return would threaten all existence.",
        "keywords": [
            "medieval",
            "archery",
            "action-adventure",
            "campaign",
            "princess",
            "silent protagonist",
            "day/night cycle",
            "sword & sorcery",
            "human",
            "polygonal 3d",
            "bow and arrow",
            "damsel in distress",
            "potion",
            "auto-aim",
            "real-time combat",
            "mercenary",
            "violent plants",
            "androgyny",
            "context sensitive",
            "living inventory",
            "behind the waterfall",
            "monomyth"
        ],
        "release_date": 2011,
        "entry_point_module": "worlds.ss",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_ss-0.5.6-py3-none-any.whl#sha256=9d3aaad54cfc1e5995cab2c9d3f62a2a66f5647162bd9525645060c03b62adf6",
        "components": [
            {
                "name": "Skyward Sword Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "star_fox_64": {
        "igdb_id": "2591",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob8pu.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar21z9.png",
        "key_art_url": "",
        "game_name": "Star Fox 64",
        "igdb_name": "Star Fox 64",
        "age_rating": "7",
        "rating": [
            "Violence"
        ],
        "player_perspectives": [
            "First person",
            "Third person"
        ],
        "genres": [
            "Shooter"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "Wii",
            "Nintendo 64",
            "Wii U"
        ],
        "storyline": "Mad scientist Andross arises as the emperor of Venom and declares war on the entire Lylat System, starting with Corneria. General Pepper sends in the Star Fox team to protect the key planets of the Lylat System and stop Dr. Andross.",
        "keywords": [
            "gravity",
            "death",
            "robots",
            "spaceship",
            "flight",
            "multiple endings",
            "artificial intelligence",
            "wolf",
            "dog",
            "talking animals",
            "anthropomorphism",
            "voice acting",
            "polygonal 3d",
            "descendants of other characters",
            "a.i. companion",
            "secret area",
            "difficulty level",
            "villain",
            "auto-scrolling levels",
            "meme origin",
            "retroachievements"
        ],
        "release_date": 1997,
        "entry_point_module": "worlds.star_fox_64",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_star_fox_64-0.4.1-py3-none-any.whl#sha256=234736a3ada251dd5dcc5f297b18b55c41aa0d2097e9f53580cb72a34e425bfe",
        "components": [
            {
                "name": "Star Fox 64 Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "stardew_valley": {
        "igdb_id": "17000",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coa93h.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar7713.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar4yuh.png",
        "game_name": "Stardew Valley",
        "igdb_name": "Stardew Valley",
        "age_rating": "12",
        "rating": [
            "Fantasy Violence",
            "Mild Blood",
            "Mild Language",
            "Simulated Gambling",
            "Use of Tobacco",
            "Use of Alcohol",
            "Use of Alcohol and Tobacco"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Simulator",
            "Strategy",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Fantasy",
            "Business",
            "Sandbox",
            "Romance"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "Nintendo Switch 2",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac",
            "Wii U",
            "PlayStation Vita",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "You\u2019ve inherited your grandfather\u2019s old farm plot in Stardew Valley. Armed with hand-me-down tools and a few coins, you set out to begin your new life. Can you learn to live off the land and turn these overgrown fields into a thriving home? It won\u2019t be easy. Ever since Joja Corporation came to town, the old ways of life have all but disappeared. The community center, once the town\u2019s most vibrant hub of activity, now lies in shambles. But the valley seems full of opportunity. With a little dedication, you might just be the one to restore Stardew Valley to greatness!",
        "keywords": [
            "monsters",
            "animals",
            "minigames",
            "2d",
            "fishing",
            "crafting",
            "fairy",
            "achievements",
            "pixel art",
            "snow",
            "relaxing",
            "day/night cycle",
            "customizable characters",
            "deliberately retro",
            "controller support"
        ],
        "release_date": 2016,
        "entry_point_module": "worlds.stardew_valley",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_stardew_valley-8.2.0-py3-none-any.whl#sha256=96a5200d6de18bd4d54e3de61e51adaa3040a30978aebe65e4fb206265a4c8ac",
        "disk_space_kb": 599
    },
    "subnautica": {
        "igdb_id": "9254",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coa938.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar56k.png",
        "key_art_url": "",
        "game_name": "Subnautica",
        "igdb_name": "Subnautica",
        "age_rating": "7",
        "rating": [
            "Mild Language",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "First person",
            "Virtual Reality"
        ],
        "genres": [
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Science fiction",
            "Survival",
            "Open world"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "Nintendo Switch 2",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "SteamVR",
            "PlayStation 5",
            "Mac",
            "Oculus Rift",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "You have crash-landed on an alien ocean world, and the only way to go is down. Subnautica's oceans range from sun drenched shallow coral reefs to treacherous deep-sea trenches, lava fields, and bio-luminescent underwater rivers. Manage your oxygen supply as you explore kelp forests, plateaus, reefs, and winding cave systems. The water teems with life: Some of it helpful, much of it harmful.\n\nAfter crash landing in your Life Pod, the clock is ticking to find water, food, and to develop the equipment you need to explore. Collect resources from the ocean around you. Craft diving gear, lights, habitat modules, and submersibles. Venture deeper and further form to find rarer resources, allowing you to craft more advanced items.",
        "keywords": [
            "exploration",
            "swimming",
            "underwater gameplay"
        ],
        "release_date": 2018,
        "entry_point_module": "worlds.subnautica",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_subnautica-0.0.1-py3-none-any.whl#sha256=de25d3cd93883fdcf7ae43c38bc1ff76cc41573cc58f72522a3c887d793c61d8",
        "disk_space_kb": 22
    },
    "swr": {
        "igdb_id": "154",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3wj7.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar8f0.png",
        "key_art_url": "",
        "game_name": "Star Wars Episode I Racer",
        "igdb_name": "Star Wars: Episode I - Racer",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "First person",
            "Third person"
        ],
        "genres": [
            "Racing"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "PlayStation 4",
            "Nintendo 64",
            "PC (Microsoft Windows)",
            "Mac",
            "Xbox One",
            "Nintendo Switch",
            "Dreamcast"
        ],
        "storyline": "",
        "keywords": [
            "robots",
            "retroachievements"
        ],
        "release_date": 1999,
        "entry_point_module": "worlds.swr",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_swr-0.8.0-py3-none-any.whl#sha256=05ddc16787ba8673fe22164aee762020b51d3f69ad1dc5de5e05b8c91a6d0148",
        "disk_space_kb": 17
    },
    "taylorswift": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Taylor Swift Discography",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.taylorswift",
        "module_location": "https://github.com/benny-dreamly/Archipelago/releases/download/ts-1.5.0/worlds_taylorswift-1.5.0-py3-none-any.whl#sha256=a1f099f9f2eb0ffe3f2c143172e77e9db7d9f6e62674be46ae7834a00f3118ce",
        "disk_space_kb": 32
    },
    "tboir": {
        "igdb_id": "310643",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co8kxf.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar335q.png",
        "key_art_url": "",
        "game_name": "The Binding of Isaac Repentance",
        "igdb_name": "The Binding of Isaac: Repentance",
        "age_rating": "16",
        "rating": [
            "Blood and Gore",
            "Crude Humor",
            "Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Shooter",
            "Indie"
        ],
        "themes": [],
        "platforms": [
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 2021,
        "entry_point_module": "worlds.tboir",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_tboir-0.4.3-py3-none-any.whl#sha256=c5178d3c923558e106a544712d6ec70f17407d31601e73622bcdc23e5faaaba8",
        "components": [
            {
                "name": "Isaac Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "terraria": {
        "igdb_id": "1879",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coaamg.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar5kn.png",
        "key_art_url": "",
        "game_name": "Terraria",
        "igdb_name": "Terraria",
        "age_rating": "12",
        "rating": [
            "Mild Suggestive Themes",
            "Blood and Gore",
            "Use of Alcohol",
            "Cartoon Violence",
            "Suggestive Themes",
            "Violence",
            "Blood",
            "Alcohol Reference"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Simulator",
            "Strategy",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Science fiction",
            "Horror",
            "Survival",
            "Sandbox",
            "Open world"
        ],
        "platforms": [
            "Google Stadia",
            "PlayStation 3",
            "PlayStation 4",
            "Linux",
            "Nintendo 3DS",
            "Windows Phone",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac",
            "Wii U",
            "PlayStation Vita",
            "Xbox 360",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "exploration",
            "magic",
            "2d",
            "fishing",
            "crafting",
            "death",
            "rabbit",
            "flight",
            "action-adventure",
            "fairy",
            "undead",
            "pixel art",
            "snow",
            "teleportation",
            "climbing",
            "swimming",
            "bats",
            "day/night cycle",
            "sword & sorcery",
            "darkness",
            "explosion",
            "digital distribution",
            "customizable characters",
            "human",
            "bow and arrow",
            "loot gathering",
            "skeletons",
            "deliberately retro",
            "ice stage",
            "falling damage",
            "melee",
            "underwater gameplay",
            "violent plants",
            "merchants",
            "you can pet the dog",
            "bees"
        ],
        "release_date": 2011,
        "entry_point_module": "worlds.terraria",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_terraria-0.0.1-py3-none-any.whl#sha256=03e7d91fc8b45bc4ea0e7cb0fd68d821646e8b0aaee46c53ac31588eb1de4bc8",
        "disk_space_kb": 26
    },
    "tetrisattack": {
        "igdb_id": "2739",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2w6k.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Tetris Attack",
        "igdb_name": "Tetris Attack",
        "age_rating": "E",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Puzzle"
        ],
        "themes": [
            "Action",
            "Kids"
        ],
        "platforms": [
            "Super Nintendo Entertainment System"
        ],
        "storyline": "The story mode takes place in the world of Yoshi's Island, where Bowser and his minions have cursed all of Yoshi's friends. Playing as Yoshi, the player must defeat each of his friends in order to remove the curse. Once all friends have been freed, the game proceeds to a series of Bowser's minions, and then to Bowser himself. During these final matches, the player can select Yoshi or any of his friends to play out the stage.",
        "keywords": [
            "retroachievements"
        ],
        "release_date": 1996,
        "entry_point_module": "worlds.tetrisattack",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_tetrisattack-0.4.3-py3-none-any.whl#sha256=b10698ea2044b8e3d8aa429a70a9d2d8e5a6587c9a1c1fd28383764123cf0098",
        "disk_space_mb": 1
    },
    "timespinner": {
        "igdb_id": "28952",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co24ag.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar9y3.png",
        "key_art_url": "",
        "game_name": "Timespinner",
        "igdb_name": "Timespinner",
        "age_rating": "12",
        "rating": [
            "Fantasy Violence",
            "Sexual Themes",
            "Mild Language"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "PlayStation Vita",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "With her family murdered in front of her and the ancient Timespinner device destroyed, Lunais is suddenly transported into a unknown world, stranded with seemingly no hope of return. Using her power to control time, Lunais vows to take her revenge on the evil Lachiem Empire, but sometimes the course of history isn\u2019t quite as black and white as it seems...",
        "keywords": [
            "time travel",
            "metroidvania",
            "female protagonist",
            "action-adventure",
            "pixel art",
            "crowdfunding",
            "digital distribution",
            "deliberately retro",
            "merchants",
            "lgbtq+"
        ],
        "release_date": 2018,
        "entry_point_module": "worlds.timespinner",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_timespinner-1.38.1-py3-none-any.whl#sha256=e96eb2859b3cde16bd4b7178c16ab2741ab2eafe53bd03972a2d4ed7d05fe2ea",
        "disk_space_kb": 37
    },
    "tloz": {
        "igdb_id": "1022",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1uii.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar14l0.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3p2o.png",
        "game_name": "The Legend of Zelda",
        "igdb_name": "The Legend of Zelda",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Open world"
        ],
        "platforms": [
            "Family Computer Disk System",
            "Nintendo 3DS",
            "Wii",
            "Family Computer",
            "Wii U",
            "Nintendo Entertainment System"
        ],
        "storyline": "In one of the darkest times in the Kingdom of Hyrule, a young boy named Link takes on an epic quest to restore the fragmented Triforce of Wisdom and save the Princess Zelda from the clutches of the evil Ganon.",
        "keywords": [
            "fairy",
            "overworld",
            "meme origin",
            "retroachievements"
        ],
        "release_date": 1986,
        "entry_point_module": "worlds.tloz",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_tloz-1.0.0-py3-none-any.whl#sha256=7eff28bdf981583c639f1db1b05ec988174bcbced3797096937b021023004fe4",
        "disk_space_kb": 38
    },
    "tloz_ooa": {
        "igdb_id": "1041",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2tw1.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar31ph.png",
        "key_art_url": "",
        "game_name": "The Legend of Zelda - Oracle of Ages",
        "igdb_name": "The Legend of Zelda: Oracle of Ages",
        "age_rating": "7",
        "rating": [
            "Mild Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Game Boy Color",
            "Nintendo 3DS"
        ],
        "storyline": "A pall of Darkness has fallen over the land of Labrynna. The Sorceress of Shadows has captured the Oracle of Ages and is using her power to do evil. Link has been summoned to help and must travel back and forth in time to stop the Sorceress of Shadows and return Labrynna to its former glory.",
        "keywords": [
            "pirates",
            "ghosts",
            "time travel",
            "minigames",
            "death",
            "rabbit",
            "action-adventure",
            "witches",
            "fairy",
            "undead",
            "campaign",
            "princess",
            "silent protagonist",
            "climbing",
            "swimming",
            "sword & sorcery",
            "explosion",
            "anthropomorphism",
            "shopping",
            "damsel in distress",
            "disorientation zone",
            "descendants of other characters",
            "side quests",
            "real-time combat",
            "shielded enemies",
            "walking through walls",
            "conveyor belt",
            "punctuation mark above head",
            "sequence breaking",
            "villain",
            "time paradox",
            "context sensitive",
            "status effects",
            "behind the waterfall"
        ],
        "release_date": 2001,
        "entry_point_module": "worlds.tloz_ooa",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_tloz_ooa-2.0.1-py3-none-any.whl#sha256=a58130750ba6d04e3d98d37477d37c1bfd5dd9299efe7e5cded6428a51d67781",
        "disk_space_kb": 227
    },
    "tloz_oos": {
        "igdb_id": "1032",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2tw0.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar31pk.png",
        "key_art_url": "",
        "game_name": "The Legend of Zelda - Oracle of Seasons",
        "igdb_name": "The Legend of Zelda: Oracle of Seasons",
        "age_rating": "7",
        "rating": [
            "Mild Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Game Boy Color",
            "Nintendo 3DS"
        ],
        "storyline": "The land of Holodrum is slowly withering. Onox, the General of Darkness, has imprisoned the Oracle of Seasons and is draining the very life out of the land. With the seasons in tumult and the forces of evil running rampant, the world looks for a hero... and finds Link. His quest won't be easy - he'll have to master the seasons themselves if he's to turn back the evil tide.",
        "keywords": [
            "pirates",
            "time travel",
            "magic",
            "mascot",
            "death",
            "action-adventure",
            "witches",
            "fairy",
            "backtracking",
            "multiple endings",
            "undead",
            "campaign",
            "princess",
            "pixel art",
            "dog",
            "teleportation",
            "silent protagonist",
            "climbing",
            "sword & sorcery",
            "digital distribution",
            "anthropomorphism",
            "world map",
            "cat",
            "shopping",
            "bow and arrow",
            "damsel in distress",
            "disorientation zone",
            "side quests",
            "potion",
            "real-time combat",
            "secret area",
            "walking through walls",
            "villain",
            "fetch quests",
            "poisoning",
            "context sensitive",
            "status effects",
            "damage over time"
        ],
        "release_date": 2001,
        "entry_point_module": "worlds.tloz_oos",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-27/worlds_tloz_oos-26.2.3-py3-none-any.whl#sha256=16fe47933dfec0c639165a7c927d4868af20d85b42770fbdded8ac64f4a7a536",
        "components": [
            {
                "name": "TLOZ Oracle sprite editor",
                "type": "tool",
                "description": "An UI to extract and manipulates Link's sprite in Oracle of Seasons and Ages.\nEditing the sprite should be done with an external program."
            }
        ],
        "disk_space_kb": 313
    },
    "tloz_ph": {
        "igdb_id": "1037",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3ocu.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/atulchizv5c4ezn2gjob.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3p2i.png",
        "game_name": "The Legend of Zelda - Phantom Hourglass",
        "igdb_name": "The Legend of Zelda: Phantom Hourglass",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Wii U",
            "Nintendo DS"
        ],
        "storyline": "Many months have passed since the events of The Legend of Zelda: The Wind Waker, and Link, Tetra and Tetra\u2019s band of pirates have set sail in search of new lands. They come across a patch of ocean covered in a dense fog, in which they discover an abandoned ship. Tetra falls into danger when she explores the ship alone, and Link falls into the ocean when he attempts to rescue her. When he washes up unconscious on the shores of a mysterious island, he is awakened by the sound of a fairy\u2019s voice. With the aid of this fairy, he sets off to find Tetra \u2013 and his way back to the seas he once knew.",
        "keywords": [
            "pirates",
            "exploration",
            "minigames",
            "mascot",
            "death",
            "action-adventure",
            "fairy",
            "backtracking",
            "time limit",
            "campaign",
            "princess",
            "amnesia",
            "silent protagonist",
            "countdown timer",
            "world map",
            "human",
            "polygonal 3d",
            "shopping",
            "bow and arrow",
            "damsel in distress",
            "saving the world",
            "side quests",
            "potion",
            "grapple",
            "real-time combat",
            "moving platforms",
            "been here before",
            "boss assistance",
            "fetch quests",
            "fast traveling",
            "context sensitive",
            "damage over time",
            "monomyth",
            "bees"
        ],
        "release_date": 2007,
        "entry_point_module": "worlds.tloz_ph",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-16/worlds_tloz_ph-0.10.3-py3-none-any.whl#sha256=77aadcacc432f7daff6f2c4ec21ce6f8b8f81e9a9cb68bae90ff2975432bf1e9",
        "disk_space_kb": 2589
    },
    "tloz_st": {
        "igdb_id": "1038",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3oj6.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Spirit Tracks",
        "igdb_name": "The Legend of Zelda: Spirit Tracks",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Wii U",
            "Nintendo DS"
        ],
        "storyline": "Apprentice engineer Link is ready to travel to Hyrule Castle and receive his engineer's license. During the ceremony, Zelda slips Link a note warning him not to trust the Chancellor and to help her reach the Spirit Tower. The land's Spirit Tracks, mystical railway tracks that cover the land, have been disappearing and she suspects that the Chancellor is the cause. While heading to the Tower, the Chancellor intercepts them and proves Zelda's suspicions right: he casts a magic spell on her, splitting her body from her soul. Link and Zelda must work together to return Zelda to normal and save Hyrule once again.",
        "keywords": [
            "pirates",
            "action-adventure",
            "fairy",
            "backtracking",
            "multiple endings",
            "campaign",
            "princess",
            "silent protagonist",
            "explosion",
            "world map",
            "human",
            "polygonal 3d",
            "damsel in distress",
            "disorientation zone",
            "real-time combat",
            "coming of age",
            "monomyth",
            "bees"
        ],
        "release_date": 2009,
        "entry_point_module": "worlds.tloz_st",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-04/worlds_tloz_st-0.8.4-py3-none-any.whl#sha256=c8501afd51251b05eddb6483bfe803fed5b940179d10f021a1221a953f0f08e8",
        "disk_space_kb": 5062
    },
    "tmc": {
        "igdb_id": "1035",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3nsk.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/k549wqp7tdykmirucr0v.png",
        "key_art_url": "",
        "game_name": "The Minish Cap",
        "igdb_name": "The Legend of Zelda: The Minish Cap",
        "age_rating": "3",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Nintendo 3DS",
            "Wii U",
            "Game Boy Advance"
        ],
        "storyline": "While at a festival with Princess Zelda, Link encounters a mysterious mage called Vaati who turns the princess to stone. Helpless to stop them, Link is asked by the king to meet with a race of tiny people known as the Minish, who may be able to help with their predicament. On his travels, Link teams up with a talking cap called Ezlo, who is able to shrink Link to the size of a Minish so that he can meet with them. With his newfound abilities, Link must save the kingdom from Vaati's menace.",
        "keywords": [
            "ghosts",
            "magic",
            "mascot",
            "death",
            "maze",
            "gambling",
            "action-adventure",
            "witches",
            "fairy",
            "bird",
            "backtracking",
            "time limit",
            "undead",
            "traps",
            "campaign",
            "princess",
            "pixel art",
            "dog",
            "teleportation",
            "silent protagonist",
            "climbing",
            "swimming",
            "sword & sorcery",
            "darkness",
            "explosion",
            "digital distribution",
            "anthropomorphism",
            "countdown timer",
            "world map",
            "cat",
            "shopping",
            "bow and arrow",
            "damsel in distress",
            "upgradeable weapons",
            "breaking the fourth wall",
            "pop culture reference",
            "game reference",
            "disorientation zone",
            "descendants of other characters",
            "ice stage",
            "unstable platforms",
            "saving the world",
            "side quests",
            "royalty",
            "potion",
            "melee",
            "grapple",
            "real-time combat",
            "secret area",
            "unbeatable enemies",
            "shielded enemies",
            "coming of age",
            "moving platforms",
            "punctuation mark above head",
            "sequence breaking",
            "villain",
            "been here before",
            "sleeping",
            "multiple enemy boss fights",
            "boss assistance",
            "fetch quests",
            "gliding",
            "poisoning",
            "resized enemy",
            "fast traveling",
            "living inventory",
            "falling object",
            "status effects",
            "behind the waterfall",
            "foreshadowing",
            "damage over time",
            "monomyth"
        ],
        "release_date": 2004,
        "entry_point_module": "worlds.tmc",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_tmc-0.3.1-py3-none-any.whl#sha256=1c549d98f0f917d1f6fdd8e1f565164cfb134a0f00775218037a4238a5030640",
        "disk_space_mb": 1
    },
    "toontown": {
        "igdb_id": "25326",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co28yv.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Toontown",
        "igdb_name": "Toontown Online",
        "age_rating": "3",
        "rating": [
            "Cartoon Violence",
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Role-playing (RPG)"
        ],
        "themes": [
            "Comedy",
            "Open world"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "Toontown Online's story centers on an ongoing battle between a population of cartoon animals known as the Toons and a collection of business-minded robots known as the Cogs who are trying to take over the town. Players would choose and customize their own toon and go on to complete Toontasks, play mini-games, and fight the Cogs.",
        "keywords": [
            "minigames"
        ],
        "release_date": 2003,
        "entry_point_module": "worlds.toontown",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_toontown-0.21.0-py3-none-any.whl#sha256=e33d2d8b23af897d3a2f64fc7fff8079c925e3f23511dec8b4102aabd983e950",
        "disk_space_kb": 76
    },
    "tracker": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Universal Tracker",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.tracker",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_tracker-0.3.10-py3-none-any.whl#sha256=163da41fbe6c679b85282e0bdf092f636e63bcad116d327a1e42b16478703b05",
        "components": [
            {
                "name": "Universal Tracker",
                "type": "client"
            }
        ],
        "disk_space_kb": 102
    },
    "tracker_addons": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Universal Tracker Addons",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.tracker_addons",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_tracker_addons-0.1.5-py3-none-any.whl#sha256=cdebc4169fdee5150eec1113456b475db7416af0e3c0e8b7d24afb5562f34a29",
        "disk_space_kb": 5
    },
    "trackmania": {
        "igdb_id": "133807",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cobh9g.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar58yt.png",
        "key_art_url": "",
        "game_name": "Trackmania",
        "igdb_name": "Trackmania",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "First person",
            "Third person"
        ],
        "genres": [
            "Racing",
            "Sport",
            "Arcade"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Xbox One"
        ],
        "storyline": "",
        "keywords": [
            "3d",
            "flight",
            "stylized",
            "campaign",
            "polygonal 3d",
            "underwater gameplay",
            "time trials",
            "controller support",
            "available on - luna plus"
        ],
        "release_date": 2020,
        "entry_point_module": "worlds.trackmania",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_trackmania-1.3.2-py3-none-any.whl#sha256=70b739c7b7c2536fa81d24c91bb477df644b9d2d5e47501b91574df768afc1ca",
        "components": [
            {
                "name": "Trackmania Client",
                "type": "client"
            }
        ],
        "disk_space_mb": 1
    },
    "ttyd": {
        "igdb_id": "3349",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co25us.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar21zk.png",
        "key_art_url": "",
        "game_name": "Paper Mario: The Thousand-Year Door",
        "igdb_name": "Paper Mario: The Thousand-Year Door",
        "age_rating": "7",
        "rating": [
            "Mild Cartoon Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Science fiction",
            "Comedy"
        ],
        "platforms": [
            "Nintendo GameCube"
        ],
        "storyline": "In the seaside town of Rogueport, Princess Peach acquires a mysterious treasure map said to point to a great fortune hidden behind the fabled Thousand-Year Door, sealed beneath ruins built atop a town that sank long ago. Peach sends the map to Mario, but she is soon kidnapped by an alien group called the X-Nauts who are after the same treasure. Mario travels to Rogueport and learns that the map reveals the locations of seven Crystal Stars needed to open the door. Gathering allies along the way, he sets out to collect the stars, rescue the princess, and uncover the secret of what lies behind the Thousand-Year Door.",
        "keywords": [
            "ghosts",
            "dinosaurs",
            "gravity",
            "magic",
            "mascot",
            "turn-based",
            "death",
            "2.5d",
            "maze",
            "backtracking",
            "undead",
            "princess",
            "easter egg",
            "sequel",
            "silent protagonist",
            "bats",
            "turtle",
            "anthropomorphism",
            "alternate costumes",
            "leveling up",
            "human",
            "polygonal 3d",
            "damsel in distress",
            "upgradeable weapons",
            "breaking the fourth wall",
            "party system",
            "save point",
            "side quests",
            "royalty",
            "melee",
            "secret area",
            "unbeatable enemies",
            "self-referential humor",
            "violent plants",
            "moving platforms",
            "villain",
            "recurring boss",
            "sleeping",
            "tentacles",
            "temporary invincibility",
            "boss assistance",
            "fetch quests",
            "linear gameplay",
            "gliding",
            "kidnapping",
            "poisoning",
            "fire manipulation",
            "resized enemy",
            "battle screen",
            "foreshadowing",
            "hidden room",
            "interconnected-world"
        ],
        "release_date": 2004,
        "entry_point_module": "worlds.ttyd",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_ttyd-0.15.0-py3-none-any.whl#sha256=224e4c9cbed75947efce5509e12d0e1bab51c1d6f454e42b41441a1f83917a51",
        "components": [
            {
                "name": "TTYDClient",
                "type": "client",
                "description": "Open the Paper Mario: The Thousand-Year Door client."
            }
        ],
        "disk_space_kb": 4137
    },
    "tunic": {
        "igdb_id": "23733",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/td1t8kb33gyo8mvhl2pc.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arklp.png",
        "key_art_url": "",
        "game_name": "TUNIC",
        "igdb_name": "Tunic",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Role-playing (RPG)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "Nintendo Switch 2",
            "PC (Microsoft Windows)",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Tunic is an action adventure game about a small fox in a big world, who must explore the countryside, fight monsters, and discover secrets. Crafted to evoke feelings of classic action adventure games, Tunic will challenge the player with unique items, skillful combat techniques, and arcane mysteries as our hero forges their way through an intriguing new world.",
        "keywords": [
            "exploration",
            "3d",
            "difficult",
            "forest",
            "stylized",
            "achievements",
            "cute",
            "atmospheric",
            "great soundtrack",
            "digital distribution",
            "anthropomorphism",
            "melee",
            "secret area",
            "controller support",
            "soulslike"
        ],
        "release_date": 2022,
        "entry_point_module": "worlds.tunic",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-13/worlds_tunic-5.0.2-py3-none-any.whl#sha256=f226dff0d744975efafe1c680b7445ebabd1717fc5caf4a5dc550ccfaf5d09a9",
        "disk_space_kb": 157
    },
    "twilight_princess": {
        "igdb_id": "134014",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3w1h.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar21yd.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3p34.png",
        "game_name": "Twilight Princess",
        "igdb_name": "The Legend of Zelda: Twilight Princess",
        "age_rating": "12",
        "rating": [
            "Fantasy Violence",
            "Animated Blood"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Wii"
        ],
        "storyline": "Link, a young farm boy whose tasks consist of herding goats to watching children in Ordon village, is asked by the mayor to run an errand in Castle Town. But things went strange that day: the land becomes dark and strange creatures appear from another world called the Twilight Realm which turns most people into ghosts. Unlike the others, Link transforms into a wolf but is captured. A mysterious figure named Midna helps him break free, and with the aid of her magic, they set off to free the land from the shadows. Link must explore the vast land of Hyrule and uncover the mystery behind its plunge into darkness.",
        "keywords": [],
        "release_date": 2006,
        "entry_point_module": "worlds.twilight_princess",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-16/worlds_twilight_princess-0.4.0-py3-none-any.whl#sha256=584badf8423b7a40250850977926026e12edb7b018134634a5eb8929f6f93f72",
        "components": [
            {
                "name": "Twilight Princess Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 132
    },
    "tww": {
        "igdb_id": "1033",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3ohz.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/i7k5nlgcqgpahxwy1vgj.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3p3f.png",
        "game_name": "The Wind Waker",
        "igdb_name": "The Legend of Zelda: The Wind Waker",
        "age_rating": "7",
        "rating": [
            "Violence"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Nintendo GameCube"
        ],
        "storyline": "Set hundreds of years after the events of Ocarina of Time, The Wind Waker finds the hero Link living with his grandmother on the Outset Island, one of the many small islands lost amidst the waters of the Great Sea. On his tenth birthday, Link encounters a giant bird carrying a girl. He rescues the girl, but as a result his own sister is taken away by the bird. The girl is a pirate captain named Tetra, who agrees to help Link find and rescue his sister. During the course of their journey, the two of them realize that a powerful, legendary evil is active again, and must find a way to stop him.",
        "keywords": [
            "archery",
            "action-adventure",
            "fairy",
            "day/night cycle",
            "sword & sorcery",
            "auto-aim",
            "living inventory",
            "retroachievements"
        ],
        "release_date": 2002,
        "entry_point_module": "worlds.tww",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_tww-3.1.0-py3-none-any.whl#sha256=363e5e5811941c9ecaf5e56635ea4b689992ded90af1d88c15bf80744ec022a6",
        "components": [
            {
                "name": "The Wind Waker Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 222
    },
    "tyrian": {
        "igdb_id": "14432",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2zg1.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Tyrian",
        "igdb_name": "Tyrian 2000",
        "age_rating": "E",
        "rating": [
            "Animated Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Shooter",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Science fiction"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac",
            "DOS"
        ],
        "storyline": "",
        "keywords": [
            "pixel art"
        ],
        "release_date": 1999,
        "entry_point_module": "worlds.tyrian",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_tyrian-1.0.5-py3-none-any.whl#sha256=f44f37339319b709789d2b49f55c67968bf3f5d7e7869e44b4681e83a4040bcb",
        "disk_space_mb": 1
    },
    "ucg": {
        "igdb_id": "323318",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coce3e.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Uncanny Cat Golf",
        "igdb_name": "Uncanny Cat Golf",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Sport",
            "Indie"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "Linux",
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "",
        "keywords": [
            "cat"
        ],
        "release_date": 2026,
        "entry_point_module": "worlds.ucg",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-13/worlds_ucg-1.4.1-py3-none-any.whl#sha256=2168080f0170d3ed4ac74b376f30f4ee1996c7fc6dbdfdc8717f10ecb0f822cb",
        "disk_space_kb": 39
    },
    "ufo50": {
        "igdb_id": "54555",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co24v0.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1udh.png",
        "key_art_url": "",
        "game_name": "UFO 50",
        "igdb_name": "UFO 50",
        "age_rating": "12",
        "rating": [
            "Blood",
            "Violence",
            "Simulated Gambling",
            "Use of Drugs"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Puzzle",
            "Role-playing (RPG)",
            "Strategy",
            "Adventure",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Nintendo Switch"
        ],
        "storyline": "",
        "keywords": [
            "digital distribution",
            "deliberately retro"
        ],
        "release_date": 2024,
        "entry_point_module": "worlds.ufo50",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-27/worlds_ufo50-0.4.0-py3-none-any.whl#sha256=b36386ed7d890b8e5e60a9f667a6e50a77b8a45a53b1aa974e6bf3b95dc1aa87",
        "components": [
            {
                "name": "UFO 50",
                "type": "client"
            }
        ],
        "disk_space_kb": 74
    },
    "ultrakill": {
        "igdb_id": "124333",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co46s3.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arlq1.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar75mo.png",
        "game_name": "ULTRAKILL",
        "igdb_name": "Ultrakill",
        "age_rating": "M",
        "rating": [
            "Violence",
            "Blood and Gore"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Shooter",
            "Platform",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Science fiction"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "Mankind has gone extinct and the only beings left on earth are machines fueled by blood.\nBut now that blood is starting to run out on the surface...\n\nMachines are racing to the depths of Hell in search of more.",
        "keywords": [
            "bloody",
            "robots",
            "stylized",
            "silent protagonist",
            "great soundtrack",
            "rock music",
            "available on - luna plus"
        ],
        "release_date": 2020,
        "entry_point_module": "worlds.ultrakill",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_ultrakill-3.5.7-py3-none-any.whl#sha256=4116f35ece701ca5713d7c338c60b46dbc94e766afa828a591170b66f93a53fa",
        "disk_space_kb": 53
    },
    "undertale": {
        "igdb_id": "12517",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob1t2.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar4vc.png",
        "key_art_url": "",
        "game_name": "Undertale",
        "igdb_name": "Undertale",
        "age_rating": "12",
        "rating": [
            "Mild Blood",
            "Mild Language",
            "Use of Tobacco",
            "Simulated Gambling",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Puzzle",
            "Role-playing (RPG)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Fantasy",
            "Horror",
            "Comedy",
            "Drama"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "PlayStation Vita",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "\"A long time ago, two races ruled peacefully over the Earth: HUMANS and MONSTERS. One day, a terrible war broke out between the two races. After a long battle, the humans were victorious. They sealed the monsters underground with a magical spell.\n\nIn the year 201X, a small child scales Mt. Ebott. It is said that those who climb the mountain never return.\n\nSeeking refuge from the rainy weather, the child enters a cave and discovers an enormous hole.\n\nMoving closer to get a better look... the child falls in.\n\nNow, our story begins.\"",
        "keywords": [
            "retro",
            "2d",
            "turn-based",
            "backtracking",
            "multiple endings",
            "cute",
            "funny",
            "pixel art",
            "story rich",
            "great soundtrack",
            "anthropomorphism",
            "leveling up",
            "breaking the fourth wall",
            "skeletons",
            "plot twist",
            "fast traveling",
            "you can pet the dog"
        ],
        "release_date": 2015,
        "entry_point_module": "worlds.undertale",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_undertale-0.0.1-py3-none-any.whl#sha256=6535272fe4eb6890a3886669601042aed53559b1a1421ff563c4b360d04d81f7",
        "components": [
            {
                "name": "Undertale Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 541
    },
    "undertale_beta": {
        "igdb_id": "12517",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/cob1t2.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar76k9.png",
        "key_art_url": "",
        "game_name": "Undertale Beta",
        "igdb_name": "Undertale",
        "age_rating": "12",
        "rating": [
            "Mild Blood",
            "Mild Language",
            "Use of Tobacco",
            "Simulated Gambling",
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Puzzle",
            "Role-playing (RPG)",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Fantasy",
            "Horror",
            "Comedy",
            "Drama"
        ],
        "platforms": [
            "PlayStation 4",
            "Linux",
            "PC (Microsoft Windows)",
            "Mac",
            "PlayStation Vita",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "\"A long time ago, two races ruled peacefully over the Earth: HUMANS and MONSTERS. One day, a terrible war broke out between the two races. After a long battle, the humans were victorious. They sealed the monsters underground with a magical spell.\n\nIn the year 201X, a small child scales Mt. Ebott. It is said that those who climb the mountain never return.\n\nSeeking refuge from the rainy weather, the child enters a cave and discovers an enormous hole.\n\nMoving closer to get a better look... the child falls in.\n\nNow, our story begins.\"",
        "keywords": [
            "retro",
            "2d",
            "turn-based",
            "backtracking",
            "multiple endings",
            "cute",
            "funny",
            "pixel art",
            "story rich",
            "great soundtrack",
            "anthropomorphism",
            "leveling up",
            "breaking the fourth wall",
            "skeletons",
            "plot twist",
            "fast traveling",
            "you can pet the dog"
        ],
        "release_date": 2015,
        "entry_point_module": "worlds.undertale_beta",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_undertale_beta-2.0.0-py3-none-any.whl#sha256=0e219aeb8fec4805c0bc84893f8b4526f779961162c0c83c792a7a53b2f73606",
        "components": [
            {
                "name": "Undertale Beta Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 719
    },
    "v6": {
        "igdb_id": "1990",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4ieg.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/arct2.png",
        "key_art_url": "",
        "game_name": "VVVVVV",
        "igdb_name": "VVVVVV",
        "age_rating": "3",
        "rating": [
            "Mild Fantasy Violence",
            "Mild Language"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Puzzle",
            "Adventure",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Science fiction"
        ],
        "platforms": [
            "PlayStation 4",
            "Ouya",
            "Linux",
            "Nintendo 3DS",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac",
            "PlayStation Vita",
            "Nintendo Switch"
        ],
        "storyline": "A spaceship with six crew members - Viridian, Victoria, Vitellary, Vermillion, Verdigris, and Violet - suddenly encountered mysterious trouble while underway.\nThe group escapes by means of a teleportation device, but for some reason all the crew members are sent to different places.\nViridian, the protagonist, must find the other crew members and escape from this mysterious labyrinth...",
        "keywords": [
            "ghosts",
            "exploration",
            "retro",
            "gravity",
            "2d",
            "metroidvania",
            "death",
            "spaceship",
            "achievements",
            "pixel art",
            "teleportation",
            "digital distribution",
            "world map",
            "deliberately retro",
            "save point",
            "checkpoints",
            "unstable platforms",
            "instant kill",
            "moving platforms",
            "auto-scrolling levels",
            "time trials",
            "controller support"
        ],
        "release_date": 2010,
        "entry_point_module": "worlds.v6",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_v6-0.5.1-py3-none-any.whl#sha256=0ec9b86c4d1333bf4cf95ef272e0eef9297bed6816aec1bbf78fc55af06ed838",
        "disk_space_mb": 1
    },
    "vampire_survivors": {
        "igdb_id": "186725",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4bzv.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1cnh.png",
        "key_art_url": "",
        "game_name": "Vampire Survivors",
        "igdb_name": "Vampire Survivors",
        "age_rating": "12",
        "rating": [
            "Violence",
            "Blood"
        ],
        "player_perspectives": [
            "Bird view / Isometric"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Survival"
        ],
        "platforms": [
            "Xbox Series X|S",
            "PlayStation 4",
            "Linux",
            "Android",
            "PC (Microsoft Windows)",
            "iOS",
            "PlayStation 5",
            "Mac",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Vampire Survivors is nominally set in rural Italy in 2021. Hordes of monsters summoned by the evil Bisconte Dracul\u00f3 (a villain inspired by Count Dracula) ravage the land, prompting the Belpaese family and other heroic survivors to take it upon themselves to hunt down and defeat Dracul\u00f3. This quest takes them through monster-infested locales such as a cursed forest, a haunted library, an abandoned dairy plant, an ominous tower, and an otherworldly chapel, culminating in a battle against an Eldritch otherworldly being referred to as \"The Directer\". Despite the game's title, the characters do not fight any vampires in the story.",
        "keywords": [
            "roguelite"
        ],
        "release_date": 2022,
        "entry_point_module": "worlds.vampire_survivors",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_vampire_survivors-0.3.5-py3-none-any.whl#sha256=d920276e7755daa973c54787aeece00ac769ec0e0abd9c68394d1d49999def1f",
        "disk_space_kb": 33
    },
    "waffles": {
        "igdb_id": "1070",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co8lo8.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar3nai.png",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar3nae.png",
        "game_name": "SMW: Spicy Mycena Waffles",
        "igdb_name": "Super Mario World",
        "age_rating": "7",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Arcade",
            "Super Nintendo Entertainment System",
            "Wii",
            "Wii U",
            "New Nintendo 3DS",
            "Super Famicom"
        ],
        "storyline": "Mario is having a vacation in Dinosaur Land when he learns that Princess Peach Toadstool has been kidnapped by the evil King Koopa Bowser. When Mario starts searching for her he finds a giant egg with a dinosaur named Yoshi hatching out of it. Yoshi tells Mario that his fellow dinosaurs have been imprisoned in eggs by Bowser's underlings. The intrepid plumber has to travel to their castles, rescue the dinosaurs, and eventually face King Koopa himself, forcing him to release the princess.",
        "keywords": [
            "dinosaurs",
            "princess",
            "digital distribution",
            "damsel in distress",
            "retroachievements"
        ],
        "release_date": 1990,
        "entry_point_module": "worlds.waffles",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-27/worlds_waffles-1.3.11-py3-none-any.whl#sha256=638aee0d4bb4f38b2884d731e17a0542bd868e31c02df0d92a3f27207012f39f",
        "components": [
            {
                "name": "Waffles Manager",
                "type": "adjuster"
            }
        ],
        "disk_space_kb": 273
    },
    "wargroove": {
        "igdb_id": "27441",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4hgb.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar9ii.png",
        "key_art_url": "",
        "game_name": "Wargroove",
        "igdb_name": "Wargroove",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Strategy",
            "Turn-based strategy (TBS)",
            "Tactical",
            "Indie"
        ],
        "themes": [
            "Fantasy",
            "Warfare"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Wargroove is a modern take on the simple yet deep turn-based tactical gameplay popularised in the 2000s by handheld games such as Advance Wars. As big fans of those games we were disappointed to find that nothing in this genre was available on current generation platforms and set out to fill the gap ourselves. Wargroove aims to recreate the charm and accessibility of the titles that inspired it whilst bringing modern technology into the formula. This modern focus allows for higher resolution pixel art, robust online play and deep modding capability, ultimately creating the most complete experience for Advance Wars and TBS fans.",
        "keywords": [
            "pixel art"
        ],
        "release_date": 2019,
        "entry_point_module": "worlds.wargroove",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_wargroove-1.0.0-py3-none-any.whl#sha256=9be245f1839af264f299092d62252d7d9dd36353e03e69f9bcdbf2d1ba056d8b",
        "components": [
            {
                "name": "Wargroove Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 607
    },
    "wargroove2": {
        "igdb_id": "27441",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co4hgb.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar9ii.png",
        "key_art_url": "",
        "game_name": "Wargroove 2",
        "igdb_name": "Wargroove",
        "age_rating": "7",
        "rating": [
            "Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Strategy",
            "Turn-based strategy (TBS)",
            "Tactical",
            "Indie"
        ],
        "themes": [
            "Fantasy",
            "Warfare"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "Xbox One",
            "Nintendo Switch"
        ],
        "storyline": "Wargroove is a modern take on the simple yet deep turn-based tactical gameplay popularised in the 2000s by handheld games such as Advance Wars. As big fans of those games we were disappointed to find that nothing in this genre was available on current generation platforms and set out to fill the gap ourselves. Wargroove aims to recreate the charm and accessibility of the titles that inspired it whilst bringing modern technology into the formula. This modern focus allows for higher resolution pixel art, robust online play and deep modding capability, ultimately creating the most complete experience for Advance Wars and TBS fans.",
        "keywords": [
            "pixel art"
        ],
        "release_date": 2019,
        "entry_point_module": "worlds.wargroove2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_wargroove2-1.1.15-py3-none-any.whl#sha256=b3d1453084bdb912c6b5432229f64dffee38255afa57df809e30d796ed9f56db",
        "components": [
            {
                "name": "Wargroove 2 Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 1894
    },
    "wario_ware_inc": {
        "igdb_id": "1703",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1wpz.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "WarioWare, Inc. - Mega Microgame$!",
        "igdb_name": "WarioWare, Inc.: Mega Microgame$!",
        "age_rating": "7",
        "rating": [
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Arcade"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "Nintendo 3DS",
            "Wii U",
            "Game Boy Advance"
        ],
        "storyline": "",
        "keywords": [
            "aliens",
            "minigames",
            "time limit",
            "pixel art",
            "dog",
            "digital distribution",
            "countdown timer",
            "cat",
            "self-referential humor",
            "auto-scrolling levels"
        ],
        "release_date": 2003,
        "entry_point_module": "worlds.wario_ware_inc",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-17/worlds_wario_ware_inc-1.1.2-py3-none-any.whl#sha256=0c104965ff14165465b36f4ee8c8b30ff2bf918ca8ec5f9edf6ff1b6b4c6f352",
        "disk_space_kb": 36
    },
    "witness": {
        "igdb_id": "5601",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co3hih.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1cly.png",
        "key_art_url": "",
        "game_name": "The Witness",
        "igdb_name": "The Witness",
        "age_rating": "3",
        "rating": [
            "Alcohol Reference"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Puzzle",
            "Adventure",
            "Indie"
        ],
        "themes": [
            "Science fiction",
            "Open world",
            "Mystery"
        ],
        "platforms": [
            "PlayStation 4",
            "PC (Microsoft Windows)",
            "iOS",
            "Mac",
            "Xbox One"
        ],
        "storyline": "You wake up, alone, on a strange island full of puzzles that will challenge and surprise you.\n\nYou don't remember who you are, and you don't remember how you got here, but there's one thing you can do: explore the island in hope of discovering clues, regaining your memory, and somehow finding your way home.",
        "keywords": [
            "exploration",
            "maze",
            "backtracking",
            "time limit",
            "multiple endings",
            "amnesia",
            "darkness",
            "digital distribution",
            "voice acting",
            "bink video",
            "polygonal 3d",
            "pop culture reference",
            "game reference",
            "stat tracking",
            "secret area"
        ],
        "release_date": 2016,
        "entry_point_module": "worlds.witness",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_witness-8.0.0-py3-none-any.whl#sha256=dc490a2456fcfb296f2c7c323352957ef737e961cdb1ed6f22dd5027374eb526",
        "disk_space_kb": 170
    },
    "wl": {
        "igdb_id": "1072",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co216h.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1kik.png",
        "key_art_url": "",
        "game_name": "Wario Land",
        "igdb_name": "Wario Land: Super Mario Land 3",
        "age_rating": "3",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Nintendo 3DS",
            "Game Boy"
        ],
        "storyline": "",
        "keywords": [],
        "release_date": 1994,
        "entry_point_module": "worlds.wl",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_wl-1.3.0-py3-none-any.whl#sha256=fe661ca043b598b9950d1fb5e80e313a297ae23b574494e9fed89b1857aa6f6c",
        "disk_space_kb": 61
    },
    "wl4": {
        "igdb_id": "1699",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1wpx.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1kt5.png",
        "key_art_url": "",
        "game_name": "Wario Land 4",
        "igdb_name": "Wario Land 4",
        "age_rating": "3",
        "rating": [
            "Comic Mischief"
        ],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Action"
        ],
        "platforms": [
            "Nintendo 3DS",
            "Wii U",
            "Game Boy Advance"
        ],
        "storyline": "",
        "keywords": [
            "ghosts",
            "anime",
            "minigames",
            "flight",
            "time limit",
            "multiple endings",
            "pixel art",
            "sequel",
            "swimming",
            "digital distribution",
            "countdown timer",
            "cat",
            "sprinting mechanics",
            "ice stage",
            "melee",
            "unbeatable enemies",
            "moving platforms",
            "sequence breaking"
        ],
        "release_date": 2001,
        "entry_point_module": "worlds.wl4",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-11-08/worlds_wl4-3.5.1-py3-none-any.whl#sha256=ea855d2ea5535ec399c579d005571443ca465d4a5301daf8fb21cb52917288c7",
        "disk_space_kb": 67
    },
    "wordipelago": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Wordipelago",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.wordipelago",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_wordipelago-1.0.1-py3-none-any.whl#sha256=3376e58b254fb29371e3788993b1e6a009ae77c5ae44bbb0910cf6a0265ee4b3",
        "disk_space_mb": 1
    },
    "xenobladex": {
        "igdb_id": "2366",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/coavor.png",
        "artwork_url": "",
        "key_art_url": "https://images.igdb.com/igdb/image/upload/t_cover_big/ar4q0s.png",
        "game_name": "Xenoblade X",
        "igdb_name": "Xenoblade Chronicles X",
        "age_rating": "12",
        "rating": [
            "Suggestive Themes",
            "Use of Alcohol",
            "Language",
            "Violence",
            "Animated Blood"
        ],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Science fiction",
            "Sandbox",
            "Open world"
        ],
        "platforms": [
            "Wii U"
        ],
        "storyline": "Xenoblade Chronicles X opens as humanity, warned of its impending destruction in the crossfire between two warring alien races, constructs interstellar arks to escape Earth. However, only a few arks escape the destruction, including the White Whale ark. Two years after launching, the White Whale is attacked and transported to Mira. During the crash-landing, the Lifehold\u2014a device housing most of the human colonists\u2014is separated from the White Whale, and lifepods carrying colonists are scattered across Mira. The avatar is awoken from a lifepod by Elma and brought back to New Los Angeles. While suffering from amnesia, the avatar joins BLADE, working with Elma and Lin to recover more lifepods and search for the Lifehold. During their missions across Mira, BLADE encounters multiple alien races and learns that those attacking them are part of the Ganglion coalition, an alliance led by the Ganglion, who are intent on destroying humanity.",
        "keywords": [
            "aliens",
            "robots",
            "flight",
            "action-adventure",
            "amnesia",
            "day/night cycle",
            "customizable characters",
            "voice acting",
            "polygonal 3d",
            "loot gathering",
            "party system",
            "side quests",
            "real-time combat"
        ],
        "release_date": 2015,
        "entry_point_module": "worlds.xenobladex",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-31/worlds_xenobladex-0.3.4-py3-none-any.whl#sha256=5e01afd80a5ee8a7a7761661dcb2da7abc007c0ba4f40aab8362bc563527a5b9",
        "components": [
            {
                "name": "Xenoblade X Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 352
    },
    "yachtdice": {
        "igdb_id": "",
        "cover_url": "",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Yacht Dice",
        "igdb_name": "",
        "age_rating": "MW",
        "rating": [],
        "player_perspectives": [],
        "genres": [
            "Multiplayer"
        ],
        "themes": [],
        "platforms": [
            "Archipelago"
        ],
        "storyline": "",
        "keywords": [
            "hints",
            "archipelago",
            "multiworld"
        ],
        "release_date": "",
        "entry_point_module": "worlds.yachtdice",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-13/worlds_yachtdice-2.3.4-py3-none-any.whl#sha256=578dfa9bbc2f6df6232acb939d27eecd311e63c78ab6c54537cf6369cdbe29e4",
        "disk_space_kb": 100
    },
    "yellowtaxi": {
        "igdb_id": "216805",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7tvj.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1uqb.png",
        "key_art_url": "",
        "game_name": "Yellow Taxi Goes Vroom",
        "igdb_name": "Yellow Taxi Goes Vroom",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Third person"
        ],
        "genres": [
            "Platform",
            "Racing",
            "Adventure",
            "Indie",
            "Arcade"
        ],
        "themes": [
            "Action",
            "Comedy"
        ],
        "platforms": [
            "PC (Microsoft Windows)"
        ],
        "storyline": "Pizza King, Morio and Ultra Chad are only a few of the weirdos you'll interact with as you piece together the narrative puzzle and unravel the grand conspiracy happening on Granny's Island!",
        "keywords": [],
        "release_date": 2024,
        "entry_point_module": "worlds.yellowtaxi",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_yellowtaxi-0.8.1-py3-none-any.whl#sha256=229de599f9f0ef892c95739a0dfae4e6f860f5923a2dc1f695f8544a53ea12ec",
        "disk_space_kb": 192
    },
    "yoshisisland": {
        "igdb_id": "1073",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2kn9.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar1gep.png",
        "key_art_url": "",
        "game_name": "Yoshi's Island",
        "igdb_name": "Super Mario World 2: Yoshi's Island",
        "age_rating": "E",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform"
        ],
        "themes": [
            "Action",
            "Fantasy",
            "Kids"
        ],
        "platforms": [
            "Satellaview",
            "Super Nintendo Entertainment System",
            "Super Famicom"
        ],
        "storyline": "A stork carrying the infant Mario Brothers is attacked by Kamek the Magikoopa, who steals Baby Luigi and knocks Baby Mario out of the sky. Baby Mario lands on Yoshi's Island on the back of Yoshi himself. With the help of his seven other Yoshi friends, Yoshi must traverse the island to safely reunite Baby Mario with his brother and get the babies to their parents.",
        "keywords": [
            "dinosaurs",
            "side-scrolling",
            "digital distribution",
            "kidnapping"
        ],
        "release_date": 1995,
        "entry_point_module": "worlds.yoshisisland",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-08-30/worlds_yoshisisland-1.0.0-py3-none-any.whl#sha256=dab947d2e283c0bf36dbf01991335c2e3cc856587641757794856c53095cfc64",
        "disk_space_mb": 1
    },
    "yugioh06": {
        "igdb_id": "49377",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7yau.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Yu-Gi-Oh! 2006",
        "igdb_name": "Yu-Gi-Oh! Ultimate Masters: World Championship Tournament 2006",
        "age_rating": "3",
        "rating": [],
        "player_perspectives": [
            "Bird view / Isometric",
            "Text"
        ],
        "genres": [
            "Strategy",
            "Turn-based strategy (TBS)",
            "Card & Board Game"
        ],
        "themes": [
            "Fantasy",
            "Survival"
        ],
        "platforms": [
            "Game Boy Advance"
        ],
        "storyline": "",
        "keywords": [
            "monsters"
        ],
        "release_date": 2006,
        "entry_point_module": "worlds.yugioh06",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_yugioh06-0.0.1-py3-none-any.whl#sha256=2f9b30d43ac28dae8a46b1b31e7141d98dde6c523233f944cb64e9fcf4959842",
        "disk_space_kb": 45
    },
    "yugiohddm": {
        "igdb_id": "49211",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co5ztw.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Yu-Gi-Oh! Dungeon Dice Monsters",
        "igdb_name": "Yu-Gi-Oh! Dungeon Dice Monsters",
        "age_rating": "3",
        "rating": [
            "Mild Violence"
        ],
        "player_perspectives": [
            "First person",
            "Bird view / Isometric"
        ],
        "genres": [
            "Puzzle",
            "Strategy",
            "Turn-based strategy (TBS)",
            "Card & Board Game"
        ],
        "themes": [
            "Fantasy"
        ],
        "platforms": [
            "Game Boy Advance"
        ],
        "storyline": "Dungeon Dice Monsters is the newest addition to the Yu-Gi-Oh! universe. As featured in the Dungeon Dice Monsters story arc in the animated television series, players collect and fight with dice inscribed with mystical powers and magic in order to defeat their opponents. Enter a dozen different tournaments and ultimately faceoff against the scheming creator of Dungeon Dice Monsters, Duke Devlin.",
        "keywords": [
            "anime",
            "shopping",
            "merchants"
        ],
        "release_date": 2001,
        "entry_point_module": "worlds.yugiohddm",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_yugiohddm-0.3.4-py3-none-any.whl#sha256=538eee88c39b0d8e6c410796350c4f777d54dd56ba6faa928551a4281e673e25",
        "disk_space_kb": 33
    },
    "zelda2": {
        "igdb_id": "1025",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co1uje.png",
        "artwork_url": "https://images.igdb.com/igdb/image/upload/t_logo_med/ar14l5.png",
        "key_art_url": "",
        "game_name": "Zelda II: The Adventure of Link",
        "igdb_name": "Zelda II: The Adventure of Link",
        "age_rating": "7",
        "rating": [
            "Mild Fantasy Violence"
        ],
        "player_perspectives": [
            "Bird view / Isometric",
            "Side view"
        ],
        "genres": [
            "Platform",
            "Role-playing (RPG)",
            "Adventure"
        ],
        "themes": [
            "Action",
            "Fantasy"
        ],
        "platforms": [
            "Family Computer Disk System",
            "Nintendo 3DS",
            "Wii",
            "Wii U",
            "Nintendo Entertainment System"
        ],
        "storyline": "Several years after the events of The Legend of Zelda, Link has just turned sixteen and discovers a strange birthmark on his hand. With the help of Impa, Zelda's nursemaid, Link learns that this mark is the key to unlock a secret room where Princess Zelda lies sleeping. When young, Princess Zelda was given knowledge of the Triforce of power which was used to rule the kingdom of Hyrule, but when a magician unsuccessfully tried to find out about the Triforce from Zelda, he put her into an eternal sleep. In his grief, the prince placed Zelda in this room hoping she may wake some day. He ordered all female children in the royal household to be named Zelda from this point on, so the tragedy would not be forgotten. Now, to bring Princess Zelda back, Link must locate all the pieces of the Triforce which have been hidden throughout the land.",
        "keywords": [
            "magic",
            "collecting",
            "2d",
            "metroidvania",
            "death",
            "difficult",
            "action-adventure",
            "side-scrolling",
            "fairy",
            "overworld",
            "campaign",
            "pixel art",
            "sequel",
            "silent protagonist",
            "bats",
            "darkness",
            "explosion",
            "spider",
            "leveling up",
            "human",
            "damsel in distress",
            "unstable platforms",
            "saving the world",
            "potion",
            "real-time combat",
            "secret area",
            "rpg elements",
            "villain",
            "fetch quests",
            "meme origin",
            "status effects",
            "monomyth"
        ],
        "release_date": 1987,
        "entry_point_module": "worlds.zelda2",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-12-20/worlds_zelda2-1.1.0-py3-none-any.whl#sha256=f07d653ad70df600d6e4243e05951e9ec489c98ba5bfe13dd3d27c89eb99dca4",
        "disk_space_kb": 27
    },
    "zillion": {
        "igdb_id": "18141",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co7xxj.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Zillion",
        "igdb_name": "Zillion",
        "age_rating": "NR",
        "rating": [],
        "player_perspectives": [
            "Side view"
        ],
        "genres": [
            "Platform",
            "Puzzle"
        ],
        "themes": [
            "Science fiction"
        ],
        "platforms": [
            "Sega Master System/Mark III"
        ],
        "storyline": "Are you ready for the ultimate danger? You're alone, outnumbered and there's no guarantee you'll make it alive. You're J.J. Your objective: secretly infiltrate the underground labyrinth of The Norsa Empire and steal their plans for domination. Armed with the ultra speed and power of the Zillion Laser, your mission is complex. And sheer strength will not win this one alone. You'll need more brains than brawn in this sophisticated operation. So, how will you think your way to victory? With cunning strategy and memory to guide you successfully through the maze which awaits. Where once inside, you'll find the information needed to destroy the Norsas and restore peace forever.",
        "keywords": [
            "anime",
            "metroidvania",
            "action-adventure"
        ],
        "release_date": 1987,
        "entry_point_module": "worlds.zillion",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-09-12/worlds_zillion-0.0.1-py3-none-any.whl#sha256=0bb410354e49cfeadd98200ca9ad5e7379cc8dfa5974ce961cc4a2c90e65738d",
        "components": [
            {
                "name": "Zillion Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 59
    },
    "zork_grand_inquisitor": {
        "igdb_id": "1955",
        "cover_url": "https://images.igdb.com/igdb/image/upload/t_thumb/co2kql.png",
        "artwork_url": "",
        "key_art_url": "",
        "game_name": "Zork Grand Inquisitor",
        "igdb_name": "Zork: Grand Inquisitor",
        "age_rating": "T",
        "rating": [
            "Comic Mischief",
            "Suggestive Themes",
            "Use of Alcohol and Tobacco"
        ],
        "player_perspectives": [
            "First person"
        ],
        "genres": [
            "Point-and-click",
            "Puzzle",
            "Adventure"
        ],
        "themes": [
            "Fantasy",
            "Comedy"
        ],
        "platforms": [
            "PC (Microsoft Windows)",
            "Mac"
        ],
        "storyline": "",
        "keywords": [
            "magic"
        ],
        "release_date": 1997,
        "entry_point_module": "worlds.zork_grand_inquisitor",
        "module_location": "https://github.com/MultiworldGG/MultiworldGG-Beta/releases/download/worlds-wheels-2026-10-04/worlds_zork_grand_inquisitor-3.0.0-py3-none-any.whl#sha256=91558b45f2e160317b0f0909decee13e5a8e19765792a4e0d47571daca263a1e",
        "components": [
            {
                "name": "Zork Grand Inquisitor Client",
                "type": "client"
            }
        ],
        "disk_space_kb": 1142
    }
}  # type: ignore  # noqa: F821

GAMES_NAMES = {
    "2048": "2048",
    "Adventure": "adventure",
    "Against the Storm": "against_the_storm",
    "A Hat in Time": "ahit",
    "A Link Between Worlds": "albw",
    "A Link to the Past": "alttp",
    "The Legend of Zelda: A Link to the Past": "alttpr",
    "AM2R": "am2r",
    "ANIMAL WELL": "animal_well",
    "Ape Escape": "apeescape",
    "Archipela-Go!": "apgo",
    "APQuest": "apquest",
    "Aquaria": "aquaria",
    "Archipelaballs": "archipelaballs",
    "ArchipIDLE": "archipidle",
    "An Untitled Story": "aus",
    "Balatro": "balatro",
    "Banjo-Tooie": "banjo_tooie",
    "Battle for Bikini Bottom": "bfbb",
    "BKSimulator": "bksim",
    "Blasphemous": "blasphemous",
    "Bomb Rush Cyberfunk": "bomb_rush_cyberfunk",
    "Brotato": "brotato",
    "Build a Jetpack": "build_a_jetpack",
    "Bumper Stickers": "bumpstik",
    "Candy Box 2": "candybox2",
    "Cat Quest": "cat_quest",
    "Choo-Choo Charles": "cccharles",
    "Celeste": "celeste",
    "Chained Echoes": "chainedechoes",
    "Chatipelago": "chatipelago",
    "ChecksFinder": "checksfinder",
    "Civilization VI": "civ_6",
    "Clique": "clique",
    "CrossCode": "crosscode",
    "Crystal Project": "crystal_project",
    "Chrono Trigger Jets of Time": "ctjot",
    "Cuphead": "cuphead",
    "Castlevania 64": "cv64",
    "Castlevania: Dawn of Sorrow": "cv_dos",
    "Castlevania - Circle of the Moon": "cvcotm",
    "Dark Souls II": "dark_souls_2",
    "Dark Souls III": "dark_souls_3",
    "DELTARUNE": "deltarune",
    "Diddy Kong Racing": "diddy_kong_racing",
    "Donkey Kong 64": "dk64",
    "Donkey Kong Country": "dkc",
    "Donkey Kong Country 2": "dkc2",
    "DKC2 Trivia Database": "dkc2_trivia",
    "Donkey Kong Toluca": "dktoluca",
    "DLCQuest": "dlcquest",
    "Don't Starve Together": "dontstarvetogether",
    "DOOM 1993": "doom_1993",
    "DOOM 1993 (Beta)": "doom_1993_beta",
    "DOOM II": "doom_ii",
    "DOOM II (Beta)": "doom_ii_beta",
    "DORONKO WANKO": "doronko_wanko",
    "DREDGE": "dredge",
    "Dark Souls Remastered": "dsr",
    "Duke Nukem 3D": "duke3d",
    "Digimon World": "dw1",
    "EarthBound": "earthbound",
    "Ender Lilies": "enderlilies",
    "Factorio": "factorio",
    "Factorio - Space Age Without Space": "factorio_saws",
    "Faxanadu": "faxanadu",
    "Final Fantasy": "ff1",
    "Final Fantasy IV Free Enterprise": "ff4fe",
    "Final Fantasy Mystic Quest": "ffmq",
    "Final Fantasy Tactics Advance": "ffta",
    "Final Fantasy V Career Day": "ffvcd",
    "Flipwitch Forbidden Sex Hex": "flipwitch",
    "Yu-Gi-Oh! Forbidden Memories": "fm",
    "Five Nights at Fuckboy's": "fnafb1",
    "Frogmonster": "frogmonster",
    "Funi Raccoon Game": "funi_raccoon",
    "Getting Over It": "getting_over_it",
    "Gauntlet Legends": "gl",
    "Glass Animals Discography": "glassanimals",
    "The Grinch": "grinch",
    "Golden Sun The Lost Age": "gstla",
    "Hades": "hades",
    "Hades2Rogue": "hades2rogue",
    "Here Comes Niko!": "hcniko",
    "Heretic": "heretic",
    "Heretic (Beta)": "heretic_beta",
    "HITMAN World of Assassination": "hitman_woa",
    "Hollow Knight": "hk",
    "Hunie Pop": "huniepop",
    "Hunie Pop 2": "huniepop2",
    "Hylics 2": "hylics2",
    "Inscryption Beta": "inscryption_beta",
    "Into the Breach": "into_the_breach",
    "Isles of Trials": "isles_of_trials",
    "Jak and Daxter: The Precursor Legacy": "jakanddaxter",
    "Jigsaw": "jigsaw",
    "Kirby 64 - The Crystal Shards": "k64",
    "Kirby's Dream Land 3": "kdl3",
    "Kingdom Hearts": "kh1",
    "Kingdom Hearts 2": "kh2",
    "Kingdom Hearts III": "kh3",
    "Kindergarten 2": "kindergarten_2",
    "Links Awakening DX": "ladx",
    "Links Awakening DX Beta": "ladx_beta",
    "Landstalker - The Treasures of King Nole": "landstalker",
    "Lego Star Wars: The Complete Saga": "lego_star_wars_tcs",
    "Lethal Company": "lethal_company",
    "Lingo": "lingo",
    "Lufia II Ancient Cave": "lufia2ac",
    "Luigi's Mansion": "luigismansion",
    "Lunacid": "lunacid",
    "Madou Monogatari Hanamaru Daiyouchienji": "madou",
    "Mario Kart Double Dash": "mario_kart_double_dash",
    "Super Mario Land 2": "marioland2",
    "Hatsune Miku Project Diva Mega Mix+": "megamix",
    "Super Smash Bros. Melee": "melee",
    "Meritous": "meritous",
    "The Messenger": "messenger",
    "Metroid Fusion": "metroidfusion",
    "Metroid Prime": "metroidprime",
    "Minecraft": "minecraft",
    "Mario Kart 64": "mk64",
    "Mario & Luigi Superstar Saga": "mlss",
    "Mega Man 2": "mm2",
    "Mega Man 3": "mm3",
    "Majora's Mask Recompiled": "mm_recomp",
    "MegaMan Battle Network 3": "mmbn3",
    "Mega Man X3": "mmx3",
    "Mega Man Zero 3": "mmzero3",
    "Momodora Moonlit Farewell": "momodoramoonlitfarewell",
    "Monster Sanctuary": "monster_sanctuary",
    "Muse Dash": "musedash",
    "Metroid: Zero Mission": "mzm",
    "Nine Sols": "nine_sols",
    "Noita": "noita",
    "Ocarina of Time": "oot",
    "OpenRCT2": "openrct2",
    "Ori and the Will of the Wisps": "ori_wotw",
    "Ori and the Blind Forest": "oribf",
    "Old School Runescape": "osrs",
    "osu!": "osu",
    "Outer Wilds": "outer_wilds",
    "Overcooked! 2": "overcooked2",
    "Paint": "paint",
    "Paper Mario": "papermario",
    "PEAK": "peak",
    "Peaks of Yore": "peaks_of_yore",
    "Peggle Deluxe": "peggle_deluxe",
    "Peggle Nights": "peggle_nights",
    "Phoenotopia: Awakening": "phoa",
    "Pikuniku": "pikuniku",
    "Pinball FX3": "pinball_fx3",
    "Placid Plastic Duck Simulator": "placidplasticducksim",
    "Pokemon Mystery Dungeon Explorers of Sky": "pmd_eos",
    "Path of Exile": "poe",
    "Pokemon Crystal": "pokemon_crystal",
    "Pokemon Emerald": "pokemon_emerald",
    "Pokemon FireRed and LeafGreen": "pokemon_frlg",
    "Pokemon Red and Blue": "pokemon_rb",
    "Pokemon Snap": "pokemon_snap",
    "Portal 2": "portal2",
    "Powerwash Simulator": "powerwashsimulator",
    "Pseudoregalia": "pseudoregalia",
    "Quake 1": "quake",
    "Rabi-Ribi": "rabi_ribi",
    "Ratchet & Clank 2": "rac2",
    "Ratchet and Clank 3": "rac3",
    "rac_odd_couple": "rac_odd_couple",
    "Ratchet & Clank: Size Matters": "rac_size_matters",
    "Raft": "raft",
    "Refunct": "refunct",
    "Resident Evil 2 Remake": "residentevil2remake",
    "Resident Evil 3 Remake": "residentevil3remake",
    "Rimworld": "rimworld",
    "Rogue Legacy": "rogue_legacy",
    "Risk of Rain": "ror1",
    "Risk of Rain 2": "ror2",
    "Rift of the Necrodancer": "rotn",
    "Sonic Adventure DX": "sadx",
    "Satisfactory": "satisfactory",
    "Saving Princess": "saving_princess",
    "Starcraft 2": "sc2",
    "Schedule I": "schedule_i",
    "shapez": "shapez",
    "Shivers": "shivers",
    "A Short Hike": "shorthike",
    "Hollow Knight: Silksong": "silksong",
    "Simpsons Hit and Run": "simpsonshitnrun",
    "The Sims 4": "sims4",
    "Skul: The Hero Slayer": "skul",
    "Slime Rancher": "slime_rancher",
    "Sly Cooper and the Thievius Raccoonus": "sly1",
    "Super Metroid": "sm",
    "Super Mario 64": "sm64ex",
    "SM64 Romhack": "sm64hacks",
    "Super Metroid Map Rando": "sm_map_rando",
    "Super Mario Odyssey": "smo",
    "Super Mario Sunshine": "sms",
    "SMZ3": "smz3",
    "Secret of Evermore": "soe",
    "Sonic Heroes": "sonic_heroes",
    "Symphony of the Night": "sotn",
    "Slay the Spire": "spire",
    "Spyro 3": "spyro3",
    "Sonic Robo Blast 2": "srb2",
    "Skyward Sword": "ss",
    "Star Fox 64": "star_fox_64",
    "Stardew Valley": "stardew_valley",
    "Subnautica": "subnautica",
    "Star Wars Episode I Racer": "swr",
    "Taylor Swift Discography": "taylorswift",
    "The Binding of Isaac Repentance": "tboir",
    "Terraria": "terraria",
    "Tetris Attack": "tetrisattack",
    "Timespinner": "timespinner",
    "The Legend of Zelda": "tloz",
    "The Legend of Zelda - Oracle of Ages": "tloz_ooa",
    "The Legend of Zelda - Oracle of Seasons": "tloz_oos",
    "The Legend of Zelda - Phantom Hourglass": "tloz_ph",
    "Spirit Tracks": "tloz_st",
    "The Minish Cap": "tmc",
    "Toontown": "toontown",
    "Universal Tracker": "tracker",
    "Universal Tracker Addons": "tracker_addons",
    "Trackmania": "trackmania",
    "Paper Mario: The Thousand-Year Door": "ttyd",
    "TUNIC": "tunic",
    "Twilight Princess": "twilight_princess",
    "The Wind Waker": "tww",
    "Tyrian": "tyrian",
    "Uncanny Cat Golf": "ucg",
    "UFO 50": "ufo50",
    "ULTRAKILL": "ultrakill",
    "Undertale": "undertale",
    "Undertale Beta": "undertale_beta",
    "VVVVVV": "v6",
    "Vampire Survivors": "vampire_survivors",
    "SMW: Spicy Mycena Waffles": "waffles",
    "Wargroove": "wargroove",
    "Wargroove 2": "wargroove2",
    "WarioWare, Inc. - Mega Microgame$!": "wario_ware_inc",
    "The Witness": "witness",
    "Wario Land": "wl",
    "Wario Land 4": "wl4",
    "Wordipelago": "wordipelago",
    "Xenoblade X": "xenobladex",
    "Yacht Dice": "yachtdice",
    "Yellow Taxi Goes Vroom": "yellowtaxi",
    "Yoshi's Island": "yoshisisland",
    "Yu-Gi-Oh! 2006": "yugioh06",
    "Yu-Gi-Oh! Dungeon Dice Monsters": "yugiohddm",
    "Zelda II: The Adventure of Link": "zelda2",
    "Zillion": "zillion",
    "Zork Grand Inquisitor": "zork_grand_inquisitor"
}  # type: ignore  # noqa: F821

SEARCH_INDEX = {
    "popular": {
        "alttp",
        "hk",
        "kh2",
        "oot",
        "sc2",
        "sm64ex"
    },
    "2048": {
        "2048"
    },
    "multiplayer": {
        "2048",
        "apgo",
        "apquest",
        "archipelaballs",
        "archipidle",
        "bksim",
        "build_a_jetpack",
        "chatipelago",
        "checksfinder",
        "clique",
        "dkc2_trivia",
        "dktoluca",
        "flipwitch",
        "glassanimals",
        "hades2rogue",
        "isles_of_trials",
        "jigsaw",
        "paint",
        "pikuniku",
        "rac_odd_couple",
        "skul",
        "taylorswift",
        "tracker",
        "tracker_addons",
        "wordipelago",
        "yachtdice"
    },
    "archipelago": {
        "2048",
        "apgo",
        "apquest",
        "archipelaballs",
        "archipidle",
        "bksim",
        "build_a_jetpack",
        "bumpstik",
        "chatipelago",
        "checksfinder",
        "clique",
        "dkc2_trivia",
        "dktoluca",
        "flipwitch",
        "glassanimals",
        "hades2rogue",
        "isles_of_trials",
        "jigsaw",
        "paint",
        "pikuniku",
        "rac_odd_couple",
        "skul",
        "taylorswift",
        "tracker",
        "tracker_addons",
        "wordipelago",
        "yachtdice"
    },
    "hints": {
        "2048",
        "apgo",
        "apquest",
        "archipelaballs",
        "archipidle",
        "bksim",
        "build_a_jetpack",
        "chatipelago",
        "checksfinder",
        "clique",
        "dkc2_trivia",
        "dktoluca",
        "flipwitch",
        "glassanimals",
        "hades2rogue",
        "isles_of_trials",
        "jigsaw",
        "paint",
        "pikuniku",
        "rac_odd_couple",
        "skul",
        "taylorswift",
        "tracker",
        "tracker_addons",
        "wordipelago",
        "yachtdice"
    },
    "multiworld": {
        "2048",
        "apgo",
        "apquest",
        "archipelaballs",
        "archipidle",
        "bksim",
        "build_a_jetpack",
        "chatipelago",
        "checksfinder",
        "clique",
        "dkc2_trivia",
        "dktoluca",
        "flipwitch",
        "glassanimals",
        "hades2rogue",
        "isles_of_trials",
        "jigsaw",
        "paint",
        "pikuniku",
        "rac_odd_couple",
        "skul",
        "taylorswift",
        "tracker",
        "tracker_addons",
        "wordipelago",
        "yachtdice"
    },
    "adventure": {
        "adventure",
        "ahit",
        "albw",
        "alttp",
        "alttpr",
        "am2r",
        "animal_well",
        "aquaria",
        "aus",
        "banjo_tooie",
        "bfbb",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "cat_quest",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "crystal_project",
        "cuphead",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dark_souls_2",
        "dark_souls_3",
        "deltarune",
        "dk64",
        "dlcquest",
        "dontstarvetogether",
        "dredge",
        "dsr",
        "dw1",
        "earthbound",
        "enderlilies",
        "faxanadu",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffvcd",
        "frogmonster",
        "funi_raccoon",
        "getting_over_it",
        "grinch",
        "gstla",
        "hades",
        "hcniko",
        "hitman_woa",
        "hk",
        "hylics2",
        "inscryption_beta",
        "jakanddaxter",
        "k64",
        "kdl3",
        "kh1",
        "kh2",
        "kh3",
        "kindergarten_2",
        "ladx",
        "ladx_beta",
        "lego_star_wars_tcs",
        "lingo",
        "luigismansion",
        "messenger",
        "metroidfusion",
        "metroidprime",
        "minecraft",
        "mlss",
        "mm2",
        "mm_recomp",
        "mmx3",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "mzm",
        "nine_sols",
        "noita",
        "oot",
        "ori_wotw",
        "oribf",
        "osrs",
        "outer_wilds",
        "papermario",
        "peak",
        "peaks_of_yore",
        "phoa",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "portal2",
        "pseudoregalia",
        "rabi_ribi",
        "rac2",
        "rac3",
        "rac_size_matters",
        "raft",
        "refunct",
        "residentevil2remake",
        "residentevil3remake",
        "rogue_legacy",
        "ror1",
        "ror2",
        "sadx",
        "satisfactory",
        "shivers",
        "shorthike",
        "silksong",
        "simpsonshitnrun",
        "slime_rancher",
        "sly1",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "smo",
        "sms",
        "smz3",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "ss",
        "stardew_valley",
        "subnautica",
        "terraria",
        "timespinner",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "tunic",
        "twilight_princess",
        "tww",
        "ufo50",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "waffles",
        "witness",
        "wl4",
        "xenobladex",
        "yellowtaxi",
        "zelda2",
        "zork_grand_inquisitor"
    },
    "bird view / isometric": {
        "adventure",
        "against_the_storm",
        "albw",
        "alttp",
        "alttpr",
        "balatro",
        "brotato",
        "chainedechoes",
        "civ_6",
        "crosscode",
        "crystal_project",
        "ctjot",
        "cuphead",
        "deltarune",
        "diddy_kong_racing",
        "dontstarvetogether",
        "dredge",
        "dw1",
        "earthbound",
        "factorio",
        "factorio_saws",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffta",
        "ffvcd",
        "fnafb1",
        "gl",
        "gstla",
        "hades",
        "hylics2",
        "inscryption_beta",
        "into_the_breach",
        "ladx",
        "ladx_beta",
        "landstalker",
        "meritous",
        "mmbn3",
        "openrct2",
        "osrs",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "pmd_eos",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "rimworld",
        "sc2",
        "shapez",
        "shorthike",
        "sims4",
        "sms",
        "smz3",
        "soe",
        "sonic_heroes",
        "spyro3",
        "stardew_valley",
        "tboir",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "tunic",
        "tyrian",
        "ucg",
        "ufo50",
        "undertale",
        "undertale_beta",
        "vampire_survivors",
        "wargroove",
        "wargroove2",
        "yugioh06",
        "yugiohddm",
        "zelda2"
    },
    "bird": {
        "adventure",
        "against_the_storm",
        "albw",
        "alttp",
        "alttpr",
        "aus",
        "balatro",
        "banjo_tooie",
        "brotato",
        "chainedechoes",
        "civ_6",
        "crosscode",
        "crystal_project",
        "ctjot",
        "cuphead",
        "cv_dos",
        "deltarune",
        "diddy_kong_racing",
        "dontstarvetogether",
        "dredge",
        "dw1",
        "earthbound",
        "factorio",
        "factorio_saws",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffta",
        "ffvcd",
        "fnafb1",
        "gl",
        "gstla",
        "hades",
        "hylics2",
        "inscryption_beta",
        "into_the_breach",
        "ladx",
        "ladx_beta",
        "landstalker",
        "meritous",
        "minecraft",
        "mmbn3",
        "openrct2",
        "osrs",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "pmd_eos",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "rimworld",
        "rogue_legacy",
        "sc2",
        "shapez",
        "shorthike",
        "sims4",
        "sms",
        "smz3",
        "soe",
        "sonic_heroes",
        "spyro3",
        "stardew_valley",
        "tboir",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "tunic",
        "tyrian",
        "ucg",
        "ufo50",
        "undertale",
        "undertale_beta",
        "vampire_survivors",
        "wargroove",
        "wargroove2",
        "yugioh06",
        "yugiohddm",
        "zelda2"
    },
    "view": {
        "adventure",
        "against_the_storm",
        "albw",
        "alttp",
        "alttpr",
        "am2r",
        "animal_well",
        "aquaria",
        "aus",
        "balatro",
        "blasphemous",
        "brotato",
        "celeste",
        "chainedechoes",
        "civ_6",
        "crosscode",
        "crystal_project",
        "ctjot",
        "cuphead",
        "cv_dos",
        "cvcotm",
        "deltarune",
        "diddy_kong_racing",
        "dkc",
        "dkc2",
        "dlcquest",
        "dontstarvetogether",
        "dredge",
        "dw1",
        "earthbound",
        "enderlilies",
        "factorio",
        "factorio_saws",
        "faxanadu",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffta",
        "ffvcd",
        "fnafb1",
        "getting_over_it",
        "gl",
        "gstla",
        "hades",
        "hk",
        "hylics2",
        "inscryption_beta",
        "into_the_breach",
        "k64",
        "kdl3",
        "ladx",
        "ladx_beta",
        "landstalker",
        "lufia2ac",
        "madou",
        "marioland2",
        "megamix",
        "melee",
        "meritous",
        "messenger",
        "metroidfusion",
        "mlss",
        "mm2",
        "mm3",
        "mmbn3",
        "mmx3",
        "mmzero3",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "musedash",
        "mzm",
        "nine_sols",
        "noita",
        "openrct2",
        "ori_wotw",
        "oribf",
        "osrs",
        "overcooked2",
        "papermario",
        "peggle_deluxe",
        "peggle_nights",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "pmd_eos",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "rabi_ribi",
        "rimworld",
        "rogue_legacy",
        "ror1",
        "rotn",
        "saving_princess",
        "sc2",
        "shapez",
        "shorthike",
        "silksong",
        "sims4",
        "sm",
        "sm_map_rando",
        "sms",
        "smz3",
        "soe",
        "sonic_heroes",
        "sotn",
        "spire",
        "spyro3",
        "stardew_valley",
        "tboir",
        "terraria",
        "tetrisattack",
        "timespinner",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "tunic",
        "tyrian",
        "ucg",
        "ufo50",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "waffles",
        "wargroove",
        "wargroove2",
        "wl",
        "wl4",
        "yoshisisland",
        "yugioh06",
        "yugiohddm",
        "zelda2",
        "zillion"
    },
    "isometric": {
        "adventure",
        "against_the_storm",
        "albw",
        "alttp",
        "alttpr",
        "balatro",
        "brotato",
        "chainedechoes",
        "civ_6",
        "crosscode",
        "crystal_project",
        "ctjot",
        "cuphead",
        "deltarune",
        "diddy_kong_racing",
        "dontstarvetogether",
        "dredge",
        "dw1",
        "earthbound",
        "factorio",
        "factorio_saws",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffta",
        "ffvcd",
        "fnafb1",
        "gl",
        "gstla",
        "hades",
        "hylics2",
        "inscryption_beta",
        "into_the_breach",
        "ladx",
        "ladx_beta",
        "landstalker",
        "meritous",
        "mmbn3",
        "openrct2",
        "osrs",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "pmd_eos",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "rimworld",
        "sc2",
        "shapez",
        "shorthike",
        "sims4",
        "sms",
        "smz3",
        "soe",
        "sonic_heroes",
        "spyro3",
        "stardew_valley",
        "tboir",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "tunic",
        "tyrian",
        "ucg",
        "ufo50",
        "undertale",
        "undertale_beta",
        "vampire_survivors",
        "wargroove",
        "wargroove2",
        "yugioh06",
        "yugiohddm",
        "zelda2"
    },
    "fantasy": {
        "adventure",
        "against_the_storm",
        "ahit",
        "albw",
        "alttp",
        "alttpr",
        "aquaria",
        "banjo_tooie",
        "blasphemous",
        "cat_quest",
        "celeste",
        "chainedechoes",
        "civ_6",
        "crystal_project",
        "ctjot",
        "cuphead",
        "cv_dos",
        "dark_souls_2",
        "dark_souls_3",
        "dkc2",
        "dsr",
        "earthbound",
        "enderlilies",
        "faxanadu",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffta",
        "ffvcd",
        "fm",
        "fnafb1",
        "frogmonster",
        "gl",
        "gstla",
        "hades",
        "heretic",
        "heretic_beta",
        "hk",
        "huniepop",
        "hylics2",
        "kh1",
        "kh2",
        "kh3",
        "ladx",
        "ladx_beta",
        "landstalker",
        "lufia2ac",
        "lunacid",
        "madou",
        "minecraft",
        "mlss",
        "mm_recomp",
        "monster_sanctuary",
        "nine_sols",
        "noita",
        "oot",
        "ori_wotw",
        "oribf",
        "osrs",
        "papermario",
        "phoa",
        "pinball_fx3",
        "pmd_eos",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "pokemon_snap",
        "pseudoregalia",
        "rabi_ribi",
        "rogue_legacy",
        "ror1",
        "shorthike",
        "silksong",
        "sims4",
        "sm64ex",
        "sm64hacks",
        "smo",
        "spire",
        "ss",
        "stardew_valley",
        "terraria",
        "timespinner",
        "tloz",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "tunic",
        "twilight_princess",
        "tww",
        "ultrakill",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "waffles",
        "wargroove",
        "wargroove2",
        "yoshisisland",
        "yugioh06",
        "yugiohddm",
        "zelda2",
        "zork_grand_inquisitor"
    },
    "acorn electron": {
        "adventure"
    },
    "acorn": {
        "adventure"
    },
    "electron": {
        "adventure"
    },
    "bbc microcomputer system": {
        "adventure"
    },
    "bbc": {
        "adventure"
    },
    "microcomputer": {
        "adventure"
    },
    "system": {
        "adventure",
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "faxanadu",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffta",
        "gstla",
        "kdl3",
        "kh1",
        "lufia2ac",
        "mlss",
        "mm3",
        "mmx3",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "sm",
        "sm_map_rando",
        "smz3",
        "soe",
        "tetrisattack",
        "tloz",
        "ttyd",
        "waffles",
        "xenobladex",
        "yoshisisland",
        "zelda2"
    },
    "against_the_storm": {
        "against_the_storm"
    },
    "against the storm": {
        "against_the_storm"
    },
    "against": {
        "against_the_storm"
    },
    "the": {
        "against_the_storm",
        "albw",
        "alttp",
        "alttpr",
        "banjo_tooie",
        "blasphemous",
        "cvcotm",
        "dark_souls_2",
        "diddy_kong_racing",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "earthbound",
        "enderlilies",
        "ffta",
        "grinch",
        "gstla",
        "hades",
        "hcniko",
        "into_the_breach",
        "jakanddaxter",
        "k64",
        "ladx",
        "ladx_beta",
        "landstalker",
        "lego_star_wars_tcs",
        "lufia2ac",
        "messenger",
        "metroidfusion",
        "mlss",
        "mm_recomp",
        "oot",
        "ori_wotw",
        "oribf",
        "overcooked2",
        "papermario",
        "rogue_legacy",
        "rotn",
        "simpsonshitnrun",
        "sims4",
        "skul",
        "sly1",
        "smo",
        "smz3",
        "sotn",
        "spire",
        "spyro3",
        "ss",
        "tboir",
        "terraria",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "twilight_princess",
        "tww",
        "undertale",
        "undertale_beta",
        "witness",
        "zelda2"
    },
    "storm": {
        "against_the_storm"
    },
    "strategy": {
        "against_the_storm",
        "balatro",
        "chainedechoes",
        "civ_6",
        "crystal_project",
        "dontstarvetogether",
        "factorio",
        "factorio_saws",
        "fm",
        "huniepop",
        "huniepop2",
        "inscryption_beta",
        "into_the_breach",
        "monster_sanctuary",
        "openrct2",
        "overcooked2",
        "peak",
        "rimworld",
        "satisfactory",
        "sc2",
        "schedule_i",
        "shapez",
        "slime_rancher",
        "spire",
        "stardew_valley",
        "terraria",
        "ufo50",
        "wargroove",
        "wargroove2",
        "yugioh06",
        "yugiohddm"
    },
    "indie": {
        "against_the_storm",
        "ahit",
        "am2r",
        "animal_well",
        "aquaria",
        "aus",
        "balatro",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cat_quest",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "crystal_project",
        "cuphead",
        "deltarune",
        "dlcquest",
        "dontstarvetogether",
        "dredge",
        "enderlilies",
        "factorio",
        "factorio_saws",
        "frogmonster",
        "funi_raccoon",
        "getting_over_it",
        "hades",
        "hcniko",
        "hk",
        "huniepop",
        "huniepop2",
        "hylics2",
        "inscryption_beta",
        "into_the_breach",
        "kindergarten_2",
        "lethal_company",
        "lingo",
        "lunacid",
        "messenger",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "musedash",
        "nine_sols",
        "noita",
        "openrct2",
        "osu",
        "outer_wilds",
        "overcooked2",
        "peak",
        "peaks_of_yore",
        "phoa",
        "powerwashsimulator",
        "pseudoregalia",
        "rabi_ribi",
        "raft",
        "refunct",
        "rimworld",
        "rogue_legacy",
        "ror1",
        "ror2",
        "rotn",
        "schedule_i",
        "shapez",
        "shivers",
        "shorthike",
        "silksong",
        "slime_rancher",
        "spire",
        "stardew_valley",
        "subnautica",
        "tboir",
        "terraria",
        "timespinner",
        "tunic",
        "ucg",
        "ufo50",
        "ultrakill",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "wargroove",
        "wargroove2",
        "witness",
        "yellowtaxi"
    },
    "simulator": {
        "against_the_storm",
        "civ_6",
        "dontstarvetogether",
        "doronko_wanko",
        "dredge",
        "factorio",
        "factorio_saws",
        "getting_over_it",
        "huniepop",
        "huniepop2",
        "into_the_breach",
        "minecraft",
        "noita",
        "openrct2",
        "outer_wilds",
        "overcooked2",
        "peak",
        "pinball_fx3",
        "placidplasticducksim",
        "pokemon_snap",
        "powerwashsimulator",
        "raft",
        "rimworld",
        "satisfactory",
        "schedule_i",
        "shapez",
        "sims4",
        "slime_rancher",
        "stardew_valley",
        "terraria"
    },
    "xbox series x|s": {
        "against_the_storm",
        "ahit",
        "animal_well",
        "balatro",
        "bomb_rush_cyberfunk",
        "brotato",
        "cccharles",
        "dredge",
        "enderlilies",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "kh3",
        "momodoramoonlitfarewell",
        "nine_sols",
        "ori_wotw",
        "outer_wilds",
        "phoa",
        "placidplasticducksim",
        "powerwashsimulator",
        "raft",
        "residentevil2remake",
        "residentevil3remake",
        "ror2",
        "satisfactory",
        "schedule_i",
        "silksong",
        "subnautica",
        "trackmania",
        "tunic",
        "vampire_survivors"
    },
    "xbox": {
        "against_the_storm",
        "ahit",
        "animal_well",
        "balatro",
        "bfbb",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "cuphead",
        "dark_souls_2",
        "dark_souls_3",
        "dlcquest",
        "dredge",
        "dsr",
        "dw1",
        "enderlilies",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "kh3",
        "lego_star_wars_tcs",
        "messenger",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "nine_sols",
        "ori_wotw",
        "oribf",
        "outer_wilds",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "poe",
        "portal2",
        "powerwashsimulator",
        "raft",
        "refunct",
        "residentevil2remake",
        "residentevil3remake",
        "rogue_legacy",
        "ror1",
        "ror2",
        "sadx",
        "satisfactory",
        "schedule_i",
        "shorthike",
        "silksong",
        "simpsonshitnrun",
        "sims4",
        "slime_rancher",
        "sonic_heroes",
        "sotn",
        "stardew_valley",
        "subnautica",
        "swr",
        "terraria",
        "timespinner",
        "trackmania",
        "tunic",
        "undertale",
        "undertale_beta",
        "vampire_survivors",
        "wargroove",
        "wargroove2",
        "witness"
    },
    "series": {
        "against_the_storm",
        "ahit",
        "animal_well",
        "balatro",
        "bomb_rush_cyberfunk",
        "brotato",
        "cccharles",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "dredge",
        "enderlilies",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "kh3",
        "momodoramoonlitfarewell",
        "nine_sols",
        "ori_wotw",
        "outer_wilds",
        "phoa",
        "placidplasticducksim",
        "powerwashsimulator",
        "raft",
        "residentevil2remake",
        "residentevil3remake",
        "ror2",
        "satisfactory",
        "schedule_i",
        "silksong",
        "subnautica",
        "trackmania",
        "tunic",
        "vampire_survivors"
    },
    "x|s": {
        "against_the_storm",
        "ahit",
        "animal_well",
        "balatro",
        "bomb_rush_cyberfunk",
        "brotato",
        "cccharles",
        "dredge",
        "enderlilies",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "kh3",
        "momodoramoonlitfarewell",
        "nine_sols",
        "ori_wotw",
        "outer_wilds",
        "phoa",
        "placidplasticducksim",
        "powerwashsimulator",
        "raft",
        "residentevil2remake",
        "residentevil3remake",
        "ror2",
        "satisfactory",
        "schedule_i",
        "silksong",
        "subnautica",
        "trackmania",
        "tunic",
        "vampire_survivors"
    },
    "nintendo switch": {
        "against_the_storm",
        "ahit",
        "animal_well",
        "balatro",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cat_quest",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "crystal_project",
        "cuphead",
        "deltarune",
        "dontstarvetogether",
        "doronko_wanko",
        "dredge",
        "dsr",
        "enderlilies",
        "factorio",
        "funi_raccoon",
        "hades",
        "hcniko",
        "hk",
        "inscryption_beta",
        "into_the_breach",
        "megamix",
        "messenger",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "musedash",
        "nine_sols",
        "ori_wotw",
        "oribf",
        "outer_wilds",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "pokemon_frlg",
        "portal2",
        "powerwashsimulator",
        "rabi_ribi",
        "refunct",
        "rogue_legacy",
        "ror1",
        "ror2",
        "rotn",
        "shorthike",
        "silksong",
        "smo",
        "stardew_valley",
        "subnautica",
        "swr",
        "tboir",
        "terraria",
        "timespinner",
        "tunic",
        "ufo50",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "wargroove",
        "wargroove2"
    },
    "nintendo": {
        "against_the_storm",
        "ahit",
        "albw",
        "alttp",
        "alttpr",
        "animal_well",
        "balatro",
        "banjo_tooie",
        "bfbb",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cat_quest",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "crystal_project",
        "ctjot",
        "cuphead",
        "cv64",
        "cv_dos",
        "deltarune",
        "diddy_kong_racing",
        "dk64",
        "dkc",
        "dkc2",
        "dontstarvetogether",
        "doronko_wanko",
        "dredge",
        "dsr",
        "dw1",
        "earthbound",
        "enderlilies",
        "factorio",
        "factorio_saws",
        "faxanadu",
        "ff1",
        "ff4fe",
        "ffmq",
        "funi_raccoon",
        "hades",
        "hcniko",
        "hk",
        "inscryption_beta",
        "into_the_breach",
        "k64",
        "kdl3",
        "kh3",
        "ladx",
        "lufia2ac",
        "luigismansion",
        "mario_kart_double_dash",
        "marioland2",
        "megamix",
        "melee",
        "messenger",
        "metroidfusion",
        "metroidprime",
        "mk64",
        "mm2",
        "mm3",
        "mm_recomp",
        "mmx3",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "musedash",
        "nine_sols",
        "oot",
        "ori_wotw",
        "oribf",
        "outer_wilds",
        "overcooked2",
        "papermario",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "pmd_eos",
        "pokemon_crystal",
        "pokemon_frlg",
        "pokemon_rb",
        "pokemon_snap",
        "portal2",
        "powerwashsimulator",
        "rabi_ribi",
        "refunct",
        "rogue_legacy",
        "ror1",
        "ror2",
        "rotn",
        "shorthike",
        "silksong",
        "simpsonshitnrun",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "smo",
        "sms",
        "smz3",
        "soe",
        "sonic_heroes",
        "star_fox_64",
        "stardew_valley",
        "subnautica",
        "swr",
        "tboir",
        "terraria",
        "tetrisattack",
        "timespinner",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "tunic",
        "tww",
        "ufo50",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "waffles",
        "wargroove",
        "wargroove2",
        "wario_ware_inc",
        "wl",
        "wl4",
        "yoshisisland",
        "zelda2"
    },
    "switch": {
        "against_the_storm",
        "ahit",
        "animal_well",
        "balatro",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cat_quest",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "crystal_project",
        "cuphead",
        "deltarune",
        "dontstarvetogether",
        "doronko_wanko",
        "dredge",
        "dsr",
        "enderlilies",
        "factorio",
        "factorio_saws",
        "funi_raccoon",
        "hades",
        "hcniko",
        "hk",
        "inscryption_beta",
        "into_the_breach",
        "kh3",
        "megamix",
        "messenger",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "musedash",
        "nine_sols",
        "ori_wotw",
        "oribf",
        "outer_wilds",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "pokemon_frlg",
        "portal2",
        "powerwashsimulator",
        "rabi_ribi",
        "refunct",
        "rogue_legacy",
        "ror1",
        "ror2",
        "rotn",
        "shorthike",
        "silksong",
        "smo",
        "stardew_valley",
        "subnautica",
        "swr",
        "tboir",
        "terraria",
        "timespinner",
        "tunic",
        "ufo50",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "wargroove",
        "wargroove2"
    },
    "playstation 4": {
        "against_the_storm",
        "ahit",
        "balatro",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cat_quest",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "cuphead",
        "dark_souls_3",
        "deltarune",
        "dredge",
        "dsr",
        "enderlilies",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "jakanddaxter",
        "messenger",
        "monster_sanctuary",
        "nine_sols",
        "outer_wilds",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "poe",
        "powerwashsimulator",
        "rabi_ribi",
        "refunct",
        "residentevil2remake",
        "residentevil3remake",
        "rogue_legacy",
        "ror1",
        "ror2",
        "shorthike",
        "silksong",
        "sims4",
        "slime_rancher",
        "stardew_valley",
        "subnautica",
        "swr",
        "terraria",
        "timespinner",
        "trackmania",
        "tunic",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "wargroove",
        "wargroove2",
        "witness"
    },
    "playstation": {
        "against_the_storm",
        "ahit",
        "animal_well",
        "apeescape",
        "balatro",
        "bfbb",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cat_quest",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "crystal_project",
        "cuphead",
        "dark_souls_2",
        "dark_souls_3",
        "deltarune",
        "dredge",
        "dsr",
        "dw1",
        "enderlilies",
        "fm",
        "grinch",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "jakanddaxter",
        "kh1",
        "kh2",
        "kh3",
        "lego_star_wars_tcs",
        "messenger",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "nine_sols",
        "outer_wilds",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "poe",
        "portal2",
        "powerwashsimulator",
        "rabi_ribi",
        "rac2",
        "rac3",
        "rac_size_matters",
        "raft",
        "refunct",
        "residentevil2remake",
        "residentevil3remake",
        "rogue_legacy",
        "ror1",
        "ror2",
        "sadx",
        "satisfactory",
        "shorthike",
        "silksong",
        "simpsonshitnrun",
        "sims4",
        "slime_rancher",
        "sly1",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "stardew_valley",
        "subnautica",
        "swr",
        "terraria",
        "timespinner",
        "trackmania",
        "tunic",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "wargroove",
        "wargroove2",
        "witness"
    },
    "4": {
        "against_the_storm",
        "ahit",
        "balatro",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cat_quest",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "cuphead",
        "dark_souls_3",
        "deltarune",
        "dredge",
        "dsr",
        "dw1",
        "enderlilies",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "jakanddaxter",
        "messenger",
        "monster_sanctuary",
        "nine_sols",
        "outer_wilds",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "poe",
        "powerwashsimulator",
        "rabi_ribi",
        "refunct",
        "residentevil2remake",
        "residentevil3remake",
        "rogue_legacy",
        "ror1",
        "ror2",
        "shorthike",
        "silksong",
        "sims4",
        "slime_rancher",
        "stardew_valley",
        "subnautica",
        "swr",
        "terraria",
        "timespinner",
        "trackmania",
        "tunic",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "wargroove",
        "wargroove2",
        "witness",
        "wl4"
    },
    "playstation 5": {
        "against_the_storm",
        "ahit",
        "animal_well",
        "balatro",
        "bomb_rush_cyberfunk",
        "brotato",
        "cccharles",
        "crosscode",
        "crystal_project",
        "deltarune",
        "dredge",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "kh3",
        "messenger",
        "momodoramoonlitfarewell",
        "nine_sols",
        "outer_wilds",
        "placidplasticducksim",
        "poe",
        "powerwashsimulator",
        "raft",
        "residentevil2remake",
        "residentevil3remake",
        "ror2",
        "satisfactory",
        "silksong",
        "subnautica",
        "trackmania",
        "tunic",
        "vampire_survivors"
    },
    "5": {
        "against_the_storm",
        "ahit",
        "animal_well",
        "balatro",
        "bomb_rush_cyberfunk",
        "brotato",
        "cccharles",
        "crosscode",
        "crystal_project",
        "deltarune",
        "dredge",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "kh3",
        "messenger",
        "momodoramoonlitfarewell",
        "nine_sols",
        "outer_wilds",
        "placidplasticducksim",
        "poe",
        "powerwashsimulator",
        "raft",
        "residentevil2remake",
        "residentevil3remake",
        "ror2",
        "satisfactory",
        "silksong",
        "subnautica",
        "trackmania",
        "tunic",
        "vampire_survivors"
    },
    "roguelite": {
        "against_the_storm",
        "brotato",
        "hades",
        "noita",
        "ror1",
        "ror2",
        "vampire_survivors"
    },
    "ahit": {
        "ahit"
    },
    "a hat in time": {
        "ahit"
    },
    "a": {
        "ahit",
        "albw",
        "alttp",
        "alttpr",
        "build_a_jetpack",
        "shorthike",
        "smz3"
    },
    "hat": {
        "ahit"
    },
    "in": {
        "ahit",
        "albw",
        "alttp",
        "alttpr",
        "earthbound",
        "kh1",
        "metroidprime",
        "oot",
        "papermario",
        "sm",
        "sm_map_rando",
        "sms",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "waffles",
        "zelda2"
    },
    "time": {
        "ahit",
        "alttp",
        "alttpr",
        "apeescape",
        "ctjot",
        "cv64",
        "diddy_kong_racing",
        "earthbound",
        "ffta",
        "jakanddaxter",
        "ladx_beta",
        "metroidfusion",
        "metroidprime",
        "mk64",
        "mm_recomp",
        "oot",
        "outer_wilds",
        "pmd_eos",
        "pokemon_crystal",
        "pokemon_emerald",
        "rac3",
        "rac_size_matters",
        "rogue_legacy",
        "ror1",
        "shorthike",
        "simpsonshitnrun",
        "sly1",
        "sm",
        "sm_map_rando",
        "sms",
        "spyro3",
        "timespinner",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tmc",
        "trackmania",
        "v6",
        "wario_ware_inc",
        "witness",
        "wl4"
    },
    "first person": {
        "ahit",
        "cccharles",
        "cv64",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "earthbound",
        "fm",
        "frogmonster",
        "funi_raccoon",
        "heretic",
        "heretic_beta",
        "huniepop",
        "huniepop2",
        "hylics2",
        "inscryption_beta",
        "lethal_company",
        "lingo",
        "lunacid",
        "metroidprime",
        "minecraft",
        "outer_wilds",
        "peaks_of_yore",
        "pokemon_snap",
        "portal2",
        "powerwashsimulator",
        "quake",
        "rac_size_matters",
        "raft",
        "refunct",
        "satisfactory",
        "schedule_i",
        "shivers",
        "sims4",
        "slime_rancher",
        "star_fox_64",
        "subnautica",
        "swr",
        "trackmania",
        "ultrakill",
        "witness",
        "yugiohddm",
        "zork_grand_inquisitor"
    },
    "first": {
        "ahit",
        "cccharles",
        "cv64",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "earthbound",
        "fm",
        "frogmonster",
        "funi_raccoon",
        "heretic",
        "heretic_beta",
        "huniepop",
        "huniepop2",
        "hylics2",
        "inscryption_beta",
        "lethal_company",
        "lingo",
        "lunacid",
        "metroidprime",
        "minecraft",
        "outer_wilds",
        "peaks_of_yore",
        "pokemon_snap",
        "portal2",
        "powerwashsimulator",
        "quake",
        "rac_size_matters",
        "raft",
        "refunct",
        "satisfactory",
        "schedule_i",
        "shivers",
        "sims4",
        "slime_rancher",
        "star_fox_64",
        "subnautica",
        "swr",
        "trackmania",
        "ultrakill",
        "witness",
        "yugiohddm",
        "zork_grand_inquisitor"
    },
    "person": {
        "ahit",
        "albw",
        "apeescape",
        "banjo_tooie",
        "bfbb",
        "bomb_rush_cyberfunk",
        "cat_quest",
        "cccharles",
        "crystal_project",
        "cv64",
        "dark_souls_2",
        "dark_souls_3",
        "diddy_kong_racing",
        "dk64",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "dsr",
        "duke3d",
        "dw1",
        "earthbound",
        "fm",
        "frogmonster",
        "funi_raccoon",
        "getting_over_it",
        "grinch",
        "gstla",
        "hcniko",
        "heretic",
        "heretic_beta",
        "hitman_woa",
        "huniepop",
        "huniepop2",
        "hylics2",
        "inscryption_beta",
        "jakanddaxter",
        "kh1",
        "kh2",
        "kh3",
        "lego_star_wars_tcs",
        "lethal_company",
        "lingo",
        "luigismansion",
        "lunacid",
        "madou",
        "mario_kart_double_dash",
        "megamix",
        "metroidprime",
        "minecraft",
        "mk64",
        "mm_recomp",
        "oot",
        "outer_wilds",
        "papermario",
        "peaks_of_yore",
        "placidplasticducksim",
        "pokemon_snap",
        "portal2",
        "powerwashsimulator",
        "pseudoregalia",
        "quake",
        "rac2",
        "rac3",
        "rac_size_matters",
        "raft",
        "refunct",
        "residentevil2remake",
        "residentevil3remake",
        "ror2",
        "sadx",
        "satisfactory",
        "schedule_i",
        "shivers",
        "simpsonshitnrun",
        "sims4",
        "slime_rancher",
        "sly1",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "soe",
        "sonic_heroes",
        "spyro3",
        "srb2",
        "ss",
        "star_fox_64",
        "subnautica",
        "swr",
        "toontown",
        "trackmania",
        "ttyd",
        "twilight_princess",
        "tww",
        "ultrakill",
        "wario_ware_inc",
        "witness",
        "xenobladex",
        "yellowtaxi",
        "yugiohddm",
        "zork_grand_inquisitor"
    },
    "third person": {
        "ahit",
        "albw",
        "apeescape",
        "banjo_tooie",
        "bfbb",
        "bomb_rush_cyberfunk",
        "cat_quest",
        "crystal_project",
        "cv64",
        "dark_souls_2",
        "dark_souls_3",
        "diddy_kong_racing",
        "dk64",
        "dsr",
        "dw1",
        "funi_raccoon",
        "getting_over_it",
        "grinch",
        "gstla",
        "hcniko",
        "hitman_woa",
        "hylics2",
        "jakanddaxter",
        "kh1",
        "kh2",
        "kh3",
        "lego_star_wars_tcs",
        "luigismansion",
        "madou",
        "mario_kart_double_dash",
        "megamix",
        "minecraft",
        "mk64",
        "mm_recomp",
        "oot",
        "papermario",
        "placidplasticducksim",
        "pseudoregalia",
        "rac2",
        "rac3",
        "rac_size_matters",
        "raft",
        "residentevil2remake",
        "residentevil3remake",
        "ror2",
        "sadx",
        "schedule_i",
        "simpsonshitnrun",
        "sims4",
        "sly1",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "soe",
        "sonic_heroes",
        "spyro3",
        "srb2",
        "ss",
        "star_fox_64",
        "swr",
        "toontown",
        "trackmania",
        "ttyd",
        "twilight_princess",
        "tww",
        "wario_ware_inc",
        "xenobladex",
        "yellowtaxi"
    },
    "third": {
        "ahit",
        "albw",
        "apeescape",
        "banjo_tooie",
        "bfbb",
        "bomb_rush_cyberfunk",
        "cat_quest",
        "crystal_project",
        "cv64",
        "dark_souls_2",
        "dark_souls_3",
        "diddy_kong_racing",
        "dk64",
        "dsr",
        "dw1",
        "funi_raccoon",
        "getting_over_it",
        "grinch",
        "gstla",
        "hcniko",
        "hitman_woa",
        "hylics2",
        "jakanddaxter",
        "kh1",
        "kh2",
        "kh3",
        "lego_star_wars_tcs",
        "luigismansion",
        "madou",
        "mario_kart_double_dash",
        "megamix",
        "minecraft",
        "mk64",
        "mm_recomp",
        "oot",
        "papermario",
        "placidplasticducksim",
        "pseudoregalia",
        "rac2",
        "rac3",
        "rac_size_matters",
        "raft",
        "residentevil2remake",
        "residentevil3remake",
        "ror2",
        "sadx",
        "schedule_i",
        "simpsonshitnrun",
        "sims4",
        "sly1",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "soe",
        "sonic_heroes",
        "spyro3",
        "srb2",
        "ss",
        "star_fox_64",
        "swr",
        "toontown",
        "trackmania",
        "ttyd",
        "twilight_princess",
        "tww",
        "wario_ware_inc",
        "xenobladex",
        "yellowtaxi"
    },
    "platform": {
        "ahit",
        "am2r",
        "animal_well",
        "apeescape",
        "aquaria",
        "aus",
        "banjo_tooie",
        "bfbb",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "celeste",
        "crystal_project",
        "cuphead",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dk64",
        "dkc",
        "dkc2",
        "dlcquest",
        "enderlilies",
        "faxanadu",
        "funi_raccoon",
        "getting_over_it",
        "grinch",
        "hcniko",
        "hk",
        "hylics2",
        "jakanddaxter",
        "k64",
        "kdl3",
        "lego_star_wars_tcs",
        "marioland2",
        "melee",
        "messenger",
        "metroidfusion",
        "metroidprime",
        "mm2",
        "mm3",
        "mmx3",
        "mmzero3",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "mzm",
        "nine_sols",
        "ori_wotw",
        "oribf",
        "peaks_of_yore",
        "phoa",
        "portal2",
        "pseudoregalia",
        "rabi_ribi",
        "rac2",
        "rac3",
        "rac_size_matters",
        "refunct",
        "rogue_legacy",
        "ror1",
        "sadx",
        "saving_princess",
        "silksong",
        "simpsonshitnrun",
        "sly1",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "smo",
        "sms",
        "smz3",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "srb2",
        "terraria",
        "timespinner",
        "ufo50",
        "ultrakill",
        "v6",
        "waffles",
        "wl",
        "wl4",
        "yellowtaxi",
        "yoshisisland",
        "zelda2",
        "zillion"
    },
    "action": {
        "ahit",
        "albw",
        "alttp",
        "alttpr",
        "am2r",
        "animal_well",
        "apeescape",
        "aus",
        "banjo_tooie",
        "bfbb",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cat_quest",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "ctjot",
        "cuphead",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dark_souls_2",
        "dark_souls_3",
        "deltarune",
        "diddy_kong_racing",
        "dk64",
        "dkc",
        "dkc2",
        "dlcquest",
        "dontstarvetogether",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "doronko_wanko",
        "dredge",
        "dsr",
        "duke3d",
        "dw1",
        "earthbound",
        "enderlilies",
        "faxanadu",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffvcd",
        "frogmonster",
        "funi_raccoon",
        "getting_over_it",
        "gl",
        "grinch",
        "gstla",
        "hades",
        "hcniko",
        "hitman_woa",
        "hk",
        "jakanddaxter",
        "k64",
        "kdl3",
        "kh1",
        "kh2",
        "kh3",
        "ladx",
        "ladx_beta",
        "landstalker",
        "lego_star_wars_tcs",
        "lethal_company",
        "luigismansion",
        "lunacid",
        "mario_kart_double_dash",
        "marioland2",
        "melee",
        "messenger",
        "metroidfusion",
        "metroidprime",
        "mk64",
        "mlss",
        "mm2",
        "mm3",
        "mm_recomp",
        "mmbn3",
        "mmx3",
        "mmzero3",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "musedash",
        "mzm",
        "nine_sols",
        "noita",
        "oot",
        "ori_wotw",
        "oribf",
        "osu",
        "outer_wilds",
        "overcooked2",
        "papermario",
        "peak",
        "peaks_of_yore",
        "phoa",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "pokemon_snap",
        "portal2",
        "pseudoregalia",
        "quake",
        "rabi_ribi",
        "rac2",
        "rac3",
        "rac_size_matters",
        "residentevil2remake",
        "residentevil3remake",
        "rogue_legacy",
        "ror1",
        "ror2",
        "rotn",
        "sadx",
        "sc2",
        "schedule_i",
        "silksong",
        "simpsonshitnrun",
        "sims4",
        "slime_rancher",
        "sly1",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "smo",
        "sms",
        "smz3",
        "soe",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "srb2",
        "ss",
        "star_fox_64",
        "swr",
        "terraria",
        "tetrisattack",
        "timespinner",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "trackmania",
        "ttyd",
        "tunic",
        "twilight_princess",
        "tww",
        "tyrian",
        "ucg",
        "ufo50",
        "ultrakill",
        "v6",
        "vampire_survivors",
        "waffles",
        "wario_ware_inc",
        "wl",
        "wl4",
        "xenobladex",
        "yellowtaxi",
        "yoshisisland",
        "zelda2"
    },
    "xbox one": {
        "ahit",
        "balatro",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "cuphead",
        "dark_souls_3",
        "dredge",
        "dsr",
        "enderlilies",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "messenger",
        "monster_sanctuary",
        "nine_sols",
        "ori_wotw",
        "oribf",
        "outer_wilds",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "poe",
        "powerwashsimulator",
        "refunct",
        "residentevil2remake",
        "residentevil3remake",
        "rogue_legacy",
        "ror1",
        "ror2",
        "shorthike",
        "silksong",
        "sims4",
        "slime_rancher",
        "stardew_valley",
        "subnautica",
        "swr",
        "terraria",
        "timespinner",
        "trackmania",
        "tunic",
        "undertale",
        "undertale_beta",
        "vampire_survivors",
        "wargroove",
        "wargroove2",
        "witness"
    },
    "one": {
        "ahit",
        "balatro",
        "blasphemous",
        "bomb_rush_cyberfunk",
        "brotato",
        "cccharles",
        "celeste",
        "chainedechoes",
        "crosscode",
        "cuphead",
        "dark_souls_3",
        "dredge",
        "dsr",
        "enderlilies",
        "hades",
        "hitman_woa",
        "hk",
        "inscryption_beta",
        "messenger",
        "monster_sanctuary",
        "nine_sols",
        "ori_wotw",
        "oribf",
        "outer_wilds",
        "overcooked2",
        "phoa",
        "pinball_fx3",
        "placidplasticducksim",
        "poe",
        "powerwashsimulator",
        "refunct",
        "residentevil2remake",
        "residentevil3remake",
        "rogue_legacy",
        "ror1",
        "ror2",
        "shorthike",
        "silksong",
        "sims4",
        "slime_rancher",
        "stardew_valley",
        "subnautica",
        "swr",
        "terraria",
        "timespinner",
        "trackmania",
        "tunic",
        "undertale",
        "undertale_beta",
        "vampire_survivors",
        "wargroove",
        "wargroove2",
        "witness"
    },
    "mac": {
        "ahit",
        "aquaria",
        "balatro",
        "blasphemous",
        "brotato",
        "cat_quest",
        "celeste",
        "chainedechoes",
        "civ_6",
        "crosscode",
        "crystal_project",
        "cuphead",
        "deltarune",
        "dlcquest",
        "dontstarvetogether",
        "doom_ii",
        "doom_ii_beta",
        "dredge",
        "duke3d",
        "factorio",
        "factorio_saws",
        "getting_over_it",
        "hades",
        "heretic",
        "heretic_beta",
        "hitman_woa",
        "hk",
        "huniepop",
        "huniepop2",
        "hylics2",
        "inscryption_beta",
        "into_the_breach",
        "landstalker",
        "lego_star_wars_tcs",
        "minecraft",
        "monster_sanctuary",
        "musedash",
        "nine_sols",
        "openrct2",
        "osrs",
        "osu",
        "overcooked2",
        "peggle_deluxe",
        "peggle_nights",
        "phoa",
        "poe",
        "portal2",
        "quake",
        "refunct",
        "residentevil2remake",
        "residentevil3remake",
        "rimworld",
        "rogue_legacy",
        "ror1",
        "sc2",
        "shapez",
        "shorthike",
        "silksong",
        "sims4",
        "slime_rancher",
        "spire",
        "stardew_valley",
        "subnautica",
        "swr",
        "terraria",
        "timespinner",
        "toontown",
        "tunic",
        "tyrian",
        "ucg",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors",
        "witness",
        "zork_grand_inquisitor"
    },
    "spaceship": {
        "ahit",
        "civ_6",
        "duke3d",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "rac_size_matters",
        "star_fox_64",
        "v6"
    },
    "crowdfunding": {
        "ahit",
        "crosscode",
        "hk",
        "rabi_ribi",
        "ror1",
        "timespinner"
    },
    "female protagonist": {
        "ahit",
        "celeste",
        "cv64",
        "cv_dos",
        "dkc2",
        "earthbound",
        "enderlilies",
        "hcniko",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "portal2",
        "rabi_ribi",
        "residentevil3remake",
        "rogue_legacy",
        "rotn",
        "shorthike",
        "silksong",
        "slime_rancher",
        "sm",
        "sm_map_rando",
        "timespinner"
    },
    "female": {
        "ahit",
        "celeste",
        "cv64",
        "cv_dos",
        "dkc2",
        "earthbound",
        "enderlilies",
        "hcniko",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "portal2",
        "rabi_ribi",
        "residentevil3remake",
        "rogue_legacy",
        "rotn",
        "shorthike",
        "silksong",
        "slime_rancher",
        "sm",
        "sm_map_rando",
        "timespinner"
    },
    "protagonist": {
        "ahit",
        "alttp",
        "alttpr",
        "blasphemous",
        "celeste",
        "cv64",
        "cv_dos",
        "dkc",
        "dkc2",
        "doom_1993",
        "doom_1993_beta",
        "earthbound",
        "enderlilies",
        "gstla",
        "hcniko",
        "hk",
        "jakanddaxter",
        "k64",
        "ladx",
        "ladx_beta",
        "metroidfusion",
        "metroidprime",
        "mlss",
        "mzm",
        "oot",
        "papermario",
        "pokemon_emerald",
        "pokemon_snap",
        "portal2",
        "quake",
        "rabi_ribi",
        "residentevil3remake",
        "rogue_legacy",
        "rotn",
        "shorthike",
        "silksong",
        "slime_rancher",
        "sm",
        "sm_map_rando",
        "ss",
        "timespinner",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "ultrakill",
        "zelda2"
    },
    "cute": {
        "ahit",
        "animal_well",
        "celeste",
        "hcniko",
        "musedash",
        "rabi_ribi",
        "rotn",
        "shorthike",
        "sims4",
        "slime_rancher",
        "tunic",
        "undertale",
        "undertale_beta"
    },
    "swimming": {
        "ahit",
        "albw",
        "alttp",
        "alttpr",
        "aquaria",
        "banjo_tooie",
        "dkc",
        "dkc2",
        "duke3d",
        "hcniko",
        "jakanddaxter",
        "kh1",
        "minecraft",
        "oot",
        "quake",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "spyro3",
        "subnautica",
        "terraria",
        "tloz_ooa",
        "tmc",
        "wl4"
    },
    "time travel": {
        "ahit",
        "apeescape",
        "ctjot",
        "earthbound",
        "mm_recomp",
        "oot",
        "outer_wilds",
        "pmd_eos",
        "timespinner",
        "tloz_ooa",
        "tloz_oos"
    },
    "travel": {
        "ahit",
        "albw",
        "alttp",
        "alttpr",
        "apeescape",
        "ctjot",
        "doom_ii",
        "doom_ii_beta",
        "earthbound",
        "mm_recomp",
        "oot",
        "outer_wilds",
        "pmd_eos",
        "portal2",
        "timespinner",
        "tloz_ooa",
        "tloz_oos"
    },
    "snow": {
        "ahit",
        "albw",
        "celeste",
        "cv_dos",
        "diddy_kong_racing",
        "dkc",
        "ffta",
        "gstla",
        "hcniko",
        "jakanddaxter",
        "lego_star_wars_tcs",
        "metroidprime",
        "minecraft",
        "mk64",
        "shorthike",
        "sm64ex",
        "sm64hacks",
        "stardew_valley",
        "terraria"
    },
    "wall jump": {
        "ahit",
        "cvcotm",
        "metroidfusion",
        "mmx3",
        "mzm",
        "oribf",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "smo",
        "sms"
    },
    "wall": {
        "ahit",
        "banjo_tooie",
        "cvcotm",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ffta",
        "jakanddaxter",
        "ladx",
        "ladx_beta",
        "metroidfusion",
        "mlss",
        "mmx3",
        "mzm",
        "oribf",
        "papermario",
        "rac3",
        "rac_size_matters",
        "rogue_legacy",
        "simpsonshitnrun",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "smo",
        "sms",
        "tmc",
        "ttyd",
        "undertale",
        "undertale_beta"
    },
    "jump": {
        "ahit",
        "cvcotm",
        "metroidfusion",
        "mmx3",
        "mzm",
        "oribf",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "smo",
        "sms"
    },
    "action-adventure": {
        "ahit",
        "albw",
        "alttp",
        "alttpr",
        "am2r",
        "aquaria",
        "aus",
        "banjo_tooie",
        "crosscode",
        "cv64",
        "cvcotm",
        "dark_souls_2",
        "dark_souls_3",
        "dontstarvetogether",
        "grinch",
        "hk",
        "kh1",
        "ladx",
        "ladx_beta",
        "landstalker",
        "luigismansion",
        "metroidfusion",
        "metroidprime",
        "minecraft",
        "mm_recomp",
        "oot",
        "rabi_ribi",
        "rac3",
        "rac_size_matters",
        "rogue_legacy",
        "schedule_i",
        "sm",
        "sm_map_rando",
        "sms",
        "sotn",
        "ss",
        "terraria",
        "timespinner",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "tww",
        "xenobladex",
        "zelda2",
        "zillion"
    },
    "3d platformer": {
        "ahit",
        "bfbb",
        "bomb_rush_cyberfunk",
        "hcniko",
        "refunct",
        "shorthike",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "sonic_heroes"
    },
    "3d": {
        "ahit",
        "albw",
        "apeescape",
        "bfbb",
        "bomb_rush_cyberfunk",
        "crystal_project",
        "cv64",
        "dark_souls_2",
        "dark_souls_3",
        "dk64",
        "dredge",
        "dsr",
        "duke3d",
        "dw1",
        "frogmonster",
        "hcniko",
        "hylics2",
        "jakanddaxter",
        "k64",
        "kh1",
        "lego_star_wars_tcs",
        "lingo",
        "luigismansion",
        "metroidprime",
        "minecraft",
        "mk64",
        "oot",
        "poe",
        "pokemon_snap",
        "powerwashsimulator",
        "quake",
        "rac3",
        "rac_size_matters",
        "refunct",
        "schedule_i",
        "shorthike",
        "simpsonshitnrun",
        "sly1",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "ss",
        "star_fox_64",
        "tloz_ph",
        "tloz_st",
        "trackmania",
        "ttyd",
        "tunic",
        "witness",
        "xenobladex"
    },
    "platformer": {
        "ahit",
        "bfbb",
        "bomb_rush_cyberfunk",
        "hcniko",
        "refunct",
        "shorthike",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "sonic_heroes"
    },
    "albw": {
        "albw"
    },
    "a link between worlds": {
        "albw"
    },
    "link": {
        "albw",
        "alttp",
        "alttpr",
        "smz3",
        "zelda2"
    },
    "between": {
        "albw"
    },
    "worlds": {
        "albw"
    },
    "the legend of zelda: a link between worlds": {
        "albw"
    },
    "legend": {
        "albw",
        "alttp",
        "alttpr",
        "ladx",
        "ladx_beta",
        "mm_recomp",
        "oot",
        "ss",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "twilight_princess",
        "tww"
    },
    "of": {
        "albw",
        "alttp",
        "alttpr",
        "am2r",
        "ctjot",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "enderlilies",
        "ffta",
        "hitman_woa",
        "isles_of_trials",
        "jakanddaxter",
        "ladx",
        "ladx_beta",
        "landstalker",
        "lufia2ac",
        "luigismansion",
        "mm_recomp",
        "oot",
        "ori_wotw",
        "oribf",
        "peaks_of_yore",
        "pmd_eos",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "ror1",
        "ror2",
        "rotn",
        "sc2",
        "sly1",
        "sms",
        "soe",
        "sotn",
        "spyro3",
        "ss",
        "star_fox_64",
        "tboir",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "twilight_princess",
        "tww",
        "zelda2"
    },
    "zelda": {
        "albw",
        "alttp",
        "alttpr",
        "ladx",
        "ladx_beta",
        "mm_recomp",
        "oot",
        "ss",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "twilight_princess",
        "tww",
        "zelda2"
    },
    "puzzle": {
        "albw",
        "alttp",
        "alttpr",
        "animal_well",
        "bumpstik",
        "candybox2",
        "crosscode",
        "cv64",
        "deltarune",
        "duke3d",
        "hcniko",
        "huniepop",
        "huniepop2",
        "inscryption_beta",
        "into_the_breach",
        "ladx",
        "ladx_beta",
        "lingo",
        "lufia2ac",
        "mm_recomp",
        "oot",
        "oribf",
        "outer_wilds",
        "peggle_deluxe",
        "peggle_nights",
        "placidplasticducksim",
        "portal2",
        "refunct",
        "rogue_legacy",
        "shapez",
        "shivers",
        "spyro3",
        "ss",
        "tetrisattack",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "tunic",
        "twilight_princess",
        "tww",
        "ufo50",
        "undertale",
        "undertale_beta",
        "v6",
        "witness",
        "wl4",
        "yugiohddm",
        "zillion",
        "zork_grand_inquisitor"
    },
    "sandbox": {
        "albw",
        "dontstarvetogether",
        "factorio",
        "factorio_saws",
        "faxanadu",
        "funi_raccoon",
        "hitman_woa",
        "landstalker",
        "minecraft",
        "noita",
        "oot",
        "osrs",
        "placidplasticducksim",
        "powerwashsimulator",
        "raft",
        "satisfactory",
        "shapez",
        "sims4",
        "smo",
        "sms",
        "stardew_valley",
        "terraria",
        "xenobladex"
    },
    "open world": {
        "albw",
        "cccharles",
        "dontstarvetogether",
        "dredge",
        "ffvcd",
        "frogmonster",
        "gstla",
        "jakanddaxter",
        "lingo",
        "lunacid",
        "metroidprime",
        "minecraft",
        "mm_recomp",
        "mzm",
        "oot",
        "osrs",
        "outer_wilds",
        "phoa",
        "pokemon_rb",
        "raft",
        "satisfactory",
        "schedule_i",
        "shorthike",
        "simpsonshitnrun",
        "slime_rancher",
        "sm64ex",
        "sm64hacks",
        "smo",
        "smz3",
        "sotn",
        "ss",
        "subnautica",
        "terraria",
        "tloz",
        "toontown",
        "witness",
        "xenobladex"
    },
    "open": {
        "albw",
        "cccharles",
        "dontstarvetogether",
        "dredge",
        "ffvcd",
        "frogmonster",
        "gstla",
        "jakanddaxter",
        "lingo",
        "lunacid",
        "metroidprime",
        "minecraft",
        "mm_recomp",
        "mzm",
        "oot",
        "osrs",
        "outer_wilds",
        "phoa",
        "pokemon_rb",
        "raft",
        "satisfactory",
        "schedule_i",
        "shorthike",
        "simpsonshitnrun",
        "slime_rancher",
        "sm64ex",
        "sm64hacks",
        "smo",
        "smz3",
        "sotn",
        "ss",
        "subnautica",
        "terraria",
        "tloz",
        "toontown",
        "witness",
        "xenobladex"
    },
    "world": {
        "albw",
        "alttp",
        "alttpr",
        "aquaria",
        "cccharles",
        "cv_dos",
        "dark_souls_2",
        "dkc",
        "dkc2",
        "dontstarvetogether",
        "doom_ii",
        "doom_ii_beta",
        "dredge",
        "duke3d",
        "dw1",
        "earthbound",
        "ffvcd",
        "frogmonster",
        "gstla",
        "hitman_woa",
        "jakanddaxter",
        "ladx",
        "ladx_beta",
        "lingo",
        "lunacid",
        "metroidprime",
        "minecraft",
        "mm_recomp",
        "mzm",
        "oot",
        "osrs",
        "outer_wilds",
        "phoa",
        "pokemon_crystal",
        "pokemon_rb",
        "portal2",
        "raft",
        "satisfactory",
        "schedule_i",
        "shorthike",
        "simpsonshitnrun",
        "slime_rancher",
        "sm64ex",
        "sm64hacks",
        "smo",
        "smz3",
        "sotn",
        "ss",
        "subnautica",
        "terraria",
        "tloz",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "toontown",
        "v6",
        "waffles",
        "witness",
        "xenobladex",
        "yoshisisland",
        "yugioh06",
        "zelda2"
    },
    "historical": {
        "albw",
        "candybox2",
        "civ_6",
        "fm",
        "heretic",
        "heretic_beta",
        "soe",
        "ss"
    },
    "nintendo 3ds": {
        "albw",
        "ff1",
        "ladx",
        "marioland2",
        "metroidfusion",
        "mm2",
        "mm3",
        "pokemon_crystal",
        "pokemon_rb",
        "terraria",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "v6",
        "wario_ware_inc",
        "wl",
        "wl4",
        "zelda2"
    },
    "3ds": {
        "albw",
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "ff1",
        "ladx",
        "marioland2",
        "metroidfusion",
        "mm2",
        "mm3",
        "mmx3",
        "pokemon_crystal",
        "pokemon_rb",
        "sm",
        "sm_map_rando",
        "terraria",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "v6",
        "waffles",
        "wario_ware_inc",
        "wl",
        "wl4",
        "zelda2"
    },
    "bow and arrow": {
        "albw",
        "alttp",
        "alttpr",
        "cuphead",
        "cv_dos",
        "dark_souls_2",
        "ffta",
        "gl",
        "ladx",
        "ladx_beta",
        "minecraft",
        "oot",
        "poe",
        "rogue_legacy",
        "ror1",
        "ss",
        "terraria",
        "tloz_oos",
        "tloz_ph",
        "tmc"
    },
    "bow": {
        "albw",
        "alttp",
        "alttpr",
        "cuphead",
        "cv_dos",
        "dark_souls_2",
        "ffta",
        "gl",
        "ladx",
        "ladx_beta",
        "minecraft",
        "oot",
        "poe",
        "rogue_legacy",
        "ror1",
        "ss",
        "terraria",
        "tloz_oos",
        "tloz_ph",
        "tmc"
    },
    "and": {
        "albw",
        "alttp",
        "alttpr",
        "blasphemous",
        "cuphead",
        "cv64",
        "cv_dos",
        "dark_souls_2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ffta",
        "gl",
        "hades",
        "jakanddaxter",
        "kh3",
        "ladx",
        "ladx_beta",
        "minecraft",
        "mmx3",
        "mmzero3",
        "nine_sols",
        "oot",
        "ori_wotw",
        "oribf",
        "poe",
        "pokemon_frlg",
        "pokemon_rb",
        "quake",
        "rac3",
        "rogue_legacy",
        "ror1",
        "simpsonshitnrun",
        "sly1",
        "smz3",
        "ss",
        "terraria",
        "tloz_oos",
        "tloz_ph",
        "tmc"
    },
    "arrow": {
        "albw",
        "alttp",
        "alttpr",
        "cuphead",
        "cv_dos",
        "dark_souls_2",
        "ffta",
        "gl",
        "ladx",
        "ladx_beta",
        "minecraft",
        "oot",
        "poe",
        "rogue_legacy",
        "ror1",
        "ss",
        "terraria",
        "tloz_oos",
        "tloz_ph",
        "tmc"
    },
    "androgyny": {
        "albw",
        "ffta",
        "ffvcd",
        "gstla",
        "oot",
        "sotn",
        "ss"
    },
    "minigames": {
        "albw",
        "apeescape",
        "aus",
        "dk64",
        "gstla",
        "hcniko",
        "k64",
        "kh1",
        "oot",
        "pokemon_crystal",
        "pokemon_emerald",
        "rac3",
        "rogue_legacy",
        "rotn",
        "spyro3",
        "stardew_valley",
        "tloz_ooa",
        "tloz_ph",
        "toontown",
        "wario_ware_inc",
        "wl4"
    },
    "magic": {
        "albw",
        "alttp",
        "alttpr",
        "aquaria",
        "candybox2",
        "ctjot",
        "cuphead",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dark_souls_2",
        "dsr",
        "faxanadu",
        "ffta",
        "gl",
        "gstla",
        "heretic",
        "heretic_beta",
        "ladx",
        "ladx_beta",
        "noita",
        "poe",
        "rabi_ribi",
        "rogue_legacy",
        "sotn",
        "terraria",
        "tloz_oos",
        "tmc",
        "ttyd",
        "zelda2",
        "zork_grand_inquisitor"
    },
    "save point": {
        "albw",
        "aquaria",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dkc",
        "dkc2",
        "earthbound",
        "faxanadu",
        "gstla",
        "jakanddaxter",
        "kh1",
        "luigismansion",
        "metroidfusion",
        "metroidprime",
        "mlss",
        "mzm",
        "papermario",
        "sm",
        "sm_map_rando",
        "sotn",
        "ttyd",
        "v6"
    },
    "save": {
        "albw",
        "aquaria",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dkc",
        "dkc2",
        "earthbound",
        "faxanadu",
        "gstla",
        "jakanddaxter",
        "kh1",
        "luigismansion",
        "metroidfusion",
        "metroidprime",
        "mlss",
        "mzm",
        "papermario",
        "sm",
        "sm_map_rando",
        "sotn",
        "ttyd",
        "v6"
    },
    "point": {
        "albw",
        "aquaria",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dkc",
        "dkc2",
        "earthbound",
        "faxanadu",
        "gstla",
        "jakanddaxter",
        "kh1",
        "luigismansion",
        "metroidfusion",
        "metroidprime",
        "mlss",
        "mzm",
        "papermario",
        "sm",
        "sm_map_rando",
        "sotn",
        "ttyd",
        "v6"
    },
    "digital distribution": {
        "albw",
        "apeescape",
        "banjo_tooie",
        "celeste",
        "civ_6",
        "crosscode",
        "cuphead",
        "dk64",
        "dkc",
        "dkc2",
        "dlcquest",
        "dontstarvetogether",
        "doom_ii",
        "doom_ii_beta",
        "dredge",
        "duke3d",
        "factorio",
        "getting_over_it",
        "heretic",
        "heretic_beta",
        "huniepop2",
        "ladx",
        "minecraft",
        "mlss",
        "musedash",
        "oot",
        "oribf",
        "pinball_fx3",
        "portal2",
        "quake",
        "rac_size_matters",
        "rogue_legacy",
        "sm64ex",
        "sm64hacks",
        "sotn",
        "terraria",
        "timespinner",
        "tloz_oos",
        "tmc",
        "tunic",
        "ufo50",
        "v6",
        "waffles",
        "wario_ware_inc",
        "witness",
        "wl4",
        "yoshisisland"
    },
    "digital": {
        "albw",
        "apeescape",
        "banjo_tooie",
        "celeste",
        "civ_6",
        "crosscode",
        "cuphead",
        "dk64",
        "dkc",
        "dkc2",
        "dlcquest",
        "dontstarvetogether",
        "doom_ii",
        "doom_ii_beta",
        "dredge",
        "duke3d",
        "factorio",
        "getting_over_it",
        "heretic",
        "heretic_beta",
        "huniepop2",
        "ladx",
        "minecraft",
        "mlss",
        "musedash",
        "oot",
        "oribf",
        "pinball_fx3",
        "portal2",
        "quake",
        "rac_size_matters",
        "rogue_legacy",
        "sm64ex",
        "sm64hacks",
        "sotn",
        "terraria",
        "timespinner",
        "tloz_oos",
        "tmc",
        "tunic",
        "ufo50",
        "v6",
        "waffles",
        "wario_ware_inc",
        "witness",
        "wl4",
        "yoshisisland"
    },
    "distribution": {
        "albw",
        "apeescape",
        "banjo_tooie",
        "celeste",
        "civ_6",
        "crosscode",
        "cuphead",
        "dk64",
        "dkc",
        "dkc2",
        "dlcquest",
        "dontstarvetogether",
        "doom_ii",
        "doom_ii_beta",
        "dredge",
        "duke3d",
        "factorio",
        "getting_over_it",
        "heretic",
        "heretic_beta",
        "huniepop2",
        "ladx",
        "minecraft",
        "mlss",
        "musedash",
        "oot",
        "oribf",
        "pinball_fx3",
        "portal2",
        "quake",
        "rac_size_matters",
        "rogue_legacy",
        "sm64ex",
        "sm64hacks",
        "sotn",
        "terraria",
        "timespinner",
        "tloz_oos",
        "tmc",
        "tunic",
        "ufo50",
        "v6",
        "waffles",
        "wario_ware_inc",
        "witness",
        "wl4",
        "yoshisisland"
    },
    "rpg elements": {
        "albw",
        "banjo_tooie",
        "cv_dos",
        "dark_souls_2",
        "lego_star_wars_tcs",
        "metroidfusion",
        "minecraft",
        "mlss",
        "mzm",
        "oribf",
        "sotn",
        "zelda2"
    },
    "rpg": {
        "albw",
        "banjo_tooie",
        "cv_dos",
        "dark_souls_2",
        "lego_star_wars_tcs",
        "metroidfusion",
        "minecraft",
        "mlss",
        "mzm",
        "oribf",
        "sotn",
        "zelda2"
    },
    "elements": {
        "albw",
        "banjo_tooie",
        "cv_dos",
        "dark_souls_2",
        "lego_star_wars_tcs",
        "metroidfusion",
        "minecraft",
        "mlss",
        "mzm",
        "oribf",
        "sotn",
        "zelda2"
    },
    "2.5d": {
        "albw",
        "dkc",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "heretic",
        "heretic_beta",
        "k64",
        "ttyd"
    },
    "living inventory": {
        "albw",
        "alttp",
        "alttpr",
        "mm_recomp",
        "oot",
        "ss",
        "tmc",
        "tww"
    },
    "living": {
        "albw",
        "alttp",
        "alttpr",
        "mm_recomp",
        "oot",
        "ss",
        "tmc",
        "tww"
    },
    "inventory": {
        "albw",
        "alttp",
        "alttpr",
        "mm_recomp",
        "oot",
        "ss",
        "tmc",
        "tww"
    },
    "darkness": {
        "albw",
        "alttp",
        "alttpr",
        "aquaria",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "earthbound",
        "ladx",
        "ladx_beta",
        "luigismansion",
        "metroidfusion",
        "minecraft",
        "mm3",
        "rogue_legacy",
        "sm",
        "sm_map_rando",
        "terraria",
        "tmc",
        "witness",
        "zelda2"
    },
    "potion": {
        "albw",
        "alttp",
        "alttpr",
        "cv_dos",
        "gl",
        "gstla",
        "kh1",
        "ladx",
        "minecraft",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "ss",
        "tloz_oos",
        "tloz_ph",
        "tmc",
        "zelda2"
    },
    "fairy": {
        "albw",
        "alttp",
        "alttpr",
        "dk64",
        "huniepop2",
        "k64",
        "ladx",
        "landstalker",
        "mm_recomp",
        "oot",
        "portal2",
        "rabi_ribi",
        "stardew_valley",
        "terraria",
        "tloz",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "tww",
        "zelda2"
    },
    "descendants of other characters": {
        "albw",
        "cv64",
        "cv_dos",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "jakanddaxter",
        "luigismansion",
        "mm_recomp",
        "oot",
        "rogue_legacy",
        "sly1",
        "sms",
        "sotn",
        "star_fox_64",
        "tloz_ooa",
        "tmc"
    },
    "descendants": {
        "albw",
        "cv64",
        "cv_dos",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "jakanddaxter",
        "luigismansion",
        "mm_recomp",
        "oot",
        "rogue_legacy",
        "sly1",
        "sms",
        "sotn",
        "star_fox_64",
        "tloz_ooa",
        "tmc"
    },
    "other": {
        "albw",
        "cv64",
        "cv_dos",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "jakanddaxter",
        "luigismansion",
        "mm_recomp",
        "oot",
        "rogue_legacy",
        "sly1",
        "sms",
        "sotn",
        "star_fox_64",
        "tloz_ooa",
        "tmc"
    },
    "characters": {
        "albw",
        "cv64",
        "cv_dos",
        "dark_souls_2",
        "dark_souls_3",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "jakanddaxter",
        "lego_star_wars_tcs",
        "luigismansion",
        "mm_recomp",
        "oot",
        "rogue_legacy",
        "sly1",
        "sms",
        "sotn",
        "star_fox_64",
        "stardew_valley",
        "terraria",
        "tloz_ooa",
        "tmc",
        "xenobladex"
    },
    "damsel in distress": {
        "albw",
        "alttp",
        "alttpr",
        "earthbound",
        "kh1",
        "metroidprime",
        "oot",
        "papermario",
        "sm",
        "sm_map_rando",
        "sms",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "waffles",
        "zelda2"
    },
    "damsel": {
        "albw",
        "alttp",
        "alttpr",
        "earthbound",
        "kh1",
        "metroidprime",
        "oot",
        "papermario",
        "sm",
        "sm_map_rando",
        "sms",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "waffles",
        "zelda2"
    },
    "distress": {
        "albw",
        "alttp",
        "alttpr",
        "earthbound",
        "kh1",
        "metroidprime",
        "oot",
        "papermario",
        "sm",
        "sm_map_rando",
        "sms",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "waffles",
        "zelda2"
    },
    "medieval": {
        "albw",
        "candybox2",
        "dark_souls_2",
        "dark_souls_3",
        "heretic",
        "heretic_beta",
        "quake",
        "rogue_legacy",
        "soe",
        "ss"
    },
    "fast traveling": {
        "albw",
        "alttp",
        "alttpr",
        "cv_dos",
        "hk",
        "oot",
        "poe",
        "pokemon_emerald",
        "tloz_ph",
        "tmc",
        "undertale",
        "undertale_beta"
    },
    "fast": {
        "albw",
        "alttp",
        "alttpr",
        "cv_dos",
        "hk",
        "oot",
        "poe",
        "pokemon_emerald",
        "tloz_ph",
        "tmc",
        "undertale",
        "undertale_beta"
    },
    "traveling": {
        "albw",
        "alttp",
        "alttpr",
        "cv_dos",
        "hk",
        "oot",
        "poe",
        "pokemon_emerald",
        "tloz_ph",
        "tmc",
        "undertale",
        "undertale_beta"
    },
    "bees": {
        "albw",
        "alttp",
        "alttpr",
        "dontstarvetogether",
        "ladx_beta",
        "minecraft",
        "raft",
        "terraria",
        "tloz_ph",
        "tloz_st"
    },
    "archery": {
        "albw",
        "alttp",
        "alttpr",
        "melee",
        "minecraft",
        "mm_recomp",
        "oot",
        "ss",
        "tww"
    },
    "context sensitive": {
        "albw",
        "alttp",
        "alttpr",
        "oot",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph"
    },
    "context": {
        "albw",
        "alttp",
        "alttpr",
        "oot",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph"
    },
    "sensitive": {
        "albw",
        "alttp",
        "alttpr",
        "oot",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph"
    },
    "coming of age": {
        "albw",
        "alttp",
        "alttpr",
        "ffta",
        "jakanddaxter",
        "oot",
        "oribf",
        "pokemon_crystal",
        "pokemon_emerald",
        "tloz_st",
        "tmc"
    },
    "coming": {
        "albw",
        "alttp",
        "alttpr",
        "ffta",
        "jakanddaxter",
        "oot",
        "oribf",
        "pokemon_crystal",
        "pokemon_emerald",
        "tloz_st",
        "tmc"
    },
    "age": {
        "albw",
        "alttp",
        "alttpr",
        "factorio_saws",
        "ffta",
        "gstla",
        "jakanddaxter",
        "oot",
        "oribf",
        "pokemon_crystal",
        "pokemon_emerald",
        "tloz_st",
        "tmc"
    },
    "upgradeable weapons": {
        "albw",
        "cv64",
        "dark_souls_2",
        "dk64",
        "metroidfusion",
        "metroidprime",
        "mm2",
        "mmx3",
        "mzm",
        "rac3",
        "rac_size_matters",
        "tmc",
        "ttyd"
    },
    "upgradeable": {
        "albw",
        "cv64",
        "dark_souls_2",
        "dk64",
        "metroidfusion",
        "metroidprime",
        "mm2",
        "mmx3",
        "mzm",
        "rac3",
        "rac_size_matters",
        "tmc",
        "ttyd"
    },
    "weapons": {
        "albw",
        "cv64",
        "dark_souls_2",
        "dk64",
        "metroidfusion",
        "metroidprime",
        "mm2",
        "mmx3",
        "mzm",
        "rac3",
        "rac_size_matters",
        "tmc",
        "ttyd"
    },
    "side quests": {
        "albw",
        "alttp",
        "alttpr",
        "dark_souls_2",
        "ladx",
        "ladx_beta",
        "oot",
        "pokemon_crystal",
        "pokemon_emerald",
        "sc2",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tmc",
        "ttyd",
        "xenobladex"
    },
    "side": {
        "albw",
        "alttp",
        "alttpr",
        "am2r",
        "animal_well",
        "aquaria",
        "aus",
        "blasphemous",
        "celeste",
        "cuphead",
        "cv_dos",
        "cvcotm",
        "dark_souls_2",
        "deltarune",
        "dkc",
        "dkc2",
        "dlcquest",
        "enderlilies",
        "faxanadu",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffvcd",
        "getting_over_it",
        "hk",
        "hylics2",
        "k64",
        "kdl3",
        "ladx",
        "ladx_beta",
        "lufia2ac",
        "madou",
        "marioland2",
        "megamix",
        "melee",
        "messenger",
        "metroidfusion",
        "mlss",
        "mm2",
        "mm3",
        "mmx3",
        "mmzero3",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "musedash",
        "mzm",
        "nine_sols",
        "noita",
        "oot",
        "ori_wotw",
        "oribf",
        "papermario",
        "peggle_deluxe",
        "peggle_nights",
        "phoa",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "rabi_ribi",
        "rogue_legacy",
        "ror1",
        "rotn",
        "saving_princess",
        "sc2",
        "silksong",
        "sm",
        "sm_map_rando",
        "smz3",
        "sotn",
        "spire",
        "terraria",
        "tetrisattack",
        "timespinner",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tmc",
        "ttyd",
        "ucg",
        "ufo50",
        "undertale",
        "undertale_beta",
        "v6",
        "waffles",
        "wargroove",
        "wargroove2",
        "wl",
        "wl4",
        "xenobladex",
        "yoshisisland",
        "zelda2",
        "zillion"
    },
    "quests": {
        "albw",
        "alttp",
        "alttpr",
        "dark_souls_2",
        "ladx",
        "ladx_beta",
        "metroidprime",
        "oot",
        "pokemon_crystal",
        "pokemon_emerald",
        "sc2",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tmc",
        "ttyd",
        "xenobladex",
        "zelda2"
    },
    "real-time combat": {
        "albw",
        "alttp",
        "alttpr",
        "cv64",
        "dark_souls_2",
        "dk64",
        "dkc",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "kh1",
        "ladx",
        "ladx_beta",
        "landstalker",
        "metroidprime",
        "minecraft",
        "oot",
        "quake",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "sms",
        "sotn",
        "spyro3",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "xenobladex",
        "zelda2"
    },
    "real-time": {
        "albw",
        "alttp",
        "alttpr",
        "cv64",
        "dark_souls_2",
        "dk64",
        "dkc",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "kh1",
        "ladx",
        "ladx_beta",
        "landstalker",
        "metroidprime",
        "minecraft",
        "oot",
        "quake",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "sms",
        "sotn",
        "spyro3",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "xenobladex",
        "zelda2"
    },
    "combat": {
        "albw",
        "alttp",
        "alttpr",
        "cv64",
        "dark_souls_2",
        "dk64",
        "dkc",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "kh1",
        "ladx",
        "ladx_beta",
        "landstalker",
        "metroidprime",
        "minecraft",
        "oot",
        "quake",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "sms",
        "sotn",
        "spyro3",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "xenobladex",
        "zelda2"
    },
    "mercenary": {
        "albw",
        "alttp",
        "alttpr",
        "dark_souls_2",
        "ffvcd",
        "metroidprime",
        "oot",
        "quake",
        "sc2",
        "sm",
        "sm_map_rando",
        "ss"
    },
    "disorientation zone": {
        "albw",
        "alttp",
        "alttpr",
        "ladx",
        "ladx_beta",
        "oot",
        "tloz_ooa",
        "tloz_oos",
        "tloz_st",
        "tmc"
    },
    "disorientation": {
        "albw",
        "alttp",
        "alttpr",
        "ladx",
        "ladx_beta",
        "oot",
        "tloz_ooa",
        "tloz_oos",
        "tloz_st",
        "tmc"
    },
    "zone": {
        "albw",
        "alttp",
        "alttpr",
        "ladx",
        "ladx_beta",
        "oot",
        "tloz_ooa",
        "tloz_oos",
        "tloz_st",
        "tmc"
    },
    "princess": {
        "albw",
        "alttp",
        "alttpr",
        "kh1",
        "ladx",
        "ladx_beta",
        "lego_star_wars_tcs",
        "mk64",
        "mlss",
        "oot",
        "papermario",
        "saving_princess",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "twilight_princess",
        "waffles"
    },
    "sword & sorcery": {
        "albw",
        "dark_souls_2",
        "dark_souls_3",
        "ffmq",
        "heretic",
        "heretic_beta",
        "kh1",
        "ladx",
        "ladx_beta",
        "mm_recomp",
        "oot",
        "spyro3",
        "ss",
        "terraria",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "tww"
    },
    "sword": {
        "albw",
        "dark_souls_2",
        "dark_souls_3",
        "ffmq",
        "heretic",
        "heretic_beta",
        "kh1",
        "ladx",
        "ladx_beta",
        "mm_recomp",
        "oot",
        "spyro3",
        "ss",
        "terraria",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "tww"
    },
    "sorcery": {
        "albw",
        "dark_souls_2",
        "dark_souls_3",
        "ffmq",
        "heretic",
        "heretic_beta",
        "kh1",
        "ladx",
        "ladx_beta",
        "mm_recomp",
        "oot",
        "spyro3",
        "ss",
        "terraria",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "tww"
    },
    "dimension travel": {
        "albw",
        "alttp",
        "alttpr",
        "doom_ii",
        "doom_ii_beta",
        "mm_recomp",
        "portal2"
    },
    "dimension": {
        "albw",
        "alttp",
        "alttpr",
        "doom_ii",
        "doom_ii_beta",
        "mm_recomp",
        "portal2"
    },
    "anthropomorphism": {
        "albw",
        "apeescape",
        "banjo_tooie",
        "bfbb",
        "cuphead",
        "cv64",
        "diddy_kong_racing",
        "dk64",
        "dkc",
        "dkc2",
        "hcniko",
        "jakanddaxter",
        "k64",
        "kh1",
        "mk64",
        "mlss",
        "papermario",
        "portal2",
        "rac3",
        "rac_size_matters",
        "shorthike",
        "sly1",
        "sms",
        "sonic_heroes",
        "spyro3",
        "star_fox_64",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "ttyd",
        "tunic",
        "undertale",
        "undertale_beta"
    },
    "sequel": {
        "albw",
        "alttp",
        "alttpr",
        "banjo_tooie",
        "civ_6",
        "cv_dos",
        "dark_souls_2",
        "dark_souls_3",
        "dkc2",
        "dontstarvetogether",
        "doom_ii",
        "doom_ii_beta",
        "dw1",
        "ffta",
        "gstla",
        "hylics2",
        "mk64",
        "mm2",
        "mm3",
        "mm_recomp",
        "mmx3",
        "oot",
        "portal2",
        "silksong",
        "smo",
        "sms",
        "ttyd",
        "wl4",
        "zelda2"
    },
    "polygonal 3d": {
        "albw",
        "apeescape",
        "cv64",
        "dk64",
        "duke3d",
        "dw1",
        "jakanddaxter",
        "k64",
        "kh1",
        "lego_star_wars_tcs",
        "luigismansion",
        "metroidprime",
        "minecraft",
        "mk64",
        "oot",
        "pokemon_snap",
        "quake",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sly1",
        "sms",
        "sotn",
        "spyro3",
        "ss",
        "star_fox_64",
        "tloz_ph",
        "tloz_st",
        "trackmania",
        "ttyd",
        "witness",
        "xenobladex"
    },
    "polygonal": {
        "albw",
        "apeescape",
        "cv64",
        "dk64",
        "duke3d",
        "dw1",
        "jakanddaxter",
        "k64",
        "kh1",
        "lego_star_wars_tcs",
        "luigismansion",
        "metroidprime",
        "minecraft",
        "mk64",
        "oot",
        "pokemon_snap",
        "quake",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sly1",
        "sms",
        "sotn",
        "spyro3",
        "ss",
        "star_fox_64",
        "tloz_ph",
        "tloz_st",
        "trackmania",
        "ttyd",
        "witness",
        "xenobladex"
    },
    "self-referential humor": {
        "albw",
        "deltarune",
        "dkc2",
        "duke3d",
        "earthbound",
        "metroidfusion",
        "mlss",
        "papermario",
        "ttyd",
        "wario_ware_inc"
    },
    "self-referential": {
        "albw",
        "deltarune",
        "dkc2",
        "duke3d",
        "earthbound",
        "metroidfusion",
        "mlss",
        "papermario",
        "ttyd",
        "wario_ware_inc"
    },
    "humor": {
        "albw",
        "deltarune",
        "dkc2",
        "duke3d",
        "earthbound",
        "metroidfusion",
        "mlss",
        "papermario",
        "ttyd",
        "wario_ware_inc"
    },
    "alttp": {
        "alttp"
    },
    "a link to the past": {
        "alttp"
    },
    "to": {
        "alttp",
        "alttpr",
        "smz3"
    },
    "past": {
        "alttp",
        "alttpr",
        "smz3"
    },
    "the legend of zelda: a link to the past": {
        "alttp",
        "alttpr"
    },
    "satellaview": {
        "alttp",
        "alttpr",
        "madou",
        "yoshisisland"
    },
    "super famicom": {
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "ffmq",
        "ffvcd",
        "kdl3",
        "lufia2ac",
        "madou",
        "mmx3",
        "sm",
        "sm_map_rando",
        "waffles",
        "yoshisisland"
    },
    "super": {
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "ff4fe",
        "ffmq",
        "ffvcd",
        "kdl3",
        "lufia2ac",
        "madou",
        "marioland2",
        "melee",
        "mmx3",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "smo",
        "sms",
        "smz3",
        "soe",
        "tetrisattack",
        "waffles",
        "wl",
        "yoshisisland"
    },
    "famicom": {
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "ffmq",
        "ffvcd",
        "kdl3",
        "lufia2ac",
        "madou",
        "mmx3",
        "sm",
        "sm_map_rando",
        "waffles",
        "yoshisisland"
    },
    "wii u": {
        "alttp",
        "alttpr",
        "cvcotm",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "ff1",
        "ffmq",
        "ffta",
        "gstla",
        "hk",
        "k64",
        "kdl3",
        "metroidfusion",
        "mk64",
        "mlss",
        "mm3",
        "mm_recomp",
        "mmx3",
        "mmzero3",
        "mzm",
        "oot",
        "papermario",
        "pmd_eos",
        "pokemon_snap",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "ss",
        "star_fox_64",
        "stardew_valley",
        "terraria",
        "tloz",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "waffles",
        "wario_ware_inc",
        "wl4",
        "xenobladex",
        "zelda2"
    },
    "wii": {
        "alttp",
        "alttpr",
        "cvcotm",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "faxanadu",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffta",
        "ffvcd",
        "gstla",
        "hk",
        "k64",
        "kdl3",
        "landstalker",
        "lego_star_wars_tcs",
        "metroidfusion",
        "mk64",
        "mlss",
        "mm3",
        "mm_recomp",
        "mmx3",
        "mmzero3",
        "mzm",
        "oot",
        "papermario",
        "pmd_eos",
        "pokemon_snap",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "ss",
        "star_fox_64",
        "stardew_valley",
        "terraria",
        "tloz",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "twilight_princess",
        "waffles",
        "wario_ware_inc",
        "wl4",
        "xenobladex",
        "zelda2"
    },
    "u": {
        "alttp",
        "alttpr",
        "cvcotm",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "ff1",
        "ffmq",
        "ffta",
        "gstla",
        "hk",
        "k64",
        "kdl3",
        "metroidfusion",
        "mk64",
        "mlss",
        "mm3",
        "mm_recomp",
        "mmx3",
        "mmzero3",
        "mzm",
        "oot",
        "papermario",
        "pmd_eos",
        "pokemon_snap",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "ss",
        "star_fox_64",
        "stardew_valley",
        "terraria",
        "tloz",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "waffles",
        "wario_ware_inc",
        "wl4",
        "xenobladex",
        "zelda2"
    },
    "super nintendo entertainment system": {
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "ff4fe",
        "ffmq",
        "kdl3",
        "lufia2ac",
        "mmx3",
        "sm",
        "sm_map_rando",
        "smz3",
        "soe",
        "tetrisattack",
        "waffles",
        "yoshisisland"
    },
    "entertainment": {
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "faxanadu",
        "ff1",
        "ff4fe",
        "ffmq",
        "kdl3",
        "lufia2ac",
        "mm3",
        "mmx3",
        "sm",
        "sm_map_rando",
        "smz3",
        "soe",
        "tetrisattack",
        "tloz",
        "waffles",
        "yoshisisland",
        "zelda2"
    },
    "new nintendo 3ds": {
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "mmx3",
        "sm",
        "sm_map_rando",
        "waffles"
    },
    "new": {
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "mmx3",
        "sm",
        "sm_map_rando",
        "waffles"
    },
    "pixel art": {
        "alttp",
        "alttpr",
        "animal_well",
        "blasphemous",
        "celeste",
        "crosscode",
        "deltarune",
        "hcniko",
        "ladx",
        "ladx_beta",
        "metroidfusion",
        "mm2",
        "mm3",
        "mzm",
        "rogue_legacy",
        "ror1",
        "sm",
        "sm_map_rando",
        "sotn",
        "stardew_valley",
        "terraria",
        "timespinner",
        "tloz_oos",
        "tmc",
        "tyrian",
        "undertale",
        "undertale_beta",
        "v6",
        "wargroove",
        "wargroove2",
        "wario_ware_inc",
        "wl4",
        "zelda2"
    },
    "pixel": {
        "alttp",
        "alttpr",
        "animal_well",
        "blasphemous",
        "celeste",
        "crosscode",
        "deltarune",
        "hcniko",
        "ladx",
        "ladx_beta",
        "metroidfusion",
        "mm2",
        "mm3",
        "mzm",
        "rogue_legacy",
        "ror1",
        "sm",
        "sm_map_rando",
        "sotn",
        "stardew_valley",
        "terraria",
        "timespinner",
        "tloz_oos",
        "tmc",
        "tyrian",
        "undertale",
        "undertale_beta",
        "v6",
        "wargroove",
        "wargroove2",
        "wario_ware_inc",
        "wl4",
        "zelda2"
    },
    "art": {
        "alttp",
        "alttpr",
        "animal_well",
        "blasphemous",
        "celeste",
        "crosscode",
        "deltarune",
        "hcniko",
        "ladx",
        "ladx_beta",
        "metroidfusion",
        "mm2",
        "mm3",
        "mzm",
        "rogue_legacy",
        "ror1",
        "sm",
        "sm_map_rando",
        "sotn",
        "stardew_valley",
        "terraria",
        "timespinner",
        "tloz_oos",
        "tmc",
        "tyrian",
        "undertale",
        "undertale_beta",
        "v6",
        "wargroove",
        "wargroove2",
        "wario_ware_inc",
        "wl4",
        "zelda2"
    },
    "saving the world": {
        "alttp",
        "alttpr",
        "dark_souls_2",
        "duke3d",
        "earthbound",
        "tloz_ph",
        "tmc",
        "zelda2"
    },
    "saving": {
        "alttp",
        "alttpr",
        "dark_souls_2",
        "duke3d",
        "earthbound",
        "saving_princess",
        "tloz_ph",
        "tmc",
        "zelda2"
    },
    "backtracking": {
        "alttp",
        "alttpr",
        "banjo_tooie",
        "cv64",
        "cv_dos",
        "cvcotm",
        "faxanadu",
        "ffta",
        "jakanddaxter",
        "kh1",
        "ladx",
        "ladx_beta",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "oot",
        "quake",
        "rac3",
        "rac_size_matters",
        "sotn",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "undertale",
        "undertale_beta",
        "witness"
    },
    "fetch quests": {
        "alttp",
        "alttpr",
        "ladx",
        "ladx_beta",
        "metroidprime",
        "tloz_oos",
        "tloz_ph",
        "tmc",
        "ttyd",
        "zelda2"
    },
    "fetch": {
        "alttp",
        "alttpr",
        "ladx",
        "ladx_beta",
        "metroidprime",
        "tloz_oos",
        "tloz_ph",
        "tmc",
        "ttyd",
        "zelda2"
    },
    "retroachievements": {
        "alttp",
        "alttpr",
        "banjo_tooie",
        "cv64",
        "diddy_kong_racing",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "ff4fe",
        "ffmq",
        "ffvcd",
        "k64",
        "kdl3",
        "lufia2ac",
        "melee",
        "metroidprime",
        "mk64",
        "mm_recomp",
        "mmx3",
        "oot",
        "papermario",
        "pmd_eos",
        "pokemon_snap",
        "quake",
        "sm64ex",
        "sm64hacks",
        "sms",
        "sonic_heroes",
        "srb2",
        "star_fox_64",
        "swr",
        "tetrisattack",
        "tloz",
        "tww",
        "waffles"
    },
    "campaign": {
        "alttp",
        "alttpr",
        "ladx",
        "ladx_beta",
        "oot",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "trackmania",
        "zelda2"
    },
    "liberation": {
        "alttp",
        "alttpr",
        "dkc2",
        "lego_star_wars_tcs",
        "sm",
        "sm_map_rando"
    },
    "monkey": {
        "alttp",
        "alttpr",
        "apeescape",
        "diddy_kong_racing",
        "dk64",
        "dkc",
        "dkc2",
        "ladx",
        "ladx_beta",
        "mk64"
    },
    "explosion": {
        "alttp",
        "alttpr",
        "cuphead",
        "cv64",
        "cv_dos",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ffmq",
        "ffta",
        "lego_star_wars_tcs",
        "metroidfusion",
        "metroidprime",
        "minecraft",
        "mk64",
        "mm2",
        "mm3",
        "mmx3",
        "mzm",
        "openrct2",
        "pokemon_snap",
        "quake",
        "rac3",
        "rac_size_matters",
        "rogue_legacy",
        "simpsonshitnrun",
        "sm",
        "sm_map_rando",
        "sms",
        "sonic_heroes",
        "sotn",
        "terraria",
        "tloz_ooa",
        "tloz_st",
        "tmc",
        "zelda2"
    },
    "nintendo power": {
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "sm",
        "sm_map_rando"
    },
    "power": {
        "alttp",
        "alttpr",
        "dkc",
        "dkc2",
        "earthbound",
        "sm",
        "sm_map_rando"
    },
    "world map": {
        "alttp",
        "alttpr",
        "aquaria",
        "cv_dos",
        "dkc",
        "dkc2",
        "jakanddaxter",
        "ladx",
        "metroidprime",
        "oot",
        "phoa",
        "pokemon_crystal",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "v6"
    },
    "map": {
        "alttp",
        "alttpr",
        "aquaria",
        "cv_dos",
        "dkc",
        "dkc2",
        "jakanddaxter",
        "ladx",
        "metroidprime",
        "oot",
        "phoa",
        "pokemon_crystal",
        "sm_map_rando",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "v6"
    },
    "hidden room": {
        "alttp",
        "alttpr",
        "dark_souls_2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "heretic",
        "heretic_beta",
        "metroidfusion",
        "ttyd"
    },
    "hidden": {
        "alttp",
        "alttpr",
        "dark_souls_2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "heretic",
        "heretic_beta",
        "metroidfusion",
        "ttyd"
    },
    "room": {
        "alttp",
        "alttpr",
        "dark_souls_2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "heretic",
        "heretic_beta",
        "metroidfusion",
        "ttyd"
    },
    "another world": {
        "alttp",
        "alttpr",
        "doom_ii",
        "doom_ii_beta",
        "ladx",
        "ladx_beta",
        "mm_recomp",
        "portal2"
    },
    "another": {
        "alttp",
        "alttpr",
        "doom_ii",
        "doom_ii_beta",
        "ladx",
        "ladx_beta",
        "mm_recomp",
        "portal2"
    },
    "shopping": {
        "alttp",
        "alttpr",
        "cuphead",
        "cv64",
        "cv_dos",
        "dw1",
        "ladx_beta",
        "lego_star_wars_tcs",
        "mlss",
        "pokemon_crystal",
        "pokemon_emerald",
        "sotn",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tmc",
        "yugiohddm"
    },
    "ghosts": {
        "alttp",
        "alttpr",
        "aus",
        "cuphead",
        "cv64",
        "cv_dos",
        "dkc2",
        "earthbound",
        "ffmq",
        "lego_star_wars_tcs",
        "luigismansion",
        "metroidprime",
        "mlss",
        "papermario",
        "rogue_legacy",
        "simpsonshitnrun",
        "sly1",
        "sms",
        "sotn",
        "tloz_ooa",
        "tmc",
        "ttyd",
        "v6",
        "wl4"
    },
    "falling object": {
        "alttp",
        "alttpr",
        "metroidfusion",
        "mk64",
        "mm3",
        "rac_size_matters",
        "tmc"
    },
    "falling": {
        "alttp",
        "alttpr",
        "cv64",
        "duke3d",
        "metroidfusion",
        "metroidprime",
        "minecraft",
        "mk64",
        "mm3",
        "oot",
        "rac_size_matters",
        "terraria",
        "tmc"
    },
    "object": {
        "alttp",
        "alttpr",
        "metroidfusion",
        "mk64",
        "mm3",
        "rac_size_matters",
        "tmc"
    },
    "poisoning": {
        "alttp",
        "alttpr",
        "cv64",
        "ladx_beta",
        "minecraft",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "tloz_oos",
        "tmc",
        "ttyd"
    },
    "shielded enemies": {
        "alttp",
        "alttpr",
        "hk",
        "rogue_legacy",
        "tloz_ooa",
        "tmc"
    },
    "shielded": {
        "alttp",
        "alttpr",
        "hk",
        "rogue_legacy",
        "tloz_ooa",
        "tmc"
    },
    "enemies": {
        "alttp",
        "alttpr",
        "hk",
        "kh1",
        "metroidfusion",
        "papermario",
        "rogue_legacy",
        "tloz_ooa",
        "tmc",
        "ttyd",
        "wl4"
    },
    "giant insects": {
        "alttp",
        "alttpr",
        "dk64",
        "dkc",
        "dkc2",
        "hk",
        "mlss",
        "pokemon_emerald",
        "sms",
        "soe"
    },
    "giant": {
        "alttp",
        "alttpr",
        "dk64",
        "dkc",
        "dkc2",
        "hk",
        "mlss",
        "pokemon_emerald",
        "sms",
        "soe"
    },
    "insects": {
        "alttp",
        "alttpr",
        "dk64",
        "dkc",
        "dkc2",
        "hk",
        "mlss",
        "pokemon_emerald",
        "sms",
        "soe"
    },
    "easter egg": {
        "alttp",
        "alttpr",
        "apeescape",
        "banjo_tooie",
        "cv_dos",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ladx",
        "metroidfusion",
        "openrct2",
        "papermario",
        "rogue_legacy",
        "ttyd"
    },
    "easter": {
        "alttp",
        "alttpr",
        "apeescape",
        "banjo_tooie",
        "cv_dos",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ladx",
        "metroidfusion",
        "openrct2",
        "papermario",
        "rogue_legacy",
        "ttyd"
    },
    "egg": {
        "alttp",
        "alttpr",
        "apeescape",
        "banjo_tooie",
        "cv_dos",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ladx",
        "metroidfusion",
        "openrct2",
        "papermario",
        "rogue_legacy",
        "ttyd"
    },
    "recurring boss": {
        "alttp",
        "alttpr",
        "banjo_tooie",
        "dk64",
        "dkc",
        "dkc2",
        "kh1",
        "metroidfusion",
        "mm3",
        "papermario",
        "pokemon_emerald",
        "residentevil3remake",
        "ttyd"
    },
    "recurring": {
        "alttp",
        "alttpr",
        "banjo_tooie",
        "dk64",
        "dkc",
        "dkc2",
        "kh1",
        "metroidfusion",
        "mm3",
        "papermario",
        "pokemon_emerald",
        "residentevil3remake",
        "ttyd"
    },
    "boss": {
        "alttp",
        "alttpr",
        "banjo_tooie",
        "cuphead",
        "dark_souls_2",
        "dk64",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "kh1",
        "metroidfusion",
        "metroidprime",
        "mm3",
        "mm_recomp",
        "oot",
        "papermario",
        "pokemon_emerald",
        "residentevil3remake",
        "rogue_legacy",
        "sms",
        "tloz_ph",
        "tmc",
        "ttyd"
    },
    "been here before": {
        "alttp",
        "alttpr",
        "ffta",
        "gstla",
        "oot",
        "pokemon_crystal",
        "simpsonshitnrun",
        "sms",
        "tloz_ph",
        "tmc"
    },
    "been": {
        "alttp",
        "alttpr",
        "ffta",
        "gstla",
        "oot",
        "pokemon_crystal",
        "simpsonshitnrun",
        "sms",
        "tloz_ph",
        "tmc"
    },
    "here": {
        "alttp",
        "alttpr",
        "ffta",
        "gstla",
        "hcniko",
        "oot",
        "pokemon_crystal",
        "simpsonshitnrun",
        "sms",
        "tloz_ph",
        "tmc"
    },
    "before": {
        "alttp",
        "alttpr",
        "ffta",
        "gstla",
        "oot",
        "pokemon_crystal",
        "simpsonshitnrun",
        "sms",
        "tloz_ph",
        "tmc"
    },
    "time paradox": {
        "alttp",
        "alttpr",
        "cv64",
        "jakanddaxter",
        "oot",
        "tloz_ooa"
    },
    "paradox": {
        "alttp",
        "alttpr",
        "cv64",
        "jakanddaxter",
        "oot",
        "tloz_ooa"
    },
    "grapple": {
        "alttp",
        "alttpr",
        "ladx_beta",
        "lego_star_wars_tcs",
        "metroidprime",
        "oot",
        "tloz_ph",
        "tmc"
    },
    "status effects": {
        "alttp",
        "alttpr",
        "cv_dos",
        "dark_souls_2",
        "earthbound",
        "ladx",
        "minecraft",
        "pokemon_crystal",
        "pokemon_emerald",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "zelda2"
    },
    "status": {
        "alttp",
        "alttpr",
        "cv_dos",
        "dark_souls_2",
        "earthbound",
        "ladx",
        "minecraft",
        "pokemon_crystal",
        "pokemon_emerald",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "zelda2"
    },
    "effects": {
        "alttp",
        "alttpr",
        "cv_dos",
        "dark_souls_2",
        "earthbound",
        "ladx",
        "minecraft",
        "pokemon_crystal",
        "pokemon_emerald",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "zelda2"
    },
    "damage over time": {
        "alttp",
        "alttpr",
        "ffta",
        "jakanddaxter",
        "ladx_beta",
        "oot",
        "pokemon_crystal",
        "pokemon_emerald",
        "rac3",
        "rac_size_matters",
        "tloz_oos",
        "tloz_ph",
        "tmc"
    },
    "damage": {
        "alttp",
        "alttpr",
        "cv64",
        "duke3d",
        "ffta",
        "jakanddaxter",
        "ladx_beta",
        "metroidprime",
        "minecraft",
        "oot",
        "pokemon_crystal",
        "pokemon_emerald",
        "rac3",
        "rac_size_matters",
        "terraria",
        "tloz_oos",
        "tloz_ph",
        "tmc"
    },
    "over": {
        "alttp",
        "alttpr",
        "ffta",
        "getting_over_it",
        "jakanddaxter",
        "ladx_beta",
        "oot",
        "pokemon_crystal",
        "pokemon_emerald",
        "rac3",
        "rac_size_matters",
        "tloz_oos",
        "tloz_ph",
        "tmc"
    },
    "conveyor belt": {
        "alttp",
        "alttpr",
        "cuphead",
        "duke3d",
        "mm2",
        "tloz_ooa"
    },
    "conveyor": {
        "alttp",
        "alttpr",
        "cuphead",
        "duke3d",
        "mm2",
        "tloz_ooa"
    },
    "belt": {
        "alttp",
        "alttpr",
        "cuphead",
        "duke3d",
        "mm2",
        "tloz_ooa"
    },
    "undead": {
        "alttp",
        "alttpr",
        "cv64",
        "cv_dos",
        "dark_souls_2",
        "dsr",
        "ffmq",
        "heretic",
        "heretic_beta",
        "ladx",
        "ladx_beta",
        "mlss",
        "oot",
        "papermario",
        "sotn",
        "terraria",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "ttyd"
    },
    "ice stage": {
        "alttp",
        "alttpr",
        "banjo_tooie",
        "cv64",
        "dkc",
        "dkc2",
        "jakanddaxter",
        "metroidfusion",
        "metroidprime",
        "mk64",
        "oot",
        "terraria",
        "tmc",
        "wl4"
    },
    "ice": {
        "alttp",
        "alttpr",
        "banjo_tooie",
        "cv64",
        "dkc",
        "dkc2",
        "jakanddaxter",
        "metroidfusion",
        "metroidprime",
        "mk64",
        "oot",
        "terraria",
        "tmc",
        "wl4"
    },
    "stage": {
        "alttp",
        "alttpr",
        "banjo_tooie",
        "cv64",
        "dkc",
        "dkc2",
        "jakanddaxter",
        "metroidfusion",
        "metroidprime",
        "mk64",
        "oot",
        "terraria",
        "tmc",
        "wl4"
    },
    "maze": {
        "alttp",
        "alttpr",
        "cv64",
        "doom_1993",
        "doom_1993_beta",
        "ladx",
        "ladx_beta",
        "mzm",
        "openrct2",
        "papermario",
        "tmc",
        "ttyd",
        "witness"
    },
    "walking through walls": {
        "alttp",
        "alttpr",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ladx",
        "oot",
        "tloz_ooa",
        "tloz_oos"
    },
    "walking": {
        "alttp",
        "alttpr",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ladx",
        "oot",
        "tloz_ooa",
        "tloz_oos"
    },
    "through": {
        "alttp",
        "alttpr",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ladx",
        "oot",
        "tloz_ooa",
        "tloz_oos"
    },
    "walls": {
        "alttp",
        "alttpr",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ladx",
        "oot",
        "tloz_ooa",
        "tloz_oos"
    },
    "monomyth": {
        "alttp",
        "alttpr",
        "ladx_beta",
        "mm2",
        "mm3",
        "ss",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "zelda2"
    },
    "multiple enemy boss fights": {
        "alttp",
        "alttpr",
        "cuphead",
        "dark_souls_2",
        "mm3",
        "tmc"
    },
    "multiple": {
        "alttp",
        "alttpr",
        "apeescape",
        "civ_6",
        "cuphead",
        "cv64",
        "cv_dos",
        "dark_souls_2",
        "dk64",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "earthbound",
        "k64",
        "kh1",
        "lego_star_wars_tcs",
        "metroidprime",
        "mlss",
        "mm3",
        "mmx3",
        "mzm",
        "rogue_legacy",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "star_fox_64",
        "tloz_oos",
        "tloz_st",
        "tmc",
        "undertale",
        "undertale_beta",
        "witness",
        "wl4"
    },
    "enemy": {
        "alttp",
        "alttpr",
        "cuphead",
        "dark_souls_2",
        "dkc",
        "dkc2",
        "mm3",
        "oot",
        "rogue_legacy",
        "tmc",
        "ttyd"
    },
    "fights": {
        "alttp",
        "alttpr",
        "cuphead",
        "dark_souls_2",
        "mm3",
        "tmc"
    },
    "villain": {
        "alttp",
        "alttpr",
        "banjo_tooie",
        "cv_dos",
        "cvcotm",
        "kh1",
        "lego_star_wars_tcs",
        "metroidfusion",
        "mm2",
        "mm3",
        "oot",
        "papermario",
        "sotn",
        "star_fox_64",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "ttyd",
        "zelda2"
    },
    "silent protagonist": {
        "alttp",
        "alttpr",
        "blasphemous",
        "dkc",
        "dkc2",
        "doom_1993",
        "doom_1993_beta",
        "gstla",
        "hk",
        "jakanddaxter",
        "k64",
        "ladx",
        "ladx_beta",
        "mlss",
        "oot",
        "papermario",
        "pokemon_emerald",
        "pokemon_snap",
        "quake",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "ultrakill",
        "zelda2"
    },
    "silent": {
        "alttp",
        "alttpr",
        "blasphemous",
        "dkc",
        "dkc2",
        "doom_1993",
        "doom_1993_beta",
        "gstla",
        "hk",
        "jakanddaxter",
        "k64",
        "ladx",
        "ladx_beta",
        "mlss",
        "oot",
        "papermario",
        "pokemon_emerald",
        "pokemon_snap",
        "quake",
        "ss",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st",
        "tmc",
        "ttyd",
        "ultrakill",
        "zelda2"
    },
    "merchants": {
        "alttp",
        "alttpr",
        "candybox2",
        "cv_dos",
        "faxanadu",
        "hk",
        "terraria",
        "timespinner",
        "yugiohddm"
    },
    "death": {
        "alttp",
        "alttpr",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dark_souls_2",
        "dark_souls_3",
        "dk64",
        "dkc",
        "doom_ii",
        "doom_ii_beta",
        "ffta",
        "gl",
        "gstla",
        "heretic",
        "heretic_beta",
        "kh1",
        "ladx",
        "ladx_beta",
        "luigismansion",
        "metroidfusion",
        "metroidprime",
        "minecraft",
        "mm2",
        "mm3",
        "mmx3",
        "mzm",
        "oot",
        "openrct2",
        "papermario",
        "quake",
        "rac_size_matters",
        "rogue_legacy",
        "sly1",
        "sms",
        "sotn",
        "star_fox_64",
        "terraria",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tmc",
        "ttyd",
        "v6",
        "zelda2"
    },
    "teleportation": {
        "alttp",
        "alttpr",
        "cv64",
        "cv_dos",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "earthbound",
        "jakanddaxter",
        "pokemon_crystal",
        "pokemon_emerald",
        "rac3",
        "rac_size_matters",
        "rogue_legacy",
        "terraria",
        "tloz_oos",
        "tmc",
        "v6"
    },
    "secret area": {
        "alttp",
        "alttpr",
        "cv_dos",
        "diddy_kong_racing",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "hcniko",
        "heretic",
        "heretic_beta",
        "metroidfusion",
        "rogue_legacy",
        "sm",
        "sm_map_rando",
        "sotn",
        "star_fox_64",
        "tloz_oos",
        "tmc",
        "ttyd",
        "tunic",
        "witness",
        "zelda2"
    },
    "secret": {
        "alttp",
        "alttpr",
        "cv_dos",
        "diddy_kong_racing",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "hcniko",
        "heretic",
        "heretic_beta",
        "metroidfusion",
        "rogue_legacy",
        "sm",
        "sm_map_rando",
        "soe",
        "sotn",
        "star_fox_64",
        "tloz_oos",
        "tmc",
        "ttyd",
        "tunic",
        "witness",
        "zelda2"
    },
    "area": {
        "alttp",
        "alttpr",
        "cv_dos",
        "diddy_kong_racing",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "hcniko",
        "heretic",
        "heretic_beta",
        "metroidfusion",
        "rogue_legacy",
        "sm",
        "sm_map_rando",
        "sotn",
        "star_fox_64",
        "tloz_oos",
        "tmc",
        "ttyd",
        "tunic",
        "witness",
        "zelda2"
    },
    "sleeping": {
        "alttp",
        "alttpr",
        "gstla",
        "minecraft",
        "papermario",
        "pokemon_crystal",
        "sms",
        "tmc",
        "ttyd"
    },
    "kidnapping": {
        "alttp",
        "alttpr",
        "earthbound",
        "ladx_beta",
        "openrct2",
        "sms",
        "ttyd",
        "yoshisisland"
    },
    "human": {
        "alttp",
        "alttpr",
        "apeescape",
        "cv64",
        "dark_souls_2",
        "dark_souls_3",
        "doom_ii",
        "doom_ii_beta",
        "gstla",
        "ladx",
        "ladx_beta",
        "metroidfusion",
        "papermario",
        "quake",
        "sc2",
        "simpsonshitnrun",
        "sms",
        "sotn",
        "ss",
        "terraria",
        "tloz_ph",
        "tloz_st",
        "ttyd",
        "zelda2"
    },
    "mascot": {
        "alttp",
        "alttpr",
        "duke3d",
        "jakanddaxter",
        "k64",
        "kdl3",
        "ladx",
        "ladx_beta",
        "melee",
        "mm2",
        "mm3",
        "papermario",
        "rac3",
        "rac_size_matters",
        "sly1",
        "spyro3",
        "tloz_oos",
        "tloz_ph",
        "tmc",
        "ttyd"
    },
    "alttpr": {
        "alttpr"
    },
    "am2r": {
        "am2r"
    },
    "am2r: return of samus": {
        "am2r"
    },
    "return": {
        "am2r"
    },
    "samus": {
        "am2r"
    },
    "side view": {
        "am2r",
        "animal_well",
        "aquaria",
        "aus",
        "blasphemous",
        "celeste",
        "cuphead",
        "cv_dos",
        "cvcotm",
        "deltarune",
        "dkc",
        "dkc2",
        "dlcquest",
        "enderlilies",
        "faxanadu",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffvcd",
        "getting_over_it",
        "hk",
        "hylics2",
        "k64",
        "kdl3",
        "ladx",
        "ladx_beta",
        "lufia2ac",
        "madou",
        "marioland2",
        "megamix",
        "melee",
        "messenger",
        "metroidfusion",
        "mlss",
        "mm2",
        "mm3",
        "mmx3",
        "mmzero3",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "musedash",
        "mzm",
        "nine_sols",
        "noita",
        "ori_wotw",
        "oribf",
        "papermario",
        "peggle_deluxe",
        "peggle_nights",
        "phoa",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "rabi_ribi",
        "rogue_legacy",
        "ror1",
        "rotn",
        "saving_princess",
        "silksong",
        "sm",
        "sm_map_rando",
        "smz3",
        "sotn",
        "spire",
        "terraria",
        "tetrisattack",
        "timespinner",
        "ucg",
        "ufo50",
        "undertale",
        "undertale_beta",
        "v6",
        "waffles",
        "wargroove",
        "wargroove2",
        "wl",
        "wl4",
        "yoshisisland",
        "zelda2",
        "zillion"
    },
    "science fiction": {
        "am2r",
        "bomb_rush_cyberfunk",
        "brotato",
        "crosscode",
        "ctjot",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "earthbound",
        "factorio",
        "factorio_saws",
        "into_the_breach",
        "jakanddaxter",
        "lego_star_wars_tcs",
        "lethal_company",
        "metroidfusion",
        "metroidprime",
        "mm2",
        "mm3",
        "mmbn3",
        "mmx3",
        "mmzero3",
        "mzm",
        "nine_sols",
        "outer_wilds",
        "pinball_fx3",
        "pokemon_frlg",
        "portal2",
        "quake",
        "rac2",
        "rac3",
        "rac_size_matters",
        "rimworld",
        "ror1",
        "ror2",
        "satisfactory",
        "saving_princess",
        "sc2",
        "slime_rancher",
        "sm",
        "sm_map_rando",
        "soe",
        "star_fox_64",
        "subnautica",
        "swr",
        "terraria",
        "ttyd",
        "tyrian",
        "ultrakill",
        "v6",
        "witness",
        "xenobladex",
        "zillion"
    },
    "science": {
        "am2r",
        "bomb_rush_cyberfunk",
        "brotato",
        "crosscode",
        "ctjot",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "earthbound",
        "factorio",
        "factorio_saws",
        "into_the_breach",
        "jakanddaxter",
        "lego_star_wars_tcs",
        "lethal_company",
        "metroidfusion",
        "metroidprime",
        "mm2",
        "mm3",
        "mmbn3",
        "mmx3",
        "mmzero3",
        "mzm",
        "nine_sols",
        "outer_wilds",
        "pinball_fx3",
        "pokemon_frlg",
        "portal2",
        "quake",
        "rac2",
        "rac3",
        "rac_size_matters",
        "rimworld",
        "ror1",
        "ror2",
        "satisfactory",
        "saving_princess",
        "sc2",
        "slime_rancher",
        "sm",
        "sm_map_rando",
        "soe",
        "star_fox_64",
        "subnautica",
        "swr",
        "terraria",
        "ttyd",
        "tyrian",
        "ultrakill",
        "v6",
        "witness",
        "xenobladex",
        "zillion"
    },
    "fiction": {
        "am2r",
        "bomb_rush_cyberfunk",
        "brotato",
        "crosscode",
        "ctjot",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "earthbound",
        "factorio",
        "factorio_saws",
        "into_the_breach",
        "jakanddaxter",
        "lego_star_wars_tcs",
        "lethal_company",
        "metroidfusion",
        "metroidprime",
        "mm2",
        "mm3",
        "mmbn3",
        "mmx3",
        "mmzero3",
        "mzm",
        "nine_sols",
        "outer_wilds",
        "pinball_fx3",
        "pokemon_frlg",
        "portal2",
        "quake",
        "rac2",
        "rac3",
        "rac_size_matters",
        "rimworld",
        "ror1",
        "ror2",
        "satisfactory",
        "saving_princess",
        "sc2",
        "slime_rancher",
        "sm",
        "sm_map_rando",
        "soe",
        "star_fox_64",
        "subnautica",
        "swr",
        "terraria",
        "ttyd",
        "tyrian",
        "ultrakill",
        "v6",
        "witness",
        "xenobladex",
        "zillion"
    },
    "exploration": {
        "am2r",
        "animal_well",
        "aquaria",
        "celeste",
        "cv64",
        "dlcquest",
        "dredge",
        "hcniko",
        "hylics2",
        "jakanddaxter",
        "lethal_company",
        "lingo",
        "metroidfusion",
        "metroidprime",
        "outer_wilds",
        "pokemon_crystal",
        "pokemon_emerald",
        "rabi_ribi",
        "rac3",
        "rac_size_matters",
        "rogue_legacy",
        "shorthike",
        "silksong",
        "slime_rancher",
        "sm",
        "sm_map_rando",
        "subnautica",
        "terraria",
        "tloz_ph",
        "tunic",
        "v6",
        "witness"
    },
    "side-scrolling": {
        "am2r",
        "blasphemous",
        "celeste",
        "cuphead",
        "cv_dos",
        "dkc",
        "dkc2",
        "hylics2",
        "k64",
        "kdl3",
        "metroidfusion",
        "mm2",
        "mm3",
        "mmx3",
        "musedash",
        "mzm",
        "phoa",
        "rogue_legacy",
        "silksong",
        "sm",
        "sm_map_rando",
        "sotn",
        "yoshisisland",
        "zelda2"
    },
    "metroidvania": {
        "am2r",
        "animal_well",
        "aquaria",
        "aus",
        "blasphemous",
        "crystal_project",
        "cv_dos",
        "cvcotm",
        "dark_souls_2",
        "enderlilies",
        "faxanadu",
        "frogmonster",
        "hk",
        "messenger",
        "metroidfusion",
        "metroidprime",
        "momodoramoonlitfarewell",
        "monster_sanctuary",
        "mzm",
        "nine_sols",
        "oribf",
        "phoa",
        "pseudoregalia",
        "rabi_ribi",
        "rogue_legacy",
        "saving_princess",
        "silksong",
        "sm",
        "sm_map_rando",
        "sotn",
        "timespinner",
        "v6",
        "zelda2",
        "zillion"
    },
    "animal_well": {
        "animal_well"
    },
    "animal well": {
        "animal_well"
    },
    "animal": {
        "animal_well"
    },
    "well": {
        "animal_well"
    },
    "survival": {
        "animal_well",
        "brotato",
        "cccharles",
        "dontstarvetogether",
        "factorio",
        "factorio_saws",
        "minecraft",
        "raft",
        "residentevil2remake",
        "residentevil3remake",
        "rimworld",
        "ror1",
        "ror2",
        "subnautica",
        "terraria",
        "vampire_survivors",
        "yugioh06"
    },
    "mystery": {
        "animal_well",
        "crystal_project",
        "deltarune",
        "dredge",
        "inscryption_beta",
        "outer_wilds",
        "pmd_eos",
        "witness"
    },
    "horror": {
        "animal_well",
        "blasphemous",
        "cccharles",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dontstarvetogether",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "dredge",
        "fnafb1",
        "getting_over_it",
        "inscryption_beta",
        "lethal_company",
        "luigismansion",
        "lunacid",
        "mm_recomp",
        "poe",
        "quake",
        "residentevil2remake",
        "residentevil3remake",
        "shivers",
        "sotn",
        "terraria",
        "undertale",
        "undertale_beta"
    },
    "atmospheric": {
        "animal_well",
        "celeste",
        "crystal_project",
        "dontstarvetogether",
        "frogmonster",
        "hk",
        "hylics2",
        "powerwashsimulator",
        "shorthike",
        "silksong",
        "tunic"
    },
    "controller support": {
        "animal_well",
        "deltarune",
        "hcniko",
        "hk",
        "shorthike",
        "silksong",
        "stardew_valley",
        "trackmania",
        "tunic",
        "v6"
    },
    "controller": {
        "animal_well",
        "deltarune",
        "hcniko",
        "hk",
        "shorthike",
        "silksong",
        "stardew_valley",
        "trackmania",
        "tunic",
        "v6"
    },
    "support": {
        "animal_well",
        "cv64",
        "cv_dos",
        "deltarune",
        "ffta",
        "fm",
        "gstla",
        "hcniko",
        "hk",
        "kh1",
        "shorthike",
        "silksong",
        "stardew_valley",
        "trackmania",
        "tunic",
        "v6"
    },
    "retro": {
        "animal_well",
        "blasphemous",
        "celeste",
        "cuphead",
        "dlcquest",
        "hylics2",
        "messenger",
        "minecraft",
        "smo",
        "stardew_valley",
        "terraria",
        "timespinner",
        "ufo50",
        "undertale",
        "undertale_beta",
        "v6"
    },
    "2d": {
        "animal_well",
        "blasphemous",
        "celeste",
        "cuphead",
        "deltarune",
        "dontstarvetogether",
        "earthbound",
        "ffvcd",
        "hk",
        "messenger",
        "musedash",
        "nine_sols",
        "rabi_ribi",
        "silksong",
        "sm",
        "sm_map_rando",
        "sotn",
        "stardew_valley",
        "terraria",
        "undertale",
        "undertale_beta",
        "v6",
        "zelda2"
    },
    "relaxing": {
        "animal_well",
        "hcniko",
        "powerwashsimulator",
        "refunct",
        "shorthike",
        "sims4",
        "stardew_valley"
    },
    "apeescape": {
        "apeescape"
    },
    "ape escape": {
        "apeescape"
    },
    "ape": {
        "apeescape"
    },
    "escape": {
        "apeescape"
    },
    "playstation portable": {
        "apeescape",
        "rac_size_matters",
        "sotn",
        "spyro3"
    },
    "portable": {
        "apeescape",
        "rac_size_matters",
        "sotn",
        "spyro3"
    },
    "playstation 3": {
        "apeescape",
        "dark_souls_2",
        "lego_star_wars_tcs",
        "portal2",
        "rogue_legacy",
        "sadx",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "terraria"
    },
    "3": {
        "apeescape",
        "dark_souls_2",
        "kdl3",
        "lego_star_wars_tcs",
        "mm3",
        "mmbn3",
        "mmzero3",
        "portal2",
        "rac3",
        "residentevil3remake",
        "rogue_legacy",
        "sadx",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "terraria",
        "wl"
    },
    "moving platforms": {
        "apeescape",
        "bfbb",
        "blasphemous",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dk64",
        "dkc",
        "jakanddaxter",
        "k64",
        "ladx",
        "ladx_beta",
        "metroidprime",
        "mm2",
        "mm3",
        "mmx3",
        "papermario",
        "quake",
        "rac3",
        "rac_size_matters",
        "sly1",
        "sm64ex",
        "sm64hacks",
        "sms",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "tloz_ph",
        "tmc",
        "ttyd",
        "v6",
        "wl4"
    },
    "moving": {
        "apeescape",
        "bfbb",
        "blasphemous",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dk64",
        "dkc",
        "jakanddaxter",
        "k64",
        "ladx",
        "ladx_beta",
        "metroidprime",
        "mm2",
        "mm3",
        "mmx3",
        "papermario",
        "quake",
        "rac3",
        "rac_size_matters",
        "sly1",
        "sm64ex",
        "sm64hacks",
        "sms",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "tloz_ph",
        "tmc",
        "ttyd",
        "v6",
        "wl4"
    },
    "platforms": {
        "apeescape",
        "bfbb",
        "blasphemous",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dk64",
        "dkc",
        "doom_ii",
        "doom_ii_beta",
        "jakanddaxter",
        "k64",
        "ladx",
        "ladx_beta",
        "metroidprime",
        "mm2",
        "mm3",
        "mmx3",
        "oribf",
        "papermario",
        "quake",
        "rac3",
        "rac_size_matters",
        "sly1",
        "sm",
        "sm64ex",
        "sm64hacks",
        "sm_map_rando",
        "sms",
        "sonic_heroes",
        "sotn",
        "spyro3",
        "tloz_ph",
        "tmc",
        "ttyd",
        "v6",
        "wl4",
        "zelda2"
    },
    "dinosaurs": {
        "apeescape",
        "banjo_tooie",
        "earthbound",
        "smo",
        "sms",
        "ttyd",
        "waffles",
        "yoshisisland"
    },
    "amnesia": {
        "apeescape",
        "aquaria",
        "ladx_beta",
        "sonic_heroes",
        "tloz_ph",
        "witness",
        "xenobladex"
    },
    "multiple endings": {
        "apeescape",
        "civ_6",
        "cuphead",
        "cv64",
        "cv_dos",
        "dk64",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "k64",
        "kh1",
        "metroidprime",
        "mmx3",
        "mzm",
        "sotn",
        "star_fox_64",
        "tloz_oos",
        "tloz_st",
        "undertale",
        "undertale_beta",
        "witness",
        "wl4"
    },
    "endings": {
        "apeescape",
        "civ_6",
        "cuphead",
        "cv64",
        "cv_dos",
        "dk64",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "k64",
        "kh1",
        "metroidprime",
        "mmx3",
        "mzm",
        "sotn",
        "star_fox_64",
        "tloz_oos",
        "tloz_st",
        "undertale",
        "undertale_beta",
        "witness",
        "wl4"
    },
    "time trials": {
        "apeescape",
        "diddy_kong_racing",
        "mk64",
        "sly1",
        "spyro3",
        "trackmania",
        "v6"
    },
    "trials": {
        "apeescape",
        "diddy_kong_racing",
        "isles_of_trials",
        "mk64",
        "sly1",
        "spyro3",
        "trackmania",
        "v6"
    },
    "anime": {
        "apeescape",
        "dw1",
        "fm",
        "gstla",
        "huniepop",
        "huniepop2",
        "musedash",
        "osu",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_snap",
        "rabi_ribi",
        "wl4",
        "yugiohddm",
        "zillion"
    },
    "voice acting": {
        "apeescape",
        "bfbb",
        "civ_6",
        "cuphead",
        "cv64",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "dw1",
        "huniepop2",
        "jakanddaxter",
        "kh1",
        "pinball_fx3",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sly1",
        "sms",
        "sonic_heroes",
        "star_fox_64",
        "witness",
        "xenobladex"
    },
    "voice": {
        "apeescape",
        "bfbb",
        "civ_6",
        "cuphead",
        "cv64",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "dw1",
        "huniepop2",
        "jakanddaxter",
        "kh1",
        "pinball_fx3",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sly1",
        "sms",
        "sonic_heroes",
        "star_fox_64",
        "witness",
        "xenobladex"
    },
    "acting": {
        "apeescape",
        "bfbb",
        "civ_6",
        "cuphead",
        "cv64",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "dw1",
        "huniepop2",
        "jakanddaxter",
        "kh1",
        "pinball_fx3",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sly1",
        "sms",
        "sonic_heroes",
        "star_fox_64",
        "witness",
        "xenobladex"
    },
    "collecting": {
        "apeescape",
        "banjo_tooie",
        "cv_dos",
        "mzm",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "zelda2"
    },
    "apgo": {
        "apgo"
    },
    "archipela-go!": {
        "apgo"
    },
    "archipela-go": {
        "apgo"
    },
    "apquest": {
        "apquest"
    },
    "aquaria": {
        "aquaria"
    },
    "drama": {
        "aquaria",
        "deltarune",
        "earthbound",
        "hades",
        "kh3",
        "undertale",
        "undertale_beta"
    },
    "android": {
        "aquaria",
        "balatro",
        "blasphemous",
        "brotato",
        "cat_quest",
        "dontstarvetogether",
        "dredge",
        "getting_over_it",
        "into_the_breach",
        "lego_star_wars_tcs",
        "musedash",
        "osrs",
        "osu",
        "saving_princess",
        "shapez",
        "stardew_valley",
        "subnautica",
        "terraria",
        "v6",
        "vampire_survivors"
    },
    "ios": {
        "aquaria",
        "balatro",
        "blasphemous",
        "brotato",
        "cat_quest",
        "dontstarvetogether",
        "dredge",
        "getting_over_it",
        "hades",
        "hitman_woa",
        "into_the_breach",
        "lego_star_wars_tcs",
        "musedash",
        "osrs",
        "osu",
        "powerwashsimulator",
        "residentevil2remake",
        "residentevil3remake",
        "shapez",
        "stardew_valley",
        "subnautica",
        "terraria",
        "v6",
        "vampire_survivors",
        "witness"
    },
    "linux": {
        "aquaria",
        "blasphemous",
        "bumpstik",
        "cat_quest",
        "celeste",
        "chainedechoes",
        "crosscode",
        "crystal_project",
        "dontstarvetogether",
        "doom_1993",
        "doom_1993_beta",
        "factorio",
        "factorio_saws",
        "funi_raccoon",
        "getting_over_it",
        "hk",
        "huniepop",
        "inscryption_beta",
        "into_the_breach",
        "landstalker",
        "minecraft",
        "monster_sanctuary",
        "openrct2",
        "osu",
        "overcooked2",
        "portal2",
        "quake",
        "refunct",
        "rimworld",
        "rogue_legacy",
        "ror1",
        "shapez",
        "shorthike",
        "silksong",
        "slime_rancher",
        "spire",
        "stardew_valley",
        "terraria",
        "timespinner",
        "ucg",
        "undertale",
        "undertale_beta",
        "v6",
        "vampire_survivors"
    },
    "alternate costumes": {
        "aquaria",
        "cv64",
        "kh1",
        "lego_star_wars_tcs",
        "metroidfusion",
        "portal2",
        "residentevil3remake",
        "simpsonshitnrun",
        "smo",
        "sms",
        "ttyd"
    },
    "alternate": {
        "aquaria",
        "cv64",
        "kh1",
        "lego_star_wars_tcs",
        "metroidfusion",
        "portal2",
        "residentevil3remake",
        "simpsonshitnrun",
        "smo",
        "sms",
        "ttyd"
    },
    "costumes": {
        "aquaria",
        "cv64",
        "kh1",
        "lego_star_wars_tcs",
        "metroidfusion",
        "portal2",
        "residentevil3remake",
        "simpsonshitnrun",
        "smo",
        "sms",
        "ttyd"
    },
    "shape-shifting": {
        "aquaria",
        "banjo_tooie",
        "k64",
        "kdl3",
        "metroidprime",
        "mm_recomp",
        "sotn"
    },
    "plot twist": {
        "aquaria",
        "cv64",
        "kh1",
        "metroidfusion",
        "oot",
        "undertale",
        "undertale_beta"
    },
    "plot": {
        "aquaria",
        "cv64",
        "kh1",
        "metroidfusion",
        "oot",
        "undertale",
        "undertale_beta"
    },
    "twist": {
        "aquaria",
        "cv64",
        "kh1",
        "metroidfusion",
        "oot",
        "undertale",
        "undertale_beta"
    },
    "underwater gameplay": {
        "aquaria",
        "banjo_tooie",
        "dkc",
        "dkc2",
        "duke3d",
        "kh1",
        "metroidfusion",
        "metroidprime",
        "mm2",
        "mm3",
        "mmx3",
        "oot",
        "quake",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "subnautica",
        "terraria",
        "trackmania"
    },
    "underwater": {
        "aquaria",
        "banjo_tooie",
        "dkc",
        "dkc2",
        "duke3d",
        "kh1",
        "metroidfusion",
        "metroidprime",
        "mm2",
        "mm3",
        "mmx3",
        "oot",
        "quake",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "subnautica",
        "terraria",
        "trackmania"
    },
    "gameplay": {
        "aquaria",
        "banjo_tooie",
        "dkc",
        "dkc2",
        "duke3d",
        "kh1",
        "metroidfusion",
        "metroidprime",
        "mm2",
        "mm3",
        "mmx3",
        "oot",
        "portal2",
        "quake",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "subnautica",
        "terraria",
        "trackmania",
        "ttyd"
    },
    "archipelaballs": {
        "archipelaballs"
    },
    "archipidle": {
        "archipidle"
    },
    "aus": {
        "aus"
    },
    "an untitled story": {
        "aus"
    },
    "an": {
        "aus"
    },
    "untitled": {
        "aus"
    },
    "story": {
        "aus",
        "celeste",
        "dredge",
        "getting_over_it",
        "hades",
        "hylics2",
        "powerwashsimulator",
        "undertale",
        "undertale_beta"
    },
    "balatro": {
        "balatro"
    },
    "card & board game": {
        "balatro",
        "fm",
        "inscryption_beta",
        "spire",
        "yugioh06",
        "yugiohddm"
    },
    "card": {
        "balatro",
        "fm",
        "inscryption_beta",
        "spire",
        "yugioh06",
        "yugiohddm"
    },
    "board": {
        "balatro",
        "fm",
        "inscryption_beta",
        "spire",
        "yugioh06",
        "yugiohddm"
    },
    "game": {
        "balatro",
        "cvcotm",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "earthbound",
        "ffta",
        "fm",
        "funi_raccoon",
        "gstla",
        "hcniko",
        "inscryption_beta",
        "ladx",
        "ladx_beta",
        "marioland2",
        "metroidfusion",
        "mlss",
        "mm2",
        "mmbn3",
        "mmzero3",
        "mzm",
        "oot",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "rogue_legacy",
        "spire",
        "spyro3",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "wario_ware_inc",
        "witness",
        "wl",
        "wl4",
        "yugioh06",
        "yugiohddm"
    },
    "nintendo switch 2": {
        "balatro",
        "brotato",
        "deltarune",
        "factorio",
        "factorio_saws",
        "hk",
        "kh3",
        "overcooked2",
        "silksong",
        "smo",
        "stardew_valley",
        "subnautica",
        "tunic"
    },
    "2": {
        "balatro",
        "bfbb",
        "brotato",
        "candybox2",
        "deltarune",
        "dkc2",
        "dw1",
        "factorio",
        "factorio_saws",
        "hk",
        "huniepop2",
        "hylics2",
        "jakanddaxter",
        "kh1",
        "kh2",
        "kh3",
        "kindergarten_2",
        "marioland2",
        "mm2",
        "overcooked2",
        "portal2",
        "rac2",
        "rac3",
        "rac_size_matters",
        "residentevil2remake",
        "ror2",
        "sc2",
        "silksong",
        "simpsonshitnrun",
        "sly1",
        "smo",
        "sonic_heroes",
        "srb2",
        "stardew_valley",
        "subnautica",
        "tunic",
        "wargroove2",
        "yoshisisland"
    },
    "roguelike": {
        "balatro",
        "hades",
        "into_the_breach",
        "pmd_eos",
        "rogue_legacy",
        "ror1",
        "spire"
    },
    "banjo_tooie": {
        "banjo_tooie"
    },
    "banjo-tooie": {
        "banjo_tooie"
    },
    "quiz/trivia": {
        "banjo_tooie"
    },
    "comedy": {
        "banjo_tooie",
        "bfbb",
        "candybox2",
        "cuphead",
        "deltarune",
        "diddy_kong_racing",
        "dk64",
        "dkc2",
        "dlcquest",
        "doronko_wanko",
        "duke3d",
        "dw1",
        "fnafb1",
        "funi_raccoon",
        "getting_over_it",
        "grinch",
        "hcniko",
        "huniepop",
        "jakanddaxter",
        "kh1",
        "lego_star_wars_tcs",
        "lethal_company",
        "luigismansion",
        "messenger",
        "mlss",
        "musedash",
        "overcooked2",
        "papermario",
        "placidplasticducksim",
        "portal2",
        "rac2",
        "rac3",
        "rac_size_matters",
        "rogue_legacy",
        "rotn",
        "simpsonshitnrun",
        "sims4",
        "sly1",
        "spyro3",
        "toontown",
        "ttyd",
        "ucg",
        "undertale",
        "undertale_beta",
        "wario_ware_inc",
        "yellowtaxi",
        "zork_grand_inquisitor"
    },
    "nintendo 64": {
        "banjo_tooie",
        "cv64",
        "diddy_kong_racing",
        "dk64",
        "k64",
        "mk64",
        "mm_recomp",
        "oot",
        "papermario",
        "pokemon_snap",
        "sm64ex",
        "sm64hacks",
        "star_fox_64",
        "swr"
    },
    "64": {
        "banjo_tooie",
        "cv64",
        "diddy_kong_racing",
        "dk64",
        "k64",
        "mk64",
        "mm_recomp",
        "oot",
        "papermario",
        "pokemon_snap",
        "sm64ex",
        "sm64hacks",
        "star_fox_64",
        "swr"
    },
    "cameo appearance": {
        "banjo_tooie",
        "dkc2",
        "jakanddaxter",
        "oot",
        "rac3",
        "spyro3"
    },
    "cameo": {
        "banjo_tooie",
        "dkc2",
        "jakanddaxter",
        "oot",
        "rac3",
        "spyro3"
    },
    "appearance": {
        "banjo_tooie",
        "dkc2",
        "jakanddaxter",
        "oot",
        "rac3",
        "spyro3"
    },
    "lgbtq+": {
        "banjo_tooie",
        "celeste",
        "rogue_legacy",
        "simpsonshitnrun",
        "sims4",
        "timespinner"
    },
    "lgbtq": {
        "banjo_tooie",
        "celeste",
        "rogue_legacy",
        "simpsonshitnrun",
        "sims4",
        "timespinner"
    },
    "animals": {
        "banjo_tooie",
        "bfbb",
        "diddy_kong_racing",
        "dkc",
        "dkc2",
        "glassanimals",
        "hcniko",
        "minecraft",
        "peggle_nights",
        "sly1",
        "sm64ex",
        "sm64hacks",
        "star_fox_64",
        "stardew_valley"
    },
    "witches": {
        "banjo_tooie",
        "cv64",
        "cv_dos",
        "enderlilies",
        "minecraft",
        "tloz_ooa",
        "tloz_oos",
        "tmc"
    },
    "talking animals": {
        "banjo_tooie",
        "bfbb",
        "diddy_kong_racing",
        "dkc",
        "dkc2",
        "hcniko",
        "peggle_nights",
        "sly1",
        "star_fox_64"
    },
    "talking": {
        "banjo_tooie",
        "bfbb",
        "diddy_kong_racing",
        "dkc",
        "dkc2",
        "hcniko",
        "peggle_nights",
        "sly1",
        "star_fox_64"
    },
    "temporary invincibility": {
        "banjo_tooie",
        "cuphead",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "faxanadu",
        "gl",
        "jakanddaxter",
        "mk64",
        "papermario",
        "quake",
        "rogue_legacy",
        "sonic_heroes",
        "ttyd"
    },
    "temporary": {
        "banjo_tooie",
        "cuphead",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "faxanadu",
        "gl",
        "jakanddaxter",
        "mk64",
        "papermario",
        "quake",
        "rogue_legacy",
        "sonic_heroes",
        "ttyd"
    },
    "invincibility": {
        "banjo_tooie",
        "cuphead",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "faxanadu",
        "gl",
        "jakanddaxter",
        "mk64",
        "papermario",
        "quake",
        "rogue_legacy",
        "sonic_heroes",
        "ttyd"
    },
    "gliding": {
        "banjo_tooie",
        "kh1",
        "rac3",
        "rac_size_matters",
        "shorthike",
        "sly1",
        "sms",
        "spyro3",
        "tmc",
        "ttyd"
    },
    "achievements": {
        "banjo_tooie",
        "blasphemous",
        "cuphead",
        "dark_souls_2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "hcniko",
        "hk",
        "huniepop2",
        "lego_star_wars_tcs",
        "minecraft",
        "musedash",
        "oribf",
        "pinball_fx3",
        "portal2",
        "shorthike",
        "silksong",
        "sonic_heroes",
        "sotn",
        "stardew_valley",
        "tunic",
        "v6"
    },
    "aliens": {
        "banjo_tooie",
        "duke3d",
        "earthbound",
        "factorio",
        "factorio_saws",
        "hcniko",
        "into_the_breach",
        "lego_star_wars_tcs",
        "lethal_company",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "quake",
        "sc2",
        "simpsonshitnrun",
        "sm",
        "sm_map_rando",
        "wario_ware_inc",
        "xenobladex"
    },
    "flight": {
        "banjo_tooie",
        "diddy_kong_racing",
        "dkc",
        "duke3d",
        "hylics2",
        "lego_star_wars_tcs",
        "mm2",
        "mm3",
        "rogue_legacy",
        "shorthike",
        "spyro3",
        "star_fox_64",
        "terraria",
        "trackmania",
        "wl4",
        "xenobladex"
    },
    "breaking the fourth wall": {
        "banjo_tooie",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ffta",
        "jakanddaxter",
        "ladx",
        "ladx_beta",
        "metroidfusion",
        "mlss",
        "papermario",
        "rogue_legacy",
        "simpsonshitnrun",
        "tmc",
        "ttyd",
        "undertale",
        "undertale_beta"
    },
    "breaking": {
        "banjo_tooie",
        "cv_dos",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ffta",
        "jakanddaxter",
        "ladx",
        "ladx_beta",
        "metroidfusion",
        "metroidprime",
        "mlss",
        "mzm",
        "oot",
        "papermario",
        "rogue_legacy",
        "simpsonshitnrun",
        "sm",
        "sm_map_rando",
        "sotn",
        "tloz_ooa",
        "tmc",
        "ttyd",
        "undertale",
        "undertale_beta",
        "wl4"
    },
    "fourth": {
        "banjo_tooie",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ffta",
        "jakanddaxter",
        "ladx",
        "ladx_beta",
        "metroidfusion",
        "mlss",
        "papermario",
        "rogue_legacy",
        "simpsonshitnrun",
        "tmc",
        "ttyd",
        "undertale",
        "undertale_beta"
    },
    "bfbb": {
        "bfbb"
    },
    "battle for bikini bottom": {
        "bfbb"
    },
    "battle": {
        "bfbb",
        "gstla",
        "mlss",
        "mmbn3",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "ttyd"
    },
    "for": {
        "bfbb"
    },
    "bikini": {
        "bfbb"
    },
    "bottom": {
        "bfbb"
    },
    "spongebob squarepants: battle for bikini bottom": {
        "bfbb"
    },
    "spongebob": {
        "bfbb"
    },
    "squarepants": {
        "bfbb"
    },
    "playstation 2": {
        "bfbb",
        "dw1",
        "jakanddaxter",
        "kh1",
        "kh2",
        "rac2",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sly1",
        "sonic_heroes"
    },
    "nintendo gamecube": {
        "bfbb",
        "dw1",
        "luigismansion",
        "mario_kart_double_dash",
        "melee",
        "metroidprime",
        "simpsonshitnrun",
        "sms",
        "sonic_heroes",
        "ttyd",
        "tww"
    },
    "gamecube": {
        "bfbb",
        "dw1",
        "luigismansion",
        "mario_kart_double_dash",
        "melee",
        "metroidprime",
        "simpsonshitnrun",
        "sms",
        "sonic_heroes",
        "ttyd",
        "tww"
    },
    "kid friendly": {
        "bfbb",
        "k64",
        "lego_star_wars_tcs",
        "openrct2",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_snap"
    },
    "kid": {
        "bfbb",
        "k64",
        "lego_star_wars_tcs",
        "openrct2",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_snap"
    },
    "friendly": {
        "bfbb",
        "k64",
        "lego_star_wars_tcs",
        "openrct2",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_snap"
    },
    "bink video": {
        "bfbb",
        "civ_6",
        "dark_souls_3",
        "poe",
        "portal2",
        "simpsonshitnrun",
        "witness"
    },
    "bink": {
        "bfbb",
        "civ_6",
        "dark_souls_3",
        "poe",
        "portal2",
        "simpsonshitnrun",
        "witness"
    },
    "video": {
        "bfbb",
        "civ_6",
        "dark_souls_3",
        "poe",
        "portal2",
        "simpsonshitnrun",
        "witness"
    },
    "robots": {
        "bfbb",
        "cuphead",
        "earthbound",
        "lego_star_wars_tcs",
        "metroidfusion",
        "mm2",
        "mm3",
        "mmx3",
        "portal2",
        "rac3",
        "rac_size_matters",
        "sms",
        "sonic_heroes",
        "star_fox_64",
        "swr",
        "ultrakill",
        "xenobladex"
    },
    "bksim": {
        "bksim"
    },
    "bksimulator": {
        "bksim"
    },
    "blasphemous": {
        "blasphemous"
    },
    "hack and slash/beat 'em up": {
        "blasphemous",
        "cv64",
        "gl",
        "hades",
        "kh3",
        "mmzero3",
        "nine_sols",
        "poe",
        "ror1"
    },
    "hack": {
        "blasphemous",
        "cv64",
        "gl",
        "hades",
        "kh3",
        "mmzero3",
        "nine_sols",
        "poe",
        "ror1"
    },
    "slash/beat": {
        "blasphemous",
        "cv64",
        "gl",
        "hades",
        "kh3",
        "mmzero3",
        "nine_sols",
        "poe",
        "ror1"
    },
    "em": {
        "blasphemous",
        "cv64",
        "gl",
        "hades",
        "kh3",
        "mmzero3",
        "nine_sols",
        "poe",
        "ror1"
    },
    "up": {
        "blasphemous",
        "cv64",
        "cv_dos",
        "cvcotm",
        "dark_souls_2",
        "dw1",
        "earthbound",
        "gl",
        "gstla",
        "hades",
        "kh1",
        "kh3",
        "landstalker",
        "mmzero3",
        "nine_sols",
        "papermario",
        "pinball_fx3",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "rac3",
        "ror1",
        "sotn",
        "ttyd",
        "undertale",
        "undertale_beta",
        "zelda2"
    },
    "interconnected-world": {
        "blasphemous",
        "dark_souls_2",
        "dark_souls_3",
        "dsr",
        "funi_raccoon",
        "hk",
        "luigismansion",
        "mzm",
        "silksong",
        "sm",
        "sm_map_rando",
        "sotn",
        "ttyd"
    },
    "soulslike": {
        "blasphemous",
        "dark_souls_2",
        "dark_souls_3",
        "dsr",
        "enderlilies",
        "nine_sols",
        "tunic"
    },
    "nudity": {
        "blasphemous",
        "cv_dos",
        "duke3d",
        "huniepop",
        "huniepop2",
        "musedash",
        "sotn"
    },
    "difficult": {
        "blasphemous",
        "celeste",
        "dontstarvetogether",
        "getting_over_it",
        "hades",
        "messenger",
        "rabi_ribi",
        "ror1",
        "tunic",
        "zelda2"
    },
    "bloody": {
        "blasphemous",
        "cv64",
        "cv_dos",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "heretic",
        "heretic_beta",
        "metroidprime",
        "poe",
        "quake",
        "residentevil2remake",
        "sotn",
        "ultrakill"
    },
    "you can pet the dog": {
        "blasphemous",
        "hades",
        "overcooked2",
        "sims4",
        "terraria",
        "undertale",
        "undertale_beta"
    },
    "you": {
        "blasphemous",
        "hades",
        "overcooked2",
        "sims4",
        "terraria",
        "undertale",
        "undertale_beta"
    },
    "can": {
        "blasphemous",
        "hades",
        "overcooked2",
        "sims4",
        "terraria",
        "undertale",
        "undertale_beta"
    },
    "pet": {
        "blasphemous",
        "hades",
        "overcooked2",
        "sims4",
        "terraria",
        "undertale",
        "undertale_beta"
    },
    "dog": {
        "blasphemous",
        "cv64",
        "cv_dos",
        "deltarune",
        "doronko_wanko",
        "duke3d",
        "hades",
        "hcniko",
        "minecraft",
        "oot",
        "overcooked2",
        "sims4",
        "sly1",
        "smo",
        "soe",
        "star_fox_64",
        "terraria",
        "tloz_oos",
        "tmc",
        "undertale",
        "undertale_beta",
        "wario_ware_inc"
    },
    "great soundtrack": {
        "blasphemous",
        "bomb_rush_cyberfunk",
        "celeste",
        "getting_over_it",
        "hylics2",
        "rabi_ribi",
        "refunct",
        "shorthike",
        "tunic",
        "ultrakill",
        "undertale",
        "undertale_beta"
    },
    "great": {
        "blasphemous",
        "bomb_rush_cyberfunk",
        "celeste",
        "getting_over_it",
        "hylics2",
        "rabi_ribi",
        "refunct",
        "shorthike",
        "tunic",
        "ultrakill",
        "undertale",
        "undertale_beta"
    },
    "soundtrack": {
        "blasphemous",
        "bomb_rush_cyberfunk",
        "celeste",
        "getting_over_it",
        "hylics2",
        "rabi_ribi",
        "refunct",
        "shorthike",
        "tunic",
        "ultrakill",
        "undertale",
        "undertale_beta"
    },
    "bomb_rush_cyberfunk": {
        "bomb_rush_cyberfunk"
    },
    "bomb rush cyberfunk": {
        "bomb_rush_cyberfunk"
    },
    "bomb": {
        "bomb_rush_cyberfunk"
    },
    "rush": {
        "bomb_rush_cyberfunk"
    },
    "cyberfunk": {
        "bomb_rush_cyberfunk"
    },
    "sport": {
        "bomb_rush_cyberfunk",
        "trackmania",
        "ucg"
    },
    "brotato": {
        "brotato"
    },
    "shooter": {
        "brotato",
        "cccharles",
        "crosscode",
        "cuphead",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "frogmonster",
        "heretic",
        "heretic_beta",
        "hitman_woa",
        "metroidfusion",
        "metroidprime",
        "mm3",
        "mmx3",
        "mmzero3",
        "mzm",
        "noita",
        "quake",
        "rac2",
        "rac3",
        "rac_size_matters",
        "residentevil2remake",
        "residentevil3remake",
        "ror1",
        "ror2",
        "slime_rancher",
        "sm",
        "sm_map_rando",
        "star_fox_64",
        "tboir",
        "tyrian",
        "ufo50",
        "ultrakill"
    },
    "arcade": {
        "brotato",
        "cuphead",
        "gl",
        "mario_kart_double_dash",
        "megamix",
        "messenger",
        "mk64",
        "mm3",
        "noita",
        "osu",
        "overcooked2",
        "pinball_fx3",
        "rabi_ribi",
        "refunct",
        "rotn",
        "trackmania",
        "tyrian",
        "ufo50",
        "ultrakill",
        "v6",
        "vampire_survivors",
        "waffles",
        "wario_ware_inc",
        "yellowtaxi"
    },
    "build_a_jetpack": {
        "build_a_jetpack"
    },
    "build a jetpack": {
        "build_a_jetpack"
    },
    "build": {
        "build_a_jetpack"
    },
    "jetpack": {
        "build_a_jetpack"
    },
    "bumpstik": {
        "bumpstik"
    },
    "bumper stickers": {
        "bumpstik"
    },
    "bumper": {
        "bumpstik"
    },
    "stickers": {
        "bumpstik"
    },
    "bumper stickers archipelago edition": {
        "bumpstik"
    },
    "edition": {
        "bumpstik",
        "minecraft"
    },
    "web browser": {
        "bumpstik",
        "candybox2"
    },
    "web": {
        "bumpstik",
        "candybox2"
    },
    "browser": {
        "bumpstik",
        "candybox2"
    },
    "candybox2": {
        "candybox2"
    },
    "candy box 2": {
        "candybox2"
    },
    "candy": {
        "candybox2"
    },
    "box": {
        "candybox2"
    },
    "text": {
        "candybox2",
        "huniepop",
        "huniepop2",
        "osrs",
        "yugioh06"
    },
    "management": {
        "candybox2",
        "civ_6",
        "ffta",
        "rimworld",
        "schedule_i",
        "sims4"
    },
    "cat_quest": {
        "cat_quest"
    },
    "cat quest": {
        "cat_quest"
    },
    "cat": {
        "cat_quest",
        "cuphead",
        "cv_dos",
        "dkc2",
        "kh1",
        "minecraft",
        "tloz_oos",
        "tmc",
        "ucg",
        "wario_ware_inc",
        "wl4"
    },
    "quest": {
        "cat_quest",
        "dkc2",
        "dlcquest",
        "ffmq"
    },
    "cccharles": {
        "cccharles"
    },
    "choo-choo charles": {
        "cccharles"
    },
    "choo-choo": {
        "cccharles"
    },
    "charles": {
        "cccharles"
    },
    "forest": {
        "cccharles",
        "enderlilies",
        "hcniko",
        "oribf",
        "shorthike",
        "tunic"
    },
    "celeste": {
        "celeste"
    },
    "google stadia": {
        "celeste",
        "into_the_breach",
        "ror2",
        "terraria"
    },
    "google": {
        "celeste",
        "into_the_breach",
        "ror2",
        "terraria"
    },
    "stadia": {
        "celeste",
        "into_the_breach",
        "ror2",
        "terraria"
    },
    "story rich": {
        "celeste",
        "dredge",
        "getting_over_it",
        "hades",
        "hylics2",
        "powerwashsimulator",
        "undertale",
        "undertale_beta"
    },
    "rich": {
        "celeste",
        "dredge",
        "getting_over_it",
        "hades",
        "hylics2",
        "powerwashsimulator",
        "undertale",
        "undertale_beta"
    },
    "chainedechoes": {
        "chainedechoes"
    },
    "chained echoes": {
        "chainedechoes"
    },
    "chained": {
        "chainedechoes"
    },
    "echoes": {
        "chainedechoes"
    },
    "jrpg": {
        "chainedechoes",
        "crystal_project",
        "ff1",
        "ff4fe",
        "ffmq",
        "ffta",
        "ffvcd",
        "hylics2",
        "pmd_eos"
    },
    "chatipelago": {
        "chatipelago"
    },
    "checksfinder": {
        "checksfinder"
    },
    "civ_6": {
        "civ_6"
    },
    "civilization vi": {
        "civ_6"
    },
    "civilization": {
        "civ_6"
    },
    "vi": {
        "civ_6"
    },
    "sid meier's civilization iv": {
        "civ_6"
    },
    "sid": {
        "civ_6"
    },
    "meier's": {
        "civ_6"
    },
    "iv": {
        "civ_6",
        "ff4fe"
    },
    "educational": {
        "civ_6"
    },
    "turn-based": {
        "civ_6",
        "earthbound",
        "ffmq",
        "ffta",
        "fm",
        "gstla",
        "mlss",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "ttyd",
        "undertale",
        "undertale_beta"
    },
    "royalty": {
        "civ_6",
        "earthbound",
        "mlss",
        "rogue_legacy",
        "tmc",
        "ttyd"
    },
    "loot gathering": {
        "civ_6",
        "cv64",
        "dk64",
        "minecraft",
        "terraria",
        "xenobladex"
    },
    "loot": {
        "civ_6",
        "cv64",
        "dk64",
        "minecraft",
        "terraria",
        "xenobladex"
    },
    "gathering": {
        "civ_6",
        "cv64",
        "dk64",
        "minecraft",
        "terraria",
        "xenobladex"
    },
    "ambient music": {
        "civ_6",
        "cv64",
        "dkc",
        "dkc2",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "portal2",
        "soe"
    },
    "ambient": {
        "civ_6",
        "cv64",
        "dkc",
        "dkc2",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "portal2",
        "soe"
    },
    "music": {
        "civ_6",
        "cv64",
        "deltarune",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "ffmq",
        "ffta",
        "gstla",
        "megamix",
        "metroidfusion",
        "metroidprime",
        "musedash",
        "mzm",
        "osu",
        "placidplasticducksim",
        "portal2",
        "rotn",
        "soe",
        "sonic_heroes",
        "sotn",
        "ultrakill"
    },
    "clique": {
        "clique"
    },
    "crosscode": {
        "crosscode"
    },
    "a.i. companion": {
        "crosscode",
        "kh1",
        "oot",
        "portal2",
        "sotn",
        "star_fox_64"
    },
    "a.i": {
        "crosscode",
        "kh1",
        "oot",
        "portal2",
        "sotn",
        "star_fox_64"
    },
    "companion": {
        "crosscode",
        "kh1",
        "oot",
        "portal2",
        "sotn",
        "star_fox_64"
    },
    "crystal_project": {
        "crystal_project"
    },
    "crystal project": {
        "crystal_project"
    },
    "crystal": {
        "crystal_project",
        "k64",
        "pokemon_crystal"
    },
    "project": {
        "crystal_project",
        "megamix"
    },
    "tactical": {
        "crystal_project",
        "ffta",
        "hitman_woa",
        "mmbn3",
        "overcooked2",
        "wargroove",
        "wargroove2"
    },
    "ctjot": {
        "ctjot"
    },
    "chrono trigger jets of time": {
        "ctjot"
    },
    "chrono": {
        "ctjot"
    },
    "trigger": {
        "ctjot"
    },
    "jets": {
        "ctjot"
    },
    "chrono trigger": {
        "ctjot"
    },
    "nintendo ds": {
        "ctjot",
        "cv_dos",
        "pmd_eos",
        "tloz_ph",
        "tloz_st"
    },
    "ds": {
        "ctjot",
        "cv_dos",
        "pmd_eos",
        "tloz_ph",
        "tloz_st"
    },
    "cuphead": {
        "cuphead"
    },
    "violent plants": {
        "cuphead",
        "cv_dos",
        "metroidfusion",
        "metroidprime",
        "rogue_legacy",
        "sms",
        "ss",
        "terraria",
        "ttyd"
    },
    "violent": {
        "cuphead",
        "cv_dos",
        "metroidfusion",
        "metroidprime",
        "rogue_legacy",
        "sms",
        "ss",
        "terraria",
        "ttyd"
    },
    "plants": {
        "cuphead",
        "cv_dos",
        "metroidfusion",
        "metroidprime",
        "rogue_legacy",
        "sms",
        "ss",
        "terraria",
        "ttyd"
    },
    "run and gun": {
        "cuphead",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "mmx3",
        "quake",
        "rac3"
    },
    "run": {
        "cuphead",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "mmx3",
        "quake",
        "rac3",
        "simpsonshitnrun"
    },
    "gun": {
        "cuphead",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "mmx3",
        "quake",
        "rac3"
    },
    "boss assistance": {
        "cuphead",
        "dark_souls_2",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "metroidprime",
        "mm_recomp",
        "oot",
        "papermario",
        "rogue_legacy",
        "sms",
        "tloz_ph",
        "tmc",
        "ttyd"
    },
    "assistance": {
        "cuphead",
        "dark_souls_2",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "metroidprime",
        "mm_recomp",
        "oot",
        "papermario",
        "rogue_legacy",
        "sms",
        "tloz_ph",
        "tmc",
        "ttyd"
    },
    "pirates": {
        "cuphead",
        "dkc2",
        "kh1",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "rac3",
        "tloz_ooa",
        "tloz_oos",
        "tloz_ph",
        "tloz_st"
    },
    "auto-scrolling levels": {
        "cuphead",
        "dkc",
        "dkc2",
        "k64",
        "pokemon_snap",
        "star_fox_64",
        "v6",
        "wario_ware_inc"
    },
    "auto-scrolling": {
        "cuphead",
        "dkc",
        "dkc2",
        "k64",
        "pokemon_snap",
        "star_fox_64",
        "v6",
        "wario_ware_inc"
    },
    "levels": {
        "cuphead",
        "dkc",
        "dkc2",
        "k64",
        "pokemon_snap",
        "star_fox_64",
        "v6",
        "wario_ware_inc"
    },
    "cv64": {
        "cv64"
    },
    "castlevania 64": {
        "cv64"
    },
    "castlevania": {
        "cv64",
        "cv_dos",
        "cvcotm",
        "sotn"
    },
    "traps": {
        "cv64",
        "cv_dos",
        "dark_souls_2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "metroidfusion",
        "minecraft",
        "rogue_legacy",
        "tmc"
    },
    "instant kill": {
        "cv64",
        "dkc",
        "dkc2",
        "metroidfusion",
        "mm2",
        "v6"
    },
    "instant": {
        "cv64",
        "dkc",
        "dkc2",
        "metroidfusion",
        "mm2",
        "v6"
    },
    "kill": {
        "cv64",
        "dkc",
        "dkc2",
        "metroidfusion",
        "mm2",
        "v6"
    },
    "bats": {
        "cv64",
        "cv_dos",
        "cvcotm",
        "mk64",
        "pokemon_crystal",
        "pokemon_snap",
        "sotn",
        "terraria",
        "ttyd",
        "zelda2"
    },
    "multiple protagonists": {
        "cv64",
        "cv_dos",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "lego_star_wars_tcs",
        "mlss",
        "mmx3",
        "rogue_legacy",
        "sonic_heroes",
        "sotn",
        "spyro3"
    },
    "protagonists": {
        "cv64",
        "cv_dos",
        "dk64",
        "dkc",
        "dkc2",
        "earthbound",
        "lego_star_wars_tcs",
        "mlss",
        "mmx3",
        "rogue_legacy",
        "sonic_heroes",
        "sotn",
        "spyro3"
    },
    "melee": {
        "cv64",
        "cv_dos",
        "cvcotm",
        "dark_souls_2",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ffta",
        "gl",
        "gstla",
        "heretic",
        "heretic_beta",
        "k64",
        "kdl3",
        "kh1",
        "lego_star_wars_tcs",
        "melee",
        "metroidfusion",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "quake",
        "silksong",
        "sly1",
        "sotn",
        "terraria",
        "tmc",
        "ttyd",
        "tunic",
        "wl4"
    },
    "falling damage": {
        "cv64",
        "duke3d",
        "metroidprime",
        "minecraft",
        "oot",
        "terraria"
    },
    "unstable platforms": {
        "cv64",
        "cvcotm",
        "dkc",
        "doom_ii",
        "doom_ii_beta",
        "metroidprime",
        "oribf",
        "sly1",
        "sm",
        "sm_map_rando",
        "sms",
        "tmc",
        "v6",
        "zelda2"
    },
    "unstable": {
        "cv64",
        "cvcotm",
        "dkc",
        "doom_ii",
        "doom_ii_beta",
        "metroidprime",
        "oribf",
        "sly1",
        "sm",
        "sm_map_rando",
        "sms",
        "tmc",
        "v6",
        "zelda2"
    },
    "difficulty level": {
        "cv64",
        "cv_dos",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "metroidprime",
        "minecraft",
        "mk64",
        "mm2",
        "musedash",
        "mzm",
        "osu",
        "star_fox_64"
    },
    "difficulty": {
        "cv64",
        "cv_dos",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "metroidprime",
        "minecraft",
        "mk64",
        "mm2",
        "musedash",
        "mzm",
        "osu",
        "star_fox_64"
    },
    "level": {
        "cv64",
        "cv_dos",
        "dkc",
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "kh1",
        "metroidprime",
        "minecraft",
        "mk64",
        "mm2",
        "musedash",
        "mzm",
        "oot",
        "osu",
        "sms",
        "star_fox_64"
    },
    "summoning support": {
        "cv64",
        "cv_dos",
        "ffta",
        "fm",
        "gstla",
        "kh1"
    },
    "summoning": {
        "cv64",
        "cv_dos",
        "ffta",
        "fm",
        "gstla",
        "kh1"
    },
    "day/night cycle": {
        "cv64",
        "dk64",
        "jakanddaxter",
        "minecraft",
        "mm_recomp",
        "oot",
        "pokemon_crystal",
        "sotn",
        "ss",
        "stardew_valley",
        "terraria",
        "tww",
        "xenobladex"
    },
    "day/night": {
        "cv64",
        "dk64",
        "jakanddaxter",
        "minecraft",
        "mm_recomp",
        "oot",
        "pokemon_crystal",
        "sotn",
        "ss",
        "stardew_valley",
        "terraria",
        "tww",
        "xenobladex"
    },
    "cycle": {
        "cv64",
        "dk64",
        "jakanddaxter",
        "minecraft",
        "mm_recomp",
        "oot",
        "pokemon_crystal",
        "sotn",
        "ss",
        "stardew_valley",
        "terraria",
        "tww",
        "xenobladex"
    },
    "skeletons": {
        "cv64",
        "cvcotm",
        "heretic",
        "heretic_beta",
        "minecraft",
        "sly1",
        "sotn",
        "terraria",
        "undertale",
        "undertale_beta"
    },
    "horse": {
        "cv64",
        "cv_dos",
        "cvcotm",
        "minecraft",
        "oot",
        "rogue_legacy",
        "sotn"
    },
    "cv_dos": {
        "cv_dos"
    },
    "castlevania: dawn of sorrow": {
        "cv_dos"
    },
    "dawn": {
        "cv_dos"
    },
    "sorrow": {
        "cv_dos"
    },
    "gravity": {
        "cv_dos",
        "cvcotm",
        "dk64",
        "dkc",
        "dkc2",
        "lego_star_wars_tcs",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "oot",
        "papermario",
        "sotn",
        "star_fox_64",
        "ttyd",
        "v6"
    },
    "sequence breaking": {
        "cv_dos",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "metroidprime",
        "mzm",
        "oot",
        "sm",
        "sm_map_rando",
        "sotn",
        "tloz_ooa",
        "tmc",
        "wl4"
    },
    "sequence": {
        "cv_dos",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "metroidprime",
        "mzm",
        "oot",
        "sm",
        "sm_map_rando",
        "sotn",
        "tloz_ooa",
        "tmc",
        "wl4"
    },
    "completion percentage": {
        "cv_dos",
        "dk64",
        "dkc2",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "sotn"
    },
    "completion": {
        "cv_dos",
        "dk64",
        "dkc2",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "sotn"
    },
    "percentage": {
        "cv_dos",
        "dk64",
        "dkc2",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "sotn"
    },
    "leveling up": {
        "cv_dos",
        "cvcotm",
        "dark_souls_2",
        "dw1",
        "earthbound",
        "gstla",
        "kh1",
        "landstalker",
        "papermario",
        "pinball_fx3",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "sotn",
        "ttyd",
        "undertale",
        "undertale_beta",
        "zelda2"
    },
    "leveling": {
        "cv_dos",
        "cvcotm",
        "dark_souls_2",
        "dw1",
        "earthbound",
        "gstla",
        "kh1",
        "landstalker",
        "papermario",
        "pinball_fx3",
        "poe",
        "pokemon_crystal",
        "pokemon_emerald",
        "sotn",
        "ttyd",
        "undertale",
        "undertale_beta",
        "zelda2"
    },
    "monsters": {
        "cv_dos",
        "into_the_breach",
        "lethal_company",
        "minecraft",
        "pokemon_frlg",
        "residentevil3remake",
        "stardew_valley",
        "yugioh06",
        "yugiohddm"
    },
    "wolf": {
        "cv_dos",
        "cvcotm",
        "minecraft",
        "rogue_legacy",
        "sotn",
        "star_fox_64"
    },
    "tentacles": {
        "cv_dos",
        "ladx",
        "ladx_beta",
        "metroidprime",
        "mlss",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "sms",
        "ttyd"
    },
    "punctuation mark above head": {
        "cv_dos",
        "dlcquest",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "simpsonshitnrun",
        "tloz_ooa",
        "tmc"
    },
    "punctuation": {
        "cv_dos",
        "dlcquest",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "simpsonshitnrun",
        "tloz_ooa",
        "tmc"
    },
    "mark": {
        "cv_dos",
        "dlcquest",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "simpsonshitnrun",
        "tloz_ooa",
        "tmc"
    },
    "above": {
        "cv_dos",
        "dlcquest",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "simpsonshitnrun",
        "tloz_ooa",
        "tmc"
    },
    "head": {
        "cv_dos",
        "dlcquest",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "simpsonshitnrun",
        "tloz_ooa",
        "tmc"
    },
    "cvcotm": {
        "cvcotm"
    },
    "castlevania - circle of the moon": {
        "cvcotm"
    },
    "circle": {
        "cvcotm"
    },
    "moon": {
        "cvcotm"
    },
    "castlevania: circle of the moon": {
        "cvcotm"
    },
    "game boy advance": {
        "cvcotm",
        "earthbound",
        "ffta",
        "gstla",
        "metroidfusion",
        "mlss",
        "mmbn3",
        "mmzero3",
        "mzm",
        "pokemon_emerald",
        "pokemon_frlg",
        "tmc",
        "wario_ware_inc",
        "wl4",
        "yugioh06",
        "yugiohddm"
    },
    "boy": {
        "cvcotm",
        "earthbound",
        "ffta",
        "gstla",
        "ladx",
        "ladx_beta",
        "marioland2",
        "metroidfusion",
        "mlss",
        "mm2",
        "mmbn3",
        "mmzero3",
        "mzm",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "tloz_ooa",
        "tloz_oos",
        "tmc",
        "wario_ware_inc",
        "wl",
        "wl4",
        "yugioh06",
        "yugiohddm"
    },
    "advance": {
        "cvcotm",
        "earthbound",
        "ffta",
        "gstla",
        "metroidfusion",
        "mlss",
        "mmbn3",
        "mmzero3",
        "mzm",
        "pokemon_emerald",
        "pokemon_frlg",
        "tmc",
        "wario_ware_inc",
        "wl4",
        "yugioh06",
        "yugiohddm"
    },
    "dark_souls_2": {
        "dark_souls_2"
    },
    "dark souls ii": {
        "dark_souls_2"
    },
    "dark": {
        "dark_souls_2",
        "dark_souls_3",
        "dsr"
    },
    "souls": {
        "dark_souls_2",
        "dark_souls_3",
        "dsr"
    },
    "ii": {
        "dark_souls_2",
        "doom_ii",
        "doom_ii_beta",
        "ff4fe",
        "kh2",
        "lufia2ac",
        "mm2",
        "sc2",
        "spire",
        "zelda2"
    },
    "xbox 360": {
        "dark_souls_2",
        "dlcquest",
        "lego_star_wars_tcs",
        "portal2",
        "sadx",
        "sotn",
        "terraria"
    },
    "360": {
        "dark_souls_2",
        "dlcquest",
        "lego_star_wars_tcs",
        "portal2",
        "sadx",
        "sotn",
        "terraria"
    },
    "customizable characters": {
        "dark_souls_2",
        "dark_souls_3",
        "lego_star_wars_tcs",
        "stardew_valley",
        "terraria",
        "xenobladex"
    },
    "customizable": {
        "dark_souls_2",
        "dark_souls_3",
        "lego_star_wars_tcs",
        "stardew_valley",
        "terraria",
        "xenobladex"
    },
    "fire manipulation": {
        "dark_souls_2",
        "earthbound",
        "gstla",
        "minecraft",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "ttyd"
    },
    "fire": {
        "dark_souls_2",
        "earthbound",
        "gstla",
        "minecraft",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "ttyd"
    },
    "manipulation": {
        "dark_souls_2",
        "earthbound",
        "gstla",
        "minecraft",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "ttyd"
    },
    "spider": {
        "dark_souls_2",
        "dkc2",
        "minecraft",
        "oribf",
        "sly1",
        "zelda2"
    },
    "checkpoints": {
        "dark_souls_2",
        "dkc",
        "dkc2",
        "jakanddaxter",
        "mm2",
        "mm3",
        "mmx3",
        "rac3",
        "rac_size_matters",
        "sly1",
        "smo",
        "sonic_heroes",
        "v6"
    },
    "dark_souls_3": {
        "dark_souls_3"
    },
    "dark souls iii": {
        "dark_souls_3"
    },
    "iii": {
        "dark_souls_3",
        "kh3",
        "zillion"
    },
    "deltarune": {
        "deltarune"
    },
    "diddy_kong_racing": {
        "diddy_kong_racing"
    },
    "diddy kong racing": {
        "diddy_kong_racing"
    },
    "diddy": {
        "diddy_kong_racing"
    },
    "kong": {
        "diddy_kong_racing",
        "dk64",
        "dkc",
        "dkc2",
        "dktoluca"
    },
    "racing": {
        "diddy_kong_racing",
        "jakanddaxter",
        "mario_kart_double_dash",
        "mk64",
        "simpsonshitnrun",
        "swr",
        "trackmania",
        "yellowtaxi"
    },
    "behind the waterfall": {
        "diddy_kong_racing",
        "duke3d",
        "gstla",
        "hcniko",
        "smo",
        "sotn",
        "ss",
        "tloz_ooa",
        "tmc"
    },
    "behind": {
        "diddy_kong_racing",
        "duke3d",
        "gstla",
        "hcniko",
        "smo",
        "sotn",
        "ss",
        "tloz_ooa",
        "tmc"
    },
    "waterfall": {
        "diddy_kong_racing",
        "duke3d",
        "gstla",
        "hcniko",
        "smo",
        "sotn",
        "ss",
        "tloz_ooa",
        "tmc"
    },
    "dk64": {
        "dk64"
    },
    "donkey kong 64": {
        "dk64"
    },
    "donkey": {
        "dk64",
        "dkc",
        "dkc2",
        "dktoluca"
    },
    "invisibility": {
        "dk64",
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "gl",
        "papermario",
        "quake",
        "sly1"
    },
    "artificial intelligence": {
        "dk64",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "jakanddaxter",
        "metroidprime",
        "mk64",
        "portal2",
        "rac3",
        "rac_size_matters",
        "sly1",
        "star_fox_64"
    },
    "artificial": {
        "dk64",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "jakanddaxter",
        "metroidprime",
        "mk64",
        "portal2",
        "rac3",
        "rac_size_matters",
        "sly1",
        "star_fox_64"
    },
    "intelligence": {
        "dk64",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "jakanddaxter",
        "metroidprime",
        "mk64",
        "portal2",
        "rac3",
        "rac_size_matters",
        "sly1",
        "star_fox_64"
    },
    "foreshadowing": {
        "dk64",
        "metroidfusion",
        "metroidprime",
        "mzm",
        "sms",
        "tmc",
        "ttyd"
    },
    "dkc": {
        "dkc"
    },
    "donkey kong country": {
        "dkc"
    },
    "country": {
        "dkc",
        "dkc2"
    },
    "speedrun": {
        "dkc",
        "metroidfusion",
        "metroidprime",
        "quake",
        "sm64ex",
        "sm64hacks",
        "sotn"
    },
    "resized enemy": {
        "dkc",
        "dkc2",
        "oot",
        "rogue_legacy",
        "tmc",
        "ttyd"
    },
    "resized": {
        "dkc",
        "dkc2",
        "oot",
        "rogue_legacy",
        "tmc",
        "ttyd"
    },
    "water level": {
        "dkc",
        "dkc2",
        "kh1",
        "mm2",
        "oot",
        "sms"
    },
    "water": {
        "dkc",
        "dkc2",
        "kh1",
        "mm2",
        "oot",
        "sms"
    },
    "overworld": {
        "dkc",
        "dkc2",
        "ffmq",
        "ffta",
        "gstla",
        "tloz",
        "zelda2"
    },
    "dkc2": {
        "dkc2",
        "dkc2_trivia"
    },
    "donkey kong country 2": {
        "dkc2"
    },
    "donkey kong country 2: diddy's kong quest": {
        "dkc2"
    },
    "diddy's": {
        "dkc2"
    },
    "game reference": {
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "hcniko",
        "oot",
        "rogue_legacy",
        "spyro3",
        "tmc",
        "witness"
    },
    "reference": {
        "dkc2",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "hcniko",
        "oot",
        "placidplasticducksim",
        "rogue_legacy",
        "simpsonshitnrun",
        "spyro3",
        "tmc",
        "witness"
    },
    "climbing": {
        "dkc2",
        "jakanddaxter",
        "peaks_of_yore",
        "rac_size_matters",
        "shorthike",
        "sly1",
        "sm64ex",
        "sm64hacks",
        "sms",
        "terraria",
        "tloz_ooa",
        "tloz_oos",
        "tmc"
    },
    "sprinting mechanics": {
        "dkc2",
        "duke3d",
        "mm_recomp",
        "oot",
        "pokemon_crystal",
        "pokemon_emerald",
        "sm64ex",
        "sm64hacks",
        "sms",
        "soe",
        "wl4"
    },
    "sprinting": {
        "dkc2",
        "duke3d",
        "mm_recomp",
        "oot",
        "pokemon_crystal",
        "pokemon_emerald",
        "sm64ex",
        "sm64hacks",
        "sms",
        "soe",
        "wl4"
    },
    "mechanics": {
        "dkc2",
        "duke3d",
        "mm_recomp",
        "oot",
        "pokemon_crystal",
        "pokemon_emerald",
        "sm64ex",
        "sm64hacks",
        "sms",
        "soe",
        "wl4"
    },
    "fireworks": {
        "dkc2",
        "k64",
        "mlss",
        "peggle_nights",
        "simpsonshitnrun",
        "sly1"
    },
    "dkc2_trivia": {
        "dkc2_trivia"
    },
    "dkc2 trivia database": {
        "dkc2_trivia"
    },
    "trivia": {
        "dkc2_trivia"
    },
    "database": {
        "dkc2_trivia"
    },
    "dktoluca": {
        "dktoluca"
    },
    "donkey kong toluca": {
        "dktoluca"
    },
    "toluca": {
        "dktoluca"
    },
    "dlcquest": {
        "dlcquest"
    },
    "dlc quest": {
        "dlcquest"
    },
    "dlc": {
        "dlcquest"
    },
    "deliberately retro": {
        "dlcquest",
        "minecraft",
        "smo",
        "stardew_valley",
        "terraria",
        "timespinner",
        "ufo50",
        "v6"
    },
    "deliberately": {
        "dlcquest",
        "minecraft",
        "smo",
        "stardew_valley",
        "terraria",
        "timespinner",
        "ufo50",
        "v6"
    },
    "dontstarvetogether": {
        "dontstarvetogether"
    },
    "don't starve together": {
        "dontstarvetogether"
    },
    "don't": {
        "dontstarvetogether"
    },
    "starve": {
        "dontstarvetogether"
    },
    "together": {
        "dontstarvetogether"
    },
    "funny": {
        "dontstarvetogether",
        "funi_raccoon",
        "getting_over_it",
        "huniepop2",
        "powerwashsimulator",
        "shorthike",
        "sims4",
        "undertale",
        "undertale_beta"
    },
    "crafting": {
        "dontstarvetogether",
        "factorio",
        "factorio_saws",
        "minecraft",
        "raft",
        "satisfactory",
        "schedule_i",
        "stardew_valley",
        "terraria"
    },
    "doom_1993": {
        "doom_1993"
    },
    "doom 1993": {
        "doom_1993"
    },
    "doom": {
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta"
    },
    "1993": {
        "doom_1993",
        "doom_1993_beta"
    },
    "windows mobile": {
        "doom_1993",
        "doom_1993_beta"
    },
    "windows": {
        "doom_1993",
        "doom_1993_beta",
        "terraria"
    },
    "mobile": {
        "doom_1993",
        "doom_1993_beta",
        "mmx3",
        "quake"
    },
    "dos": {
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "heretic",
        "heretic_beta",
        "quake",
        "tyrian"
    },
    "pc-9800 series": {
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta"
    },
    "pc-9800": {
        "doom_1993",
        "doom_1993_beta",
        "doom_ii",
        "doom_ii_beta"
    },
    "doom_1993_beta": {
        "doom_1993_beta"
    },
    "doom 1993 (beta)": {
        "doom_1993_beta"
    },
    "beta": {
        "doom_1993_beta",
        "doom_ii_beta",
        "heretic_beta",
        "inscryption_beta",
        "ladx_beta",
        "undertale_beta"
    },
    "doom_ii": {
        "doom_ii"
    },
    "doom ii": {
        "doom_ii"
    },
    "doom ii: hell on earth": {
        "doom_ii",
        "doom_ii_beta"
    },
    "hell": {
        "doom_ii",
        "doom_ii_beta"
    },
    "on": {
        "doom_ii",
        "doom_ii_beta",
        "dredge",
        "hk",
        "overcooked2",
        "residentevil2remake",
        "trackmania",
        "ultrakill"
    },
    "earth": {
        "doom_ii",
        "doom_ii_beta"
    },
    "tapwave zodiac": {
        "doom_ii",
        "doom_ii_beta"
    },
    "tapwave": {
        "doom_ii",
        "doom_ii_beta"
    },
    "zodiac": {
        "doom_ii",
        "doom_ii_beta"
    },
    "rock music": {
        "doom_ii",
        "doom_ii_beta",
        "ffmq",
        "ffta",
        "gstla",
        "sonic_heroes",
        "sotn",
        "ultrakill"
    },
    "rock": {
        "doom_ii",
        "doom_ii_beta",
        "ffmq",
        "ffta",
        "gstla",
        "sonic_heroes",
        "sotn",
        "ultrakill"
    },
    "stat tracking": {
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ffta",
        "kh1",
        "osu",
        "rac3",
        "rac_size_matters",
        "rogue_legacy",
        "simpsonshitnrun",
        "witness"
    },
    "stat": {
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ffta",
        "kh1",
        "osu",
        "rac3",
        "rac_size_matters",
        "rogue_legacy",
        "simpsonshitnrun",
        "witness"
    },
    "tracking": {
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "ffta",
        "kh1",
        "osu",
        "rac3",
        "rac_size_matters",
        "rogue_legacy",
        "simpsonshitnrun",
        "witness"
    },
    "pop culture reference": {
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "placidplasticducksim",
        "rogue_legacy",
        "simpsonshitnrun",
        "tmc",
        "witness"
    },
    "pop": {
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "huniepop",
        "huniepop2",
        "placidplasticducksim",
        "rogue_legacy",
        "simpsonshitnrun",
        "tmc",
        "witness"
    },
    "culture": {
        "doom_ii",
        "doom_ii_beta",
        "duke3d",
        "placidplasticducksim",
        "rogue_legacy",
        "simpsonshitnrun",
        "tmc",
        "witness"
    },
    "doom_ii_beta": {
        "doom_ii_beta"
    },
    "doom ii (beta)": {
        "doom_ii_beta"
    },
    "doronko_wanko": {
        "doronko_wanko"
    },
    "doronko wanko": {
        "doronko_wanko"
    },
    "doronko": {
        "doronko_wanko"
    },
    "wanko": {
        "doronko_wanko"
    },
    "dredge": {
        "dredge"
    },
    "available on - luna plus": {
        "dredge",
        "hk",
        "overcooked2",
        "residentevil2remake",
        "trackmania",
        "ultrakill"
    },
    "available": {
        "dredge",
        "hk",
        "overcooked2",
        "residentevil2remake",
        "trackmania",
        "ultrakill"
    },
    "luna": {
        "dredge",
        "hk",
        "overcooked2",
        "residentevil2remake",
        "trackmania",
        "ultrakill"
    },
    "plus": {
        "dredge",
        "hk",
        "overcooked2",
        "residentevil2remake",
        "trackmania",
        "ultrakill"
    },
    "fishing": {
        "dredge",
        "hcniko",
        "ladx",
        "minecraft",
        "phoa",
        "shorthike",
        "stardew_valley",
        "terraria"
    },
    "stylized": {
        "dredge",
        "hades",
        "hcniko",
        "hylics2",
        "shorthike",
        "trackmania",
        "tunic",
        "ultrakill"
    },
    "dsr": {
        "dsr"
    },
    "dark souls remastered": {
        "dsr"
    },
    "remastered": {
        "dsr"
    },
    "dark souls: remastered": {
        "dsr"
    },
    "duke3d": {
        "duke3d"
    },
    "duke nukem 3d": {
        "duke3d"
    },
    "duke": {
        "duke3d"
    },
    "nukem": {
        "duke3d"
    },
    "destructible environment": {
        "duke3d",
        "jakanddaxter",
        "kh1",
        "lego_star_wars_tcs",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sly1"
    },
    "destructible": {
        "duke3d",
        "jakanddaxter",
        "kh1",
        "lego_star_wars_tcs",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sly1"
    },
    "environment": {
        "duke3d",
        "jakanddaxter",
        "kh1",
        "lego_star_wars_tcs",
        "rac3",
        "rac_size_matters",
        "simpsonshitnrun",
        "sly1"
    },
    "meme origin": {
        "duke3d",
        "metroidprime",
        "minecraft",
        "mm_recomp",
        "sotn",
        "star_fox_64",
        "tloz",
        "zelda2"
    },
    "meme": {
        "duke3d",
        "metroidprime",
        "minecraft",
        "mm_recomp",
        "sotn",
        "star_fox_64",
        "tloz",
        "zelda2"
    },
    "origin": {
        "duke3d",
        "metroidprime",
        "minecraft",
        "mm_recomp",
        "sotn",
        "star_fox_64",
        "tloz",
        "zelda2"
    },
    "dw1": {
        "dw1"
    },
    "digimon world": {
        "dw1"
    },
    "digimon": {
        "dw1"
    },
    "digimon world 4": {
        "dw1"
    },
    "earthbound": {
        "earthbound"
    },
    "party system": {
        "earthbound",
        "ffmq",
        "ffta",
        "gstla",
        "kh1",
        "mlss",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "ttyd",
        "xenobladex"
    },
    "party": {
        "earthbound",
        "ffmq",
        "ffta",
        "gstla",
        "kh1",
        "mk64",
        "mlss",
        "overcooked2",
        "papermario",
        "placidplasticducksim",
        "pokemon_crystal",
        "pokemon_emerald",
        "ttyd",
        "xenobladex"
    },
    "enderlilies": {
        "enderlilies"
    },
    "ender lilies": {
        "enderlilies"
    },
    "ender": {
        "enderlilies"
    },
    "lilies": {
        "enderlilies"
    },
    "ender lilies: quietus of the knights": {
        "enderlilies"
    },
    "quietus": {
        "enderlilies"
    },
    "knights": {
        "enderlilies"
    },
    "factorio": {
        "factorio",
        "factorio_saws"
    },
    "factorio_saws": {
        "factorio_saws"
    },
    "factorio - space age without space": {
        "factorio_saws"
    },
    "space": {
        "factorio_saws"
    },
    "without": {
        "factorio_saws"
    },
    "factorio: space age": {
        "factorio_saws"
    },
    "faxanadu": {
        "faxanadu"
    },
    "nintendo entertainment system": {
        "faxanadu",
        "ff1",
        "mm3",
        "tloz",
        "zelda2"
    },
    "family computer": {
        "faxanadu",
        "ff1",
        "mm3",
        "tloz"
    },
    "family": {
        "faxanadu",
        "ff1",
        "mm3",
        "tloz",
        "zelda2"
    },
    "computer": {
        "faxanadu",
        "ff1",
        "mm3",
        "tloz",
        "zelda2"
    },
    "ff1": {
        "ff1"
    },
    "final fantasy": {
        "ff1"
    },
    "final": {
        "ff1",
        "ff4fe",
        "ffmq",
        "ffta",
        "ffvcd",
        "fnafb1"
    },
    "kids": {
        "ff1",
        "grinch",
        "kh3",
        "lego_star_wars_tcs",
        "mario_kart_double_dash",
        "minecraft",
        "mk64",
        "overcooked2",
        "placidplasticducksim",
        "pmd_eos",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "tetrisattack",
        "yoshisisland"
    },
    "ff4fe": {
        "ff4fe"
    },
    "final fantasy iv free enterprise": {
        "ff4fe"
    },
    "free": {
        "ff4fe"
    },
    "enterprise": {
        "ff4fe"
    },
    "final fantasy ii": {
        "ff4fe"
    },
    "ffmq": {
        "ffmq"
    },
    "final fantasy mystic quest": {
        "ffmq"
    },
    "mystic": {
        "ffmq"
    },
    "final fantasy: mystic quest": {
        "ffmq"
    },
    "casual": {
        "ffmq",
        "getting_over_it",
        "musedash",
        "placidplasticducksim",
        "shorthike",
        "sims4"
    },
    "ffta": {
        "ffta"
    },
    "final fantasy tactics advance": {
        "ffta"
    },
    "tactics": {
        "ffta"
    },
    "ffvcd": {
        "ffvcd"
    },
    "final fantasy v career day": {
        "ffvcd"
    },
    "v": {
        "ffvcd"
    },
    "career": {
        "ffvcd"
    },
    "day": {
        "ffvcd"
    },
    "final fantasy v": {
        "ffvcd"
    },
    "flipwitch": {
        "flipwitch"
    },
    "flipwitch forbidden sex hex": {
        "flipwitch"
    },
    "forbidden": {
        "flipwitch",
        "fm"
    },
    "sex": {
        "flipwitch"
    },
    "hex": {
        "flipwitch"
    },
    "fm": {
        "fm"
    },
    "yu-gi-oh! forbidden memories": {
        "fm"
    },
    "yu-gi-oh": {
        "fm",
        "yugioh06",
        "yugiohddm"
    },
    "memories": {
        "fm"
    },
    "fnafb1": {
        "fnafb1"
    },
    "five nights at fuckboy's": {
        "fnafb1"
    },
    "five": {
        "fnafb1"
    },
    "nights": {
        "fnafb1",
        "peggle_nights"
    },
    "at": {
        "fnafb1"
    },
    "fuckboy's": {
        "fnafb1"
    },
    "five nights at f***boy's: final mix": {
        "fnafb1"
    },
    "f***boy's": {
        "fnafb1"
    },
    "mix": {
        "fnafb1",
        "megamix"
    },
    "visual novel": {
        "fnafb1",
        "huniepop",
        "huniepop2"
    },
    "visual": {
        "fnafb1",
        "huniepop",
        "huniepop2"
    },
    "novel": {
        "fnafb1",
        "huniepop",
        "huniepop2"
    },
    "thriller": {
        "fnafb1",
        "hitman_woa",
        "oribf",
        "sm",
        "sm_map_rando"
    },
    "romance": {
        "fnafb1",
        "huniepop",
        "huniepop2",
        "sims4",
        "stardew_valley"
    },
    "frogmonster": {
        "frogmonster"
    },
    "funi_raccoon": {
        "funi_raccoon"
    },
    "funi raccoon game": {
        "funi_raccoon"
    },
    "funi": {
        "funi_raccoon"
    },
    "raccoon": {
        "funi_raccoon"
    },
    "getting_over_it": {
        "getting_over_it"
    },
    "getting over it": {
        "getting_over_it"
    },
    "getting": {
        "getting_over_it"
    },
    "it": {
        "getting_over_it"
    },
    "getting over it with bennett foddy": {
        "getting_over_it"
    },
    "with": {
        "getting_over_it"
    },
    "bennett": {
        "getting_over_it"
    },
    "foddy": {
        "getting_over_it"
    },
    "gl": {
        "gl"
    },
    "gauntlet legends": {
        "gl"
    },
    "gauntlet": {
        "gl"
    },
    "legends": {
        "gl"
    },
    "glassanimals": {
        "glassanimals"
    },
    "glass animals discography": {
        "glassanimals"
    },
    "glass": {
        "glassanimals"
    },
    "discography": {
        "glassanimals",
        "taylorswift"
    },
    "grinch": {
        "grinch"
    },
    "the grinch": {
        "grinch"
    },
    "dreamcast": {
        "grinch",
        "swr"
    },
    "gstla": {
        "gstla"
    },
    "golden sun the lost age": {
        "gstla"
    },
    "golden": {
        "gstla",
        "marioland2"
    },
    "sun": {
        "gstla"
    },
    "lost": {
        "gstla"
    },
    "golden sun: the lost age": {
        "gstla"
    },
    "battle screen": {
        "gstla",
        "mlss",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "ttyd"
    },
    "screen": {
        "gstla",
        "mlss",
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "ttyd"
    },
    "hades": {
        "hades"
    },
    "hades2rogue": {
        "hades2rogue"
    },
    "hcniko": {
        "hcniko"
    },
    "here comes niko!": {
        "hcniko"
    },
    "comes": {
        "hcniko"
    },
    "niko": {
        "hcniko"
    },
    "heretic": {
        "heretic",
        "heretic_beta"
    },
    "heretic_beta": {
        "heretic_beta"
    },
    "heretic (beta)": {
        "heretic_beta"
    },
    "hitman_woa": {
        "hitman_woa"
    },
    "hitman world of assassination": {
        "hitman_woa"
    },
    "hitman": {
        "hitman_woa"
    },
    "assassination": {
        "hitman_woa"
    },
    "stealth": {
        "hitman_woa",
        "sly1"
    },
    "steamvr": {
        "hitman_woa",
        "subnautica"
    },
    "playstation vr": {
        "hitman_woa"
    },
    "vr": {
        "hitman_woa"
    },
    "hk": {
        "hk"
    },
    "hollow knight": {
        "hk"
    },
    "hollow": {
        "hk",
        "silksong"
    },
    "knight": {
        "hk",
        "silksong"
    },
    "huniepop": {
        "huniepop",
        "huniepop2"
    },
    "hunie pop": {
        "huniepop"
    },
    "hunie": {
        "huniepop",
        "huniepop2"
    },
    "erotic": {
        "huniepop",
        "huniepop2"
    },
    "huniepop2": {
        "huniepop2"
    },
    "hunie pop 2": {
        "huniepop2"
    },
    "huniepop 2: double date": {
        "huniepop2"
    },
    "double": {
        "huniepop2",
        "mario_kart_double_dash"
    },
    "date": {
        "huniepop2"
    },
    "hylics2": {
        "hylics2"
    },
    "hylics 2": {
        "hylics2"
    },
    "hylics": {
        "hylics2"
    },
    "inscryption_beta": {
        "inscryption_beta"
    },
    "inscryption beta": {
        "inscryption_beta"
    },
    "inscryption": {
        "inscryption_beta"
    },
    "into_the_breach": {
        "into_the_breach"
    },
    "into the breach": {
        "into_the_breach"
    },
    "into": {
        "into_the_breach"
    },
    "breach": {
        "into_the_breach"
    },
    "isles_of_trials": {
        "isles_of_trials"
    },
    "isles of trials": {
        "isles_of_trials"
    },
    "isles": {
        "isles_of_trials"
    },
    "jakanddaxter": {
        "jakanddaxter"
    },
    "jak and daxter: the precursor legacy": {
        "jakanddaxter"
    },
    "jak": {
        "jakanddaxter"
    },
    "daxter": {
        "jakanddaxter"
    },
    "precursor": {
        "jakanddaxter"
    },
    "legacy": {
        "jakanddaxter",
        "mmx3",
        "quake",
        "rogue_legacy"
    },
    "jigsaw": {
        "jigsaw"
    },
    "k64": {
        "k64"
    },
    "kirby 64 - the crystal shards": {
        "k64"
    },
    "kirby": {
        "k64"
    },
    "shards": {
        "k64"
    },
    "kirby 64: the crystal shards": {
        "k64"
    },
    "kdl3": {
        "kdl3"
    },
    "kirby's dream land 3": {
        "kdl3"
    },
    "kirby's": {
        "kdl3"
    },
    "dream": {
        "kdl3"
    },
    "land": {
        "kdl3",
        "marioland2",
        "wl",
        "wl4"
    },
    "kh1": {
        "kh1"
    },
    "kingdom hearts": {
        "kh1"
    },
    "kingdom": {
        "kh1",
        "kh2",
        "kh3"
    },
    "hearts": {
        "kh1",
        "kh2",
        "kh3"
    },
    "unbeatable enemies": {
        "kh1",
        "metroidfusion",
        "papermario",
        "tmc",
        "ttyd",
        "wl4"
    },
    "unbeatable": {
        "kh1",
        "metroidfusion",
        "papermario",
        "tmc",
        "ttyd",
        "wl4"
    },
    "kh2": {
        "kh2"
    },
    "kingdom hearts 2": {
        "kh2"
    },
    "kingdom hearts ii": {
        "kh2"
    },
    "kh3": {
        "kh3"
    },
    "kingdom hearts iii": {
        "kh3"
    },
    "kingdom hearts iii + re mind": {
        "kh3"
    },
    "re": {
        "kh3"
    },
    "mind": {
        "kh3"
    },
    "kindergarten_2": {
        "kindergarten_2"
    },
    "kindergarten 2": {
        "kindergarten_2"
    },
    "kindergarten": {
        "kindergarten_2"
    },
    "ladx": {
        "ladx"
    },
    "links awakening dx": {
        "ladx"
    },
    "links": {
        "ladx",
        "ladx_beta"
    },
    "awakening": {
        "ladx",
        "ladx_beta",
        "phoa"
    },
    "dx": {
        "ladx",
        "ladx_beta",
        "sadx"
    },
    "the legend of zelda: link's awakening dx": {
        "ladx"
    },
    "link's": {
        "ladx",
        "ladx_beta"
    },
    "game boy color": {
        "ladx",
        "pokemon_crystal",
        "tloz_ooa",
        "tloz_oos"
    },
    "color": {
        "ladx",
        "pokemon_crystal",
        "tloz_ooa",
        "tloz_oos"
    },
    "ladx_beta": {
        "ladx_beta"
    },
    "links awakening dx beta": {
        "ladx_beta"
    },
    "the legend of zelda: link's awakening": {
        "ladx_beta"
    },
    "game boy": {
        "ladx_beta",
        "marioland2",
        "mm2",
        "pokemon_rb",
        "wl"
    },
    "landstalker": {
        "landstalker"
    },
    "landstalker - the treasures of king nole": {
        "landstalker"
    },
    "treasures": {
        "landstalker"
    },
    "king": {
        "landstalker"
    },
    "nole": {
        "landstalker"
    },
    "sega mega drive/genesis": {
        "landstalker"
    },
    "sega": {
        "landstalker",
        "quake",
        "srb2",
        "zillion"
    },
    "mega": {
        "landstalker",
        "megamix",
        "mm2",
        "mm3",
        "mmbn3",
        "mmx3",
        "mmzero3",
        "wario_ware_inc"
    },
    "drive/genesis": {
        "landstalker"
    },
    "lego_star_wars_tcs": {
        "lego_star_wars_tcs"
    },
    "lego star wars: the complete saga": {
        "lego_star_wars_tcs"
    },
    "lego": {
        "lego_star_wars_tcs"
    },
    "star": {
        "lego_star_wars_tcs",
        "star_fox_64",
        "swr"
    },
    "wars": {
        "lego_star_wars_tcs",
        "swr"
    },
    "complete": {
        "lego_star_wars_tcs"
    },
    "saga": {
        "lego_star_wars_tcs",
        "mlss"
    },
    "lethal_company": {
        "lethal_company"
    },
    "lethal company": {
        "lethal_company"
    },
    "lethal": {
        "lethal_company"
    },
    "company": {
        "lethal_company"
    },
    "lingo": {
        "lingo"
    },
    "lufia2ac": {
        "lufia2ac"
    },
    "lufia ii ancient cave": {
        "lufia2ac"
    },
    "lufia": {
        "lufia2ac"
    },
    "ancient": {
        "lufia2ac"
    },
    "cave": {
        "lufia2ac"
    },
    "lufia ii: rise of the sinistrals": {
        "lufia2ac"
    },
    "rise": {
        "lufia2ac"
    },
    "sinistrals": {
        "lufia2ac"
    },
    "luigismansion": {
        "luigismansion"
    },
    "luigi's mansion": {
        "luigismansion"
    },
    "luigi's": {
        "luigismansion"
    },
    "mansion": {
        "luigismansion"
    },
    "lunacid": {
        "lunacid"
    },
    "madou": {
        "madou"
    },
    "madou monogatari hanamaru daiyouchienji": {
        "madou"
    },
    "monogatari": {
        "madou"
    },
    "hanamaru": {
        "madou"
    },
    "daiyouchienji": {
        "madou"
    },
    "madou monogatari: hanamaru daiyouchienji": {
        "madou"
    },
    "mario_kart_double_dash": {
        "mario_kart_double_dash"
    },
    "mario kart double dash": {
        "mario_kart_double_dash"
    },
    "mario": {
        "mario_kart_double_dash",
        "marioland2",
        "mk64",
        "mlss",
        "papermario",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sms",
        "ttyd",
        "waffles",
        "wl",
        "yoshisisland"
    },
    "kart": {
        "mario_kart_double_dash",
        "mk64"
    },
    "dash": {
        "mario_kart_double_dash",
        "musedash"
    },
    "mario kart: double dash!!": {
        "mario_kart_double_dash"
    },
    "marioland2": {
        "marioland2"
    },
    "super mario land 2": {
        "marioland2"
    },
    "super mario land 2: 6 golden coins": {
        "marioland2"
    },
    "6": {
        "marioland2"
    },
    "coins": {
        "marioland2"
    },
    "turtle": {
        "marioland2",
        "mk64",
        "mlss",
        "papermario",
        "sly1",
        "sms",
        "ttyd"
    },
    "megamix": {
        "megamix"
    },
    "hatsune miku project diva mega mix+": {
        "megamix"
    },
    "hatsune": {
        "megamix"
    },
    "miku": {
        "megamix"
    },
    "diva": {
        "megamix"
    },
    "hatsune miku: project diva mega mix": {
        "megamix"
    },
    "super smash bros. melee": {
        "melee"
    },
    "smash": {
        "melee"
    },
    "bros": {
        "melee"
    },
    "fighting": {
        "melee"
    },
    "meritous": {
        "meritous"
    },
    "messenger": {
        "messenger"
    },
    "the messenger": {
        "messenger"
    },
    "metroidfusion": {
        "metroidfusion"
    },
    "metroid fusion": {
        "metroidfusion"
    },
    "metroid": {
        "metroidfusion",
        "metroidprime",
        "mzm",
        "sm",
        "sm_map_rando",
        "smz3"
    },
    "fusion": {
        "metroidfusion"
    },
    "countdown timer": {
        "metroidfusion",
        "metroidprime",
        "mzm",
        "oot",
        "rogue_legacy",
        "simpsonshitnrun",
        "sm",
        "sm_map_rando",
        "tloz_ph",
        "tmc",
        "wario_ware_inc",
        "wl4"
    },
    "countdown": {
        "metroidfusion",
        "metroidprime",
        "mzm",
        "oot",
        "rogue_legacy",
        "simpsonshitnrun",
        "sm",
        "sm_map_rando",
        "tloz_ph",
        "tmc",
        "wario_ware_inc",
        "wl4"
    },
    "timer": {
        "metroidfusion",
        "metroidprime",
        "mzm",
        "oot",
        "rogue_legacy",
        "simpsonshitnrun",
        "sm",
        "sm_map_rando",
        "tloz_ph",
        "tmc",
        "wario_ware_inc",
        "wl4"
    },
    "time limit": {
        "metroidfusion",
        "metroidprime",
        "outer_wilds",
        "rogue_legacy",
        "ror1",
        "shorthike",
        "simpsonshitnrun",
        "sm",
        "sm_map_rando",
        "sms",
        "tloz_ph",
        "tmc",
        "wario_ware_inc",
        "witness",
        "wl4"
    },
    "limit": {
        "metroidfusion",
        "metroidprime",
        "outer_wilds",
        "rogue_legacy",
        "ror1",
        "shorthike",
        "simpsonshitnrun",
        "sm",
        "sm_map_rando",
        "sms",
        "tloz_ph",
        "tmc",
        "wario_ware_inc",
        "witness",
        "wl4"
    },
    "isolation": {
        "metroidfusion",
        "metroidprime",
        "mzm",
        "sm",
        "sm_map_rando",
        "sotn"
    },
    "metroidprime": {
        "metroidprime"
    },
    "metroid prime": {
        "metroidprime"
    },
    "prime": {
        "metroidprime"
    },
    "auto-aim": {
        "metroidprime",
        "mm_recomp",
        "oot",
        "quake",
        "rac3",
        "rac_size_matters",
        "ss",
        "tww"
    },
    "linear gameplay": {
        "metroidprime",
        "portal2",
        "sm64ex",
        "sm64hacks",
        "sms",
        "ttyd"
    },
    "linear": {
        "metroidprime",
        "portal2",
        "sm64ex",
        "sm64hacks",
        "sms",
        "ttyd"
    },
    "minecraft": {
        "minecraft"
    },
    "minecraft: java edition": {
        "minecraft"
    },
    "java": {
        "minecraft"
    },
    "virtual reality": {
        "minecraft",
        "subnautica"
    },
    "virtual": {
        "minecraft",
        "subnautica"
    },
    "reality": {
        "minecraft",
        "subnautica"
    },
    "mk64": {
        "mk64"
    },
    "mario kart 64": {
        "mk64"
    },
    "mlss": {
        "mlss"
    },
    "mario & luigi superstar saga": {
        "mlss"
    },
    "luigi": {
        "mlss"
    },
    "superstar": {
        "mlss"
    },
    "mario & luigi: superstar saga": {
        "mlss"
    },
    "mm2": {
        "mm2"
    },
    "mega man 2": {
        "mm2"
    },
    "man": {
        "mm2",
        "mm3",
        "mmbn3",
        "mmx3",
        "mmzero3"
    },
    "mega man ii": {
        "mm2"
    },
    "mm3": {
        "mm3"
    },
    "mega man 3": {
        "mm3"
    },
    "mm_recomp": {
        "mm_recomp"
    },
    "majora's mask recompiled": {
        "mm_recomp"
    },
    "majora's": {
        "mm_recomp"
    },
    "mask": {
        "mm_recomp"
    },
    "recompiled": {
        "mm_recomp"
    },
    "the legend of zelda: majora's mask": {
        "mm_recomp"
    },
    "64dd": {
        "mm_recomp",
        "oot",
        "pokemon_snap"
    },
    "mmbn3": {
        "mmbn3"
    },
    "megaman battle network 3": {
        "mmbn3"
    },
    "megaman": {
        "mmbn3"
    },
    "network": {
        "mmbn3"
    },
    "mega man battle network 3 blue": {
        "mmbn3"
    },
    "blue": {
        "mmbn3",
        "pokemon_rb"
    },
    "mmx3": {
        "mmx3"
    },
    "mega man x3": {
        "mmx3"
    },
    "x3": {
        "mmx3"
    },
    "legacy mobile device": {
        "mmx3",
        "quake"
    },
    "device": {
        "mmx3",
        "quake"
    },
    "mmzero3": {
        "mmzero3"
    },
    "mega man zero 3": {
        "mmzero3"
    },
    "zero": {
        "mmzero3",
        "mzm"
    },
    "momodoramoonlitfarewell": {
        "momodoramoonlitfarewell"
    },
    "momodora moonlit farewell": {
        "momodoramoonlitfarewell"
    },
    "momodora": {
        "momodoramoonlitfarewell"
    },
    "moonlit": {
        "momodoramoonlitfarewell"
    },
    "farewell": {
        "momodoramoonlitfarewell"
    },
    "momodora: moonlit farewell": {
        "momodoramoonlitfarewell"
    },
    "monster_sanctuary": {
        "monster_sanctuary"
    },
    "monster sanctuary": {
        "monster_sanctuary"
    },
    "monster": {
        "monster_sanctuary"
    },
    "sanctuary": {
        "monster_sanctuary"
    },
    "musedash": {
        "musedash"
    },
    "muse dash": {
        "musedash"
    },
    "muse": {
        "musedash"
    },
    "mzm": {
        "mzm"
    },
    "metroid: zero mission": {
        "mzm"
    },
    "mission": {
        "mzm"
    },
    "nine_sols": {
        "nine_sols"
    },
    "nine sols": {
        "nine_sols"
    },
    "nine": {
        "nine_sols"
    },
    "sols": {
        "nine_sols"
    },
    "noita": {
        "noita"
    },
    "oot": {
        "oot"
    },
    "ocarina of time": {
        "oot"
    },
    "ocarina": {
        "oot"
    },
    "the legend of zelda: ocarina of time": {
        "oot"
    },
    "openrct2": {
        "openrct2"
    },
    "business": {
        "openrct2",
        "powerwashsimulator",
        "stardew_valley"
    },
    "ori_wotw": {
        "ori_wotw"
    },
    "ori and the will of the wisps": {
        "ori_wotw"
    },
    "ori": {
        "ori_wotw",
        "oribf"
    },
    "will": {
        "ori_wotw"
    },
    "wisps": {
        "ori_wotw"
    },
    "oribf": {
        "oribf"
    },
    "ori and the blind forest": {
        "oribf"
    },
    "blind": {
        "oribf"
    },
    "osrs": {
        "osrs"
    },
    "old school runescape": {
        "osrs"
    },
    "old": {
        "osrs"
    },
    "school": {
        "osrs"
    },
    "runescape": {
        "osrs"
    },
    "osu": {
        "osu"
    },
    "osu!": {
        "osu"
    },
    "auditory": {
        "osu",
        "rotn"
    },
    "outer_wilds": {
        "outer_wilds"
    },
    "outer wilds": {
        "outer_wilds"
    },
    "outer": {
        "outer_wilds"
    },
    "wilds": {
        "outer_wilds"
    },
    "overcooked2": {
        "overcooked2"
    },
    "overcooked! 2": {
        "overcooked2"
    },
    "overcooked": {
        "overcooked2"
    },
    "paint": {
        "paint"
    },
    "papermario": {
        "papermario"
    },
    "paper mario": {
        "papermario"
    },
    "paper": {
        "papermario",
        "ttyd"
    },
    "gambling": {
        "papermario",
        "pokemon_crystal",
        "pokemon_emerald",
        "rogue_legacy",
        "schedule_i",
        "tmc"
    },
    "peak": {
        "peak"
    },
    "peaks_of_yore": {
        "peaks_of_yore"
    },
    "peaks of yore": {
        "peaks_of_yore"
    },
    "peaks": {
        "peaks_of_yore"
    },
    "yore": {
        "peaks_of_yore"
    },
    "peggle_deluxe": {
        "peggle_deluxe"
    },
    "peggle deluxe": {
        "peggle_deluxe"
    },
    "peggle": {
        "peggle_deluxe",
        "peggle_nights"
    },
    "deluxe": {
        "peggle_deluxe"
    },
    "peggle_nights": {
        "peggle_nights"
    },
    "peggle nights": {
        "peggle_nights"
    },
    "phoa": {
        "phoa"
    },
    "phoenotopia: awakening": {
        "phoa"
    },
    "phoenotopia": {
        "phoa"
    },
    "pikuniku": {
        "pikuniku"
    },
    "pinball_fx3": {
        "pinball_fx3"
    },
    "pinball fx3": {
        "pinball_fx3"
    },
    "pinball": {
        "pinball_fx3"
    },
    "fx3": {
        "pinball_fx3"
    },
    "placidplasticducksim": {
        "placidplasticducksim"
    },
    "placid plastic duck simulator": {
        "placidplasticducksim"
    },
    "placid": {
        "placidplasticducksim"
    },
    "plastic": {
        "placidplasticducksim"
    },
    "duck": {
        "placidplasticducksim"
    },
    "pmd_eos": {
        "pmd_eos"
    },
    "pokemon mystery dungeon explorers of sky": {
        "pmd_eos"
    },
    "pokemon": {
        "pmd_eos",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "pokemon_snap"
    },
    "dungeon": {
        "pmd_eos",
        "yugiohddm"
    },
    "explorers": {
        "pmd_eos"
    },
    "sky": {
        "pmd_eos"
    },
    "pok\u00e9mon mystery dungeon: explorers of sky": {
        "pmd_eos"
    },
    "pok\u00e9mon": {
        "pmd_eos",
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb",
        "pokemon_snap"
    },
    "poe": {
        "poe"
    },
    "path of exile": {
        "poe"
    },
    "path": {
        "poe"
    },
    "exile": {
        "poe"
    },
    "pokemon_crystal": {
        "pokemon_crystal"
    },
    "pokemon crystal": {
        "pokemon_crystal"
    },
    "pok\u00e9mon crystal version": {
        "pokemon_crystal"
    },
    "version": {
        "pokemon_crystal",
        "pokemon_emerald",
        "pokemon_frlg",
        "pokemon_rb"
    },
    "pokemon_emerald": {
        "pokemon_emerald"
    },
    "pokemon emerald": {
        "pokemon_emerald"
    },
    "emerald": {
        "pokemon_emerald"
    },
    "pok\u00e9mon emerald version": {
        "pokemon_emerald"
    },
    "pokemon_frlg": {
        "pokemon_frlg"
    },
    "pokemon firered and leafgreen": {
        "pokemon_frlg"
    },
    "firered": {
        "pokemon_frlg"
    },
    "leafgreen": {
        "pokemon_frlg"
    },
    "pok\u00e9mon leafgreen version": {
        "pokemon_frlg"
    },
    "pokemon_rb": {
        "pokemon_rb"
    },
    "pokemon red and blue": {
        "pokemon_rb"
    },
    "red": {
        "pokemon_rb"
    },
    "pok\u00e9mon red version": {
        "pokemon_rb"
    },
    "pokemon_snap": {
        "pokemon_snap"
    },
    "pokemon snap": {
        "pokemon_snap"
    },
    "snap": {
        "pokemon_snap"
    },
    "pok\u00e9mon snap": {
        "pokemon_snap"
    },
    "portal2": {
        "portal2"
    },
    "portal 2": {
        "portal2"
    },
    "portal": {
        "portal2"
    },
    "powerwashsimulator": {
        "powerwashsimulator"
    },
    "powerwash simulator": {
        "powerwashsimulator"
    },
    "powerwash": {
        "powerwashsimulator"
    },
    "pseudoregalia": {
        "pseudoregalia"
    },
    "pseudoregalia: jam ver.": {
        "pseudoregalia"
    },
    "jam": {
        "pseudoregalia"
    },
    "ver": {
        "pseudoregalia"
    },
    "quake": {
        "quake"
    },
    "quake 1": {
        "quake"
    },
    "1": {
        "quake"
    },
    "zeebo": {
        "quake"
    },
    "sega saturn": {
        "quake"
    },
    "saturn": {
        "quake"
    },
    "amiga": {
        "quake"
    },
    "rabi_ribi": {
        "rabi_ribi"
    },
    "rabi-ribi": {
        "rabi_ribi"
    },
    "playstation vita": {
        "rabi_ribi",
        "rogue_legacy",
        "ror1",
        "stardew_valley",
        "terraria",
        "timespinner",
        "undertale",
        "undertale_beta",
        "v6"
    },
    "vita": {
        "rabi_ribi",
        "rogue_legacy",
        "ror1",
        "stardew_valley",
        "terraria",
        "timespinner",
        "undertale",
        "undertale_beta",
        "v6"
    },
    "rabbit": {
        "rabi_ribi",
        "sm64ex",
        "sm64hacks",
        "smo",
        "sonic_heroes",
        "terraria",
        "tloz_ooa"
    },
    "rac2": {
        "rac2"
    },
    "ratchet & clank 2": {
        "rac2"
    },
    "ratchet": {
        "rac2",
        "rac3",
        "rac_size_matters"
    },
    "clank": {
        "rac2",
        "rac3",
        "rac_size_matters"
    },
    "ratchet & clank: going commando": {
        "rac2"
    },
    "going": {
        "rac2"
    },
    "commando": {
        "rac2"
    },
    "rac3": {
        "rac3"
    },
    "ratchet and clank 3": {
        "rac3"
    },
    "ratchet & clank: up your arsenal": {
        "rac3"
    },
    "your": {
        "rac3"
    },
    "arsenal": {
        "rac3"
    },
    "rac_odd_couple": {
        "rac_odd_couple"
    },
    "rac_size_matters": {
        "rac_size_matters"
    },
    "ratchet & clank: size matters": {
        "rac_size_matters"
    },
    "size": {
        "rac_size_matters"
    },
    "matters": {
        "rac_size_matters"
    },
    "raft": {
        "raft"
    },
    "refunct": {
        "refunct"
    },
    "residentevil2remake": {
        "residentevil2remake"
    },
    "resident evil 2 remake": {
        "residentevil2remake"
    },
    "resident": {
        "residentevil2remake",
        "residentevil3remake"
    },
    "evil": {
        "residentevil2remake",
        "residentevil3remake"
    },
    "remake": {
        "residentevil2remake",
        "residentevil3remake"
    },
    "resident evil 2": {
        "residentevil2remake"
    },
    "residentevil3remake": {
        "residentevil3remake"
    },
    "resident evil 3 remake": {
        "residentevil3remake"
    },
    "resident evil 3": {
        "residentevil3remake"
    },
    "rimworld": {
        "rimworld"
    },
    "rogue_legacy": {
        "rogue_legacy"
    },
    "rogue legacy": {
        "rogue_legacy"
    },
    "rogue": {
        "rogue_legacy"
    },
    "ror1": {
        "ror1"
    },
    "risk of rain": {
        "ror1"
    },
    "risk": {
        "ror1",
        "ror2"
    },
    "rain": {
        "ror1",
        "ror2"
    },
    "ror2": {
        "ror2"
    },
    "risk of rain 2": {
        "ror2"
    },
    "rotn": {
        "rotn"
    },
    "rift of the necrodancer": {
        "rotn"
    },
    "rift": {
        "rotn",
        "subnautica"
    },
    "necrodancer": {
        "rotn"
    },
    "sadx": {
        "sadx"
    },
    "sonic adventure dx": {
        "sadx"
    },
    "sonic": {
        "sadx",
        "sonic_heroes",
        "srb2"
    },
    "sonic adventure: sonic adventure dx upgrade": {
        "sadx"
    },
    "upgrade": {
        "sadx"
    },
    "satisfactory": {
        "satisfactory"
    },
    "saving_princess": {
        "saving_princess"
    },
    "saving princess": {
        "saving_princess"
    },
    "sc2": {
        "sc2"
    },
    "starcraft 2": {
        "sc2"
    },
    "starcraft": {
        "sc2"
    },
    "starcraft ii: wings of liberty": {
        "sc2"
    },
    "wings": {
        "sc2"
    },
    "liberty": {
        "sc2"
    },
    "warfare": {
        "sc2",
        "wargroove",
        "wargroove2"
    },
    "schedule_i": {
        "schedule_i"
    },
    "schedule i": {
        "schedule_i"
    },
    "schedule": {
        "schedule_i"
    },
    "i": {
        "schedule_i",
        "swr"
    },
    "shapez": {
        "shapez"
    },
    "shivers": {
        "shivers"
    },
    "point-and-click": {
        "shivers",
        "zork_grand_inquisitor"
    },
    "shorthike": {
        "shorthike"
    },
    "a short hike": {
        "shorthike"
    },
    "short": {
        "shorthike"
    },
    "hike": {
        "shorthike"
    },
    "silksong": {
        "silksong"
    },
    "hollow knight: silksong": {
        "silksong"
    },
    "simpsonshitnrun": {
        "simpsonshitnrun"
    },
    "simpsons hit and run": {
        "simpsonshitnrun"
    },
    "simpsons": {
        "simpsonshitnrun"
    },
    "hit": {
        "simpsonshitnrun"
    },
    "the simpsons: hit & run": {
        "simpsonshitnrun"
    },
    "sims4": {
        "sims4"
    },
    "the sims 4": {
        "sims4"
    },
    "sims": {
        "sims4"
    },
    "skul": {
        "skul"
    },
    "skul: the hero slayer": {
        "skul"
    },
    "hero": {
        "skul"
    },
    "slayer": {
        "skul"
    },
    "slime_rancher": {
        "slime_rancher"
    },
    "slime rancher": {
        "slime_rancher"
    },
    "slime": {
        "slime_rancher"
    },
    "rancher": {
        "slime_rancher"
    },
    "sly1": {
        "sly1"
    },
    "sly cooper and the thievius raccoonus": {
        "sly1"
    },
    "sly": {
        "sly1"
    },
    "cooper": {
        "sly1"
    },
    "thievius": {
        "sly1"
    },
    "raccoonus": {
        "sly1"
    },
    "sm": {
        "sm"
    },
    "super metroid": {
        "sm",
        "sm_map_rando"
    },
    "sm64ex": {
        "sm64ex"
    },
    "super mario 64": {
        "sm64ex",
        "sm64hacks"
    },
    "sm64hacks": {
        "sm64hacks"
    },
    "sm64 romhack": {
        "sm64hacks"
    },
    "sm64": {
        "sm64hacks"
    },
    "romhack": {
        "sm64hacks"
    },
    "sm_map_rando": {
        "sm_map_rando"
    },
    "super metroid map rando": {
        "sm_map_rando"
    },
    "rando": {
        "sm_map_rando"
    },
    "smo": {
        "smo"
    },
    "super mario odyssey": {
        "smo"
    },
    "odyssey": {
        "smo"
    },
    "sms": {
        "sms"
    },
    "super mario sunshine": {
        "sms"
    },
    "sunshine": {
        "sms"
    },
    "smz3": {
        "smz3"
    },
    "super metroid and a link to the past crossover randomizer": {
        "smz3"
    },
    "crossover": {
        "smz3"
    },
    "randomizer": {
        "smz3"
    },
    "soe": {
        "soe"
    },
    "secret of evermore": {
        "soe"
    },
    "evermore": {
        "soe"
    },
    "sonic_heroes": {
        "sonic_heroes"
    },
    "sonic heroes": {
        "sonic_heroes"
    },
    "heroes": {
        "sonic_heroes"
    },
    "sotn": {
        "sotn"
    },
    "symphony of the night": {
        "sotn"
    },
    "symphony": {
        "sotn"
    },
    "night": {
        "sotn"
    },
    "castlevania: symphony of the night": {
        "sotn"
    },
    "spire": {
        "spire"
    },
    "slay the spire": {
        "spire"
    },
    "slay": {
        "spire"
    },
    "slay the spire ii": {
        "spire"
    },
    "spyro3": {
        "spyro3"
    },
    "spyro 3": {
        "spyro3"
    },
    "spyro": {
        "spyro3"
    },
    "spyro: year of the dragon": {
        "spyro3"
    },
    "year": {
        "spyro3"
    },
    "dragon": {
        "spyro3"
    },
    "srb2": {
        "srb2"
    },
    "sonic robo blast 2": {
        "srb2"
    },
    "robo": {
        "srb2"
    },
    "blast": {
        "srb2"
    },
    "sega 32x": {
        "srb2"
    },
    "32x": {
        "srb2"
    },
    "ss": {
        "ss"
    },
    "skyward sword": {
        "ss"
    },
    "skyward": {
        "ss"
    },
    "the legend of zelda: skyward sword": {
        "ss"
    },
    "star_fox_64": {
        "star_fox_64"
    },
    "star fox 64": {
        "star_fox_64"
    },
    "fox": {
        "star_fox_64"
    },
    "stardew_valley": {
        "stardew_valley"
    },
    "stardew valley": {
        "stardew_valley"
    },
    "stardew": {
        "stardew_valley"
    },
    "valley": {
        "stardew_valley"
    },
    "subnautica": {
        "subnautica"
    },
    "oculus rift": {
        "subnautica"
    },
    "oculus": {
        "subnautica"
    },
    "swr": {
        "swr"
    },
    "star wars episode i racer": {
        "swr"
    },
    "episode": {
        "swr"
    },
    "racer": {
        "swr"
    },
    "star wars: episode i - racer": {
        "swr"
    },
    "taylorswift": {
        "taylorswift"
    },
    "taylor swift discography": {
        "taylorswift"
    },
    "taylor": {
        "taylorswift"
    },
    "swift": {
        "taylorswift"
    },
    "tboir": {
        "tboir"
    },
    "the binding of isaac repentance": {
        "tboir"
    },
    "binding": {
        "tboir"
    },
    "isaac": {
        "tboir"
    },
    "repentance": {
        "tboir"
    },
    "the binding of isaac: repentance": {
        "tboir"
    },
    "terraria": {
        "terraria"
    },
    "windows phone": {
        "terraria"
    },
    "phone": {
        "terraria"
    },
    "tetrisattack": {
        "tetrisattack"
    },
    "tetris attack": {
        "tetrisattack"
    },
    "tetris": {
        "tetrisattack"
    },
    "attack": {
        "tetrisattack"
    },
    "timespinner": {
        "timespinner"
    },
    "tloz": {
        "tloz"
    },
    "the legend of zelda": {
        "tloz"
    },
    "family computer disk system": {
        "tloz",
        "zelda2"
    },
    "disk": {
        "tloz",
        "zelda2"
    },
    "tloz_ooa": {
        "tloz_ooa"
    },
    "the legend of zelda - oracle of ages": {
        "tloz_ooa"
    },
    "oracle": {
        "tloz_ooa",
        "tloz_oos"
    },
    "ages": {
        "tloz_ooa"
    },
    "the legend of zelda: oracle of ages": {
        "tloz_ooa"
    },
    "tloz_oos": {
        "tloz_oos"
    },
    "the legend of zelda - oracle of seasons": {
        "tloz_oos"
    },
    "seasons": {
        "tloz_oos"
    },
    "the legend of zelda: oracle of seasons": {
        "tloz_oos"
    },
    "tloz_ph": {
        "tloz_ph"
    },
    "the legend of zelda - phantom hourglass": {
        "tloz_ph"
    },
    "phantom": {
        "tloz_ph"
    },
    "hourglass": {
        "tloz_ph"
    },
    "the legend of zelda: phantom hourglass": {
        "tloz_ph"
    },
    "tloz_st": {
        "tloz_st"
    },
    "spirit tracks": {
        "tloz_st"
    },
    "spirit": {
        "tloz_st"
    },
    "tracks": {
        "tloz_st"
    },
    "the legend of zelda: spirit tracks": {
        "tloz_st"
    },
    "tmc": {
        "tmc"
    },
    "the minish cap": {
        "tmc"
    },
    "minish": {
        "tmc"
    },
    "cap": {
        "tmc"
    },
    "the legend of zelda: the minish cap": {
        "tmc"
    },
    "toontown": {
        "toontown"
    },
    "toontown online": {
        "toontown"
    },
    "online": {
        "toontown"
    },
    "tracker": {
        "tracker",
        "tracker_addons"
    },
    "universal tracker": {
        "tracker"
    },
    "universal": {
        "tracker",
        "tracker_addons"
    },
    "tracker_addons": {
        "tracker_addons"
    },
    "universal tracker addons": {
        "tracker_addons"
    },
    "addons": {
        "tracker_addons"
    },
    "trackmania": {
        "trackmania"
    },
    "ttyd": {
        "ttyd"
    },
    "paper mario: the thousand-year door": {
        "ttyd"
    },
    "thousand-year": {
        "ttyd"
    },
    "door": {
        "ttyd"
    },
    "tunic": {
        "tunic"
    },
    "twilight_princess": {
        "twilight_princess"
    },
    "twilight princess": {
        "twilight_princess"
    },
    "twilight": {
        "twilight_princess"
    },
    "the legend of zelda: twilight princess": {
        "twilight_princess"
    },
    "tww": {
        "tww"
    },
    "the wind waker": {
        "tww"
    },
    "wind": {
        "tww"
    },
    "waker": {
        "tww"
    },
    "the legend of zelda: the wind waker": {
        "tww"
    },
    "tyrian": {
        "tyrian"
    },
    "tyrian 2000": {
        "tyrian"
    },
    "2000": {
        "tyrian"
    },
    "ucg": {
        "ucg"
    },
    "uncanny cat golf": {
        "ucg"
    },
    "uncanny": {
        "ucg"
    },
    "golf": {
        "ucg"
    },
    "ufo50": {
        "ufo50"
    },
    "ufo 50": {
        "ufo50"
    },
    "ufo": {
        "ufo50"
    },
    "50": {
        "ufo50"
    },
    "ultrakill": {
        "ultrakill"
    },
    "undertale": {
        "undertale",
        "undertale_beta"
    },
    "undertale_beta": {
        "undertale_beta"
    },
    "undertale beta": {
        "undertale_beta"
    },
    "v6": {
        "v6"
    },
    "vvvvvv": {
        "v6"
    },
    "ouya": {
        "v6"
    },
    "vampire_survivors": {
        "vampire_survivors"
    },
    "vampire survivors": {
        "vampire_survivors"
    },
    "vampire": {
        "vampire_survivors"
    },
    "survivors": {
        "vampire_survivors"
    },
    "waffles": {
        "waffles"
    },
    "smw: spicy mycena waffles": {
        "waffles"
    },
    "smw": {
        "waffles"
    },
    "spicy": {
        "waffles"
    },
    "mycena": {
        "waffles"
    },
    "super mario world": {
        "waffles"
    },
    "wargroove": {
        "wargroove",
        "wargroove2"
    },
    "wargroove2": {
        "wargroove2"
    },
    "wargroove 2": {
        "wargroove2"
    },
    "wario_ware_inc": {
        "wario_ware_inc"
    },
    "warioware, inc. - mega microgame$!": {
        "wario_ware_inc"
    },
    "warioware": {
        "wario_ware_inc"
    },
    "inc": {
        "wario_ware_inc"
    },
    "microgame": {
        "wario_ware_inc"
    },
    "warioware, inc.: mega microgame$!": {
        "wario_ware_inc"
    },
    "witness": {
        "witness"
    },
    "the witness": {
        "witness"
    },
    "wl": {
        "wl"
    },
    "wario land": {
        "wl"
    },
    "wario": {
        "wl",
        "wl4"
    },
    "wario land: super mario land 3": {
        "wl"
    },
    "wl4": {
        "wl4"
    },
    "wario land 4": {
        "wl4"
    },
    "wordipelago": {
        "wordipelago"
    },
    "xenobladex": {
        "xenobladex"
    },
    "xenoblade x": {
        "xenobladex"
    },
    "xenoblade": {
        "xenobladex"
    },
    "x": {
        "xenobladex"
    },
    "xenoblade chronicles x": {
        "xenobladex"
    },
    "chronicles": {
        "xenobladex"
    },
    "yachtdice": {
        "yachtdice"
    },
    "yacht dice": {
        "yachtdice"
    },
    "yacht": {
        "yachtdice"
    },
    "dice": {
        "yachtdice",
        "yugiohddm"
    },
    "yellowtaxi": {
        "yellowtaxi"
    },
    "yellow taxi goes vroom": {
        "yellowtaxi"
    },
    "yellow": {
        "yellowtaxi"
    },
    "taxi": {
        "yellowtaxi"
    },
    "goes": {
        "yellowtaxi"
    },
    "vroom": {
        "yellowtaxi"
    },
    "yoshisisland": {
        "yoshisisland"
    },
    "yoshi's island": {
        "yoshisisland"
    },
    "yoshi's": {
        "yoshisisland"
    },
    "island": {
        "yoshisisland"
    },
    "super mario world 2: yoshi's island": {
        "yoshisisland"
    },
    "yugioh06": {
        "yugioh06"
    },
    "yu-gi-oh! 2006": {
        "yugioh06"
    },
    "2006": {
        "yugioh06"
    },
    "yu-gi-oh! ultimate masters: world championship tournament 2006": {
        "yugioh06"
    },
    "ultimate": {
        "yugioh06"
    },
    "masters": {
        "yugioh06"
    },
    "championship": {
        "yugioh06"
    },
    "tournament": {
        "yugioh06"
    },
    "yugiohddm": {
        "yugiohddm"
    },
    "yu-gi-oh! dungeon dice monsters": {
        "yugiohddm"
    },
    "zelda2": {
        "zelda2"
    },
    "zelda ii: the adventure of link": {
        "zelda2"
    },
    "zillion": {
        "zillion"
    },
    "sega master system/mark iii": {
        "zillion"
    },
    "master": {
        "zillion"
    },
    "system/mark": {
        "zillion"
    },
    "zork_grand_inquisitor": {
        "zork_grand_inquisitor"
    },
    "zork grand inquisitor": {
        "zork_grand_inquisitor"
    },
    "zork": {
        "zork_grand_inquisitor"
    },
    "grand": {
        "zork_grand_inquisitor"
    },
    "inquisitor": {
        "zork_grand_inquisitor"
    },
    "zork: grand inquisitor": {
        "zork_grand_inquisitor"
    }
}  # type: ignore  # noqa: F821

class _GameIndexClass(object):
    """
    Pre-generated search index for games. This index is built separately via a tool and contains the basic
    game information for each game within the specified rating category.
    
    Attributes:
        _game_names: Dictionary with game names as keys and module names as values
        _search_index: Dictionary with search terms as keys and sets of module names as values
        _games: Dictionary with module names as keys and all available game data as values
    """
    _instance: '_GameIndexClass' = None
    _initialized: bool = False

    def __new__(cls, *args, **kwargs):
        if cls._initialized:
            return cls._instance
        else:
            cls._instance = super().__new__(cls)
            return cls._instance

    def __init__(self, *args, **kwargs):
        if self._initialized:
            return
        self._initialized = True
        self._game_names = GAMES_NAMES
        self._search_index = SEARCH_INDEX
        self._games = GAMES_DATA
        self._module_to_name = {module: name for name, module in self._game_names.items()}

    @property
    def game_names(self) -> dict:
        return self._game_names
    @game_names.setter
    def game_names(self, item: tuple[str, str]) -> None:
        key, value = item
        self._game_names[key] = value

    @property
    def search_index(self) -> dict:
        return self._search_index
    @search_index.setter
    def search_index(self, item: tuple[str, str]) -> None:
        key, value = item
        if key in self._search_index:
            self._search_index[key].add(value)
        else:
            self._search_index[key] = {value}

    @property
    def games(self) -> dict:
        return self._games
    @games.setter
    def games(self, item: tuple[str, dict]) -> None:
        key, value = item
        self._games[key] = value

    def search(self, query: str) -> dict:
        """
        Search for games matching the query.
        
        Args:
            query: The search query string
            
        Returns:
            Dictionary of matching games
        """
        if not query:
            return {}
            
        query_terms = query.lower().split()
        matching_games = None
        
        # First try exact matches from the search index (AND logic - all terms must match)
        exact_match_sets = []
        for term in query_terms:
            try:
                exact_match_sets.append(self.search_index[term])
            except KeyError:
                pass
        
        if exact_match_sets:
            # Intersect all sets to find games matching all terms
            matching_games = exact_match_sets[0].copy()
            for match_set in exact_match_sets[1:]:
                matching_games &= match_set
        
        # If no exact matches or we want to include partial matches, search index keys
        if not matching_games or len(matching_games) == 0:
            partial_match_games = set()
            # Use set view of search_index keys for efficient iteration
            index_keys = self.search_index.keys()
            
            for term in query_terms:
                # Find all indexed terms that contain this query term as a substring
                for indexed_term in index_keys:
                    if term in indexed_term:
                        # Union with games from matching indexed terms
                        partial_match_games |= self.search_index[indexed_term]
            
            if matching_games is None:
                matching_games = partial_match_games
            else:
                # Combine exact and partial matches (OR logic between exact and partial)
                matching_games |= partial_match_games
        
        # Return only matching games using dict view for efficiency
        if not matching_games:
            return {}
        return {name: self.games[name] for name in matching_games}

    def get_game(self, game_module: str) -> dict:
        """
        Get full game data for a specific game.
        
        Args:
            game_module: The module name of the game to retrieve
            
        Returns:
            Dictionary containing all game data
        """
        return self.games.get(game_module, {})

    _SEARCHABLE_FIELDS = (
        "igdb_name", "platforms", "genres", "themes", "keywords", "player_perspectives",
    )

    def _index_value(self, game_module: str, value) -> None:
        if value is None:
            return
        cleaned = str(value).lower()
        if not cleaned:
            return
        self.search_index = cleaned, game_module
        for word in cleaned.split():
            word = word.strip(punctuation)
            if word:
                self.search_index = word, game_module

    def add_game(self, game_module: str, game_data: dict):
        """Add a game to the game index.

        Mirrors build_variants.build_search_index so a runtime-added custom
        world is searchable on the same surface as build-time indexed games.
        Also adds the module to the "popular" set so it shows up when the
        launcher's search bar is empty (popular is the fallback query).

        TODO: replace "popular" here with a dedicated "always_search" term,
        and have the empty-search-bar fallback union "popular" + "always_search".
        """
        self.games = game_module, game_data
        self.game_names = game_data['game_name'], game_module
        self._module_to_name[game_module] = game_data['game_name']

        # Empty-search-bar fallback — see TODO above for the proper term.
        self.search_index = "popular", game_module

        self.search_index = game_module, game_module

        # Display name (full lowercased + each whitespace-split word).
        self._index_value(game_module, game_data.get('game_name', ''))

        # IGDB-style fields, if the manifest carries them.
        for field in self._SEARCHABLE_FIELDS:
            value = game_data.get(field)
            if isinstance(value, list):
                for item in value:
                    if item and not any(c in str(item) for c in "():"):
                        self._index_value(game_module, item)
            elif isinstance(value, (str, int, float, bool)) and value:
                self._index_value(game_module, value)

    def get_module_for_game(self, game_name: str, worlds: bool = False):
        """Resolve a display game name to its module apworld.

        With worlds=True, returns the dotted package path (e.g. "worlds.alttp")
        suitable for sys.modules lookup; otherwise returns the bare apworld.
        Returns None if the game name is unknown.
        """
        module = self._game_names.get(game_name)
        if module and worlds:
            return f"worlds.{module}"
        return module

    def get_game_name_for_module(self, module_name: str):
        """Resolve a module apworld (with or without 'worlds.' prefix) to its display name.
        Returns None if the apworld is unknown."""
        if module_name.startswith("worlds."):
            module_name = module_name[len("worlds."):]
        return self._module_to_name.get(module_name)

    def get_all_games(self) -> dict:
        """Return the full GAMES_DATA dict (apworld -> game data)."""
        return self._games

    def get_all_game_names(self) -> list:
        """Return all known display game names as a list."""
        return list(self._game_names.keys())

GameIndex = _GameIndexClass()