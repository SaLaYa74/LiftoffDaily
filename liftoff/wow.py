"""Wow: one stunning telescope image, three facts that make you look again.

Hand-written queue: every hook and fact below comes from the image's own release text (linked in `source`),
checked by hand. Claude adds new entries during review runs from the ESA/Webb and ESA/Hubble
picture-of-the-month feeds and NASA releases. The builder posts the next unposted entry.
"""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Wow:
    key: str
    image: tuple                  # ("nasa", nasa_id) or ("esa", page_url, exact page title)
    hook: str                     # *accent* words allowed
    hook_sub: str
    facts: tuple                  # ((line, sub, chip), ...) 2-3 beats
    send: str
    caption_lines: tuple          # plain-English facts for the caption
    source: str                   # where every fact above came from
    tags: str
    layout: str = "high"
    focus: tuple = ((0.5, 0.5), (0.5, 0.5))
    zoom: tuple = (1.0, 1.25)
    credit_as: str = ""           # how to print the credit when the library's form is terse


QUEUE = [
    # ---- added 2026-12-08 (radar): Roman's first images (Dec 7). Numbers (300 million stars, 28 fields of view) appear
    # in both NASA's release 26-101 and the science.nasa.gov image article; the black hole and focus lines are from the
    # article. reel_roman posts it Dec 8-9; if it never posts, Saturday's Wow takes it.
    Wow("roman-milky-way-heart",
        ("nasa_sci", "https://science.nasa.gov/missions/roman-space-telescope/nasas-roman-reveals-milky-way-heart-home-of-monster-black-hole/",
         "NASA's Roman Reveals Milky Way Heart, Home of Monster Black Hole",
         "/content/dam/science/missions/rst/science/first-images/galactic-center/GalaxyCenter.png"),
        "This is the *heart* of our galaxy", "One of the first images from NASA's new Roman telescope",
        (("*300 million* stars in one picture", "28 of Roman's views stitched together", "WHAT YOU'RE SEEING"),
         ("A *monster black hole* hides in the middle", "Unseen, at the very core of the Milky Way", "LOOK CLOSER"),
         ("And it's *not even in focus* yet", "Taken before the telescope was fine-tuned", "WAIT, WHAT?")),
        "Send this to someone who needs *perspective*",
        ("NASA released the first images from the Nancy Grace Roman Space Telescope on Dec. 7. This one looks into "
         "the crowded core of our own Milky Way.",
         "The mosaic holds 300 million stars and stitches together 28 of Roman's fields of view. A monster black "
         "hole lurks unseen at the very center.",
         "Roman's senior project scientist calls it the telescope's \"bleary-eyed view\": it was taken before Roman's focus was "
         "precisely tuned. Roman will keep coming back to this region to hunt for planets."),
        "NASA release 26-101, first images from the Nancy Grace Roman Space Telescope (Dec 7, 2026), and NASA's "
        "Roman galactic center image article",
        "#nasa #romantelescope #milkyway #space #astronomy",
        layout="high", focus=((0.5, 0.5), (0.5, 0.48)), zoom=(1.0, 1.3), credit_as="NASA, STScI, Caltech/IPAC"),
    Wow("cosmic-cliffs", ("nasa", "carina_nebula"),
        "These aren't *mountains*", "Webb photographed this, 7,600 light-years away",
        (("It's the edge of a giant *star nursery*", "NGC 3324, in the Carina Nebula", "WHAT YOU'RE SEEING"),
         ("The \"steam\" is *hot gas*", "Blasted off the wall by young stars' radiation", "LOOK CLOSER"),
         ("This light left about *7,600 years* ago", "Before humans invented writing", "WAIT, WHAT?")),
        "Send this to someone who needs *perspective*",
        ("These \"Cosmic Cliffs\" are the edge of a gigantic cavity in the star-forming region NGC 3324, "
         "in the Carina Nebula, roughly 7,600 light-years away.",
         "The \"steam\" rising off them is hot, ionized gas and dust streaming away, pushed by ultraviolet "
         "light from massive young stars.",
         "Webb's infrared camera revealed hundreds of stars that were hidden behind the dust."),
        "NASA Webb release, \"Cosmic Cliffs\" in the Carina Nebula (July 12, 2022)",
        "#jameswebb #webbtelescope #space #nebula #astronomy",
        layout="high", focus=((0.5, 0.62), (0.46, 0.6)), zoom=(1.0, 1.3), credit_as="NASA, ESA, CSA, STScI"),
    Wow("n159-cauldron", ("esa", "https://esawebb.org/images/potm2610a/", "Stars brewing in a nebulous cauldron"),
        "This view is *230 light-years* across", "And it's full of stars being born",
        (("161,000 light-years away", "In the Large Magellanic Cloud, a galaxy orbiting ours", "WHERE"),
         ("The orange smoke is *carbon* molecules", "Polycyclic aromatic hydrocarbons, lit up by starlight", "LOOK CLOSER"),
         ("Dark red threads hide *newborn stars*", "Shielded from the blast of the giants around them", "WAIT, WHAT?")),
        "Send this to someone who'd *zoom in*",
        ("This is N159, a star-forming region 161,000 light-years away in the Large Magellanic Cloud, a small "
         "galaxy orbiting the Milky Way. This one view spans about 230 light-years.",
         "The orange glow comes from polycyclic aromatic hydrocarbons, carbon-based molecules; the pale blue "
         "is hydrogen gas ionized by massive young stars.",
         "The dark red filaments are cold molecular hydrogen, the densest part of the cloud, where new stars are forming."),
        "ESA/Webb Picture of the Month potm2610a (Oct 22, 2026)",
        "#jameswebb #webbtelescope #space #nebula #astronomy",
        layout="low", focus=((0.5, 0.5), (0.54, 0.46)), zoom=(1.0, 1.3)),
    # ---- added 2026-11-09 (Jarvis Monday review); every fact checked against the linked ESA/Webb release text ----
    Wow("treasure-chest", ("esa", "https://esawebb.org/images/potm2607a/", "Webb opens a Treasure Chest filled with stars"),
        "This *treasure chest* is full of stars", "Webb found it 7,500 light-years away",
        (("About *70 young stars* hide inside", "A compact cluster wrapped in gas and dust", "WHAT YOU'RE SEEING"),
         ("The biggest is *~19x* the Sun's mass", "A rare O-type star", "LOOK CLOSER"),
         ("Carved by giants like *Eta Carinae*", "One of its stars is ~5 million times brighter than the Sun", "WAIT, WHAT?")),
        "Send this to someone who loves *hidden treasure*",
        ("The \"Treasure Chest\" is a cometary globule in the Carina Nebula, about 7,500 light-years away: a cloud of gas "
         "and dust with a dense head and a sweeping tail.",
         "Inside is a compact cluster of about 70 young stars. The most massive is a rare O-type star roughly 19 times "
         "the mass of the Sun, and the cluster is likely around 1.3 million years old.",
         "Its shape was carved mostly by radiation and winds from massive stars nearby, including Eta Carinae, a system "
         "with a star about 5 million times as luminous as the Sun."),
        "ESA/Webb Picture of the Month potm2607a (Aug 6, 2026)",
        "#jameswebb #webbtelescope #space #nebula #astronomy"),
    Wow("house-of-mirrors", ("esa", "https://esawebb.org/images/potm2609a/", "Galaxies in a cosmic house of mirrors"),
        "Gravity is *copying* these galaxies", "A giant cluster bends light like a fun-house mirror",
        (("The golden blobs are *one galaxy cluster*", "Seen as it was when the Universe was ~8 billion years old", "WHAT YOU'RE SEEING"),
         ("Its gravity *bends light* from behind it", "Some tiny clumps look magnified 300+ times", "LOOK CLOSER"),
         ("Some galaxies show up *4+ times*", "Seen twice in this one cluster: a first", "WAIT, WHAT?")),
        "Send this to someone who loves *mind-benders*",
        ("The golden galaxies are the cluster MACS J0454.1-0300, seen as it was when the Universe was about 8 billion "
         "years old. The orange ones are much farther away, behind it.",
         "The cluster's huge mass bends and magnifies light from the galaxies behind it (gravitational lensing), "
         "stretching them into arcs. Some small clumps appear magnified more than 300 times.",
         "Rarely, lensing shows the same galaxy four or more times. Researchers spotted that twice in this cluster, the "
         "first time it has been seen more than once in the same galaxy cluster."),
        "ESA/Webb Picture of the Month potm2609a (Sep 29, 2026)",
        "#jameswebb #webbtelescope #space #galaxies #astronomy"),
    Wow("omc2-star-birth", ("esa", "https://esawebb.org/images/potm2605a/", "Webb unveils young stars across every stage of formation"),
        "Every stage of *star birth*, in one shot", "Webb looked behind the Orion Nebula",
        (("This scene is *2.5 light-years* across", "From star embryos to newborn stars, 1,280 light-years away", "WHAT YOU'RE SEEING"),
         ("The glowing ridges are *shockwaves*", "Jets from baby stars slamming into gas", "LOOK CLOSER"),
         ("Your eyes would see *nothing* here", "Dust blocks visible light; Webb sees infrared", "WAIT, WHAT?")),
        "Send this to someone who'd *zoom in*",
        ("This is part of OMC-2, a cloud of cold gas and dust behind the Orion Nebula, 1,280 light-years from Earth. "
         "The scene is about 2.5 light-years across and holds every stage of star formation.",
         "Jets from young protostars drive high-speed shockwaves into the gas around them; where they hit, the gas "
         "heats up and glows, making the sharp red ridges.",
         "Thick gas and dust block all visible light from OMC-2. Only in infrared, which Webb sees, do the protostars shine through."),
        "ESA/Webb Picture of the Month potm2605a (Jun 5, 2026)",
        "#jameswebb #webbtelescope #space #orion #astronomy"),
    Wow("arp263-missing-partner", ("esa", "https://esawebb.org/images/potm2608a/", "Striking star clusters and irregular clumps"),
        "Where did its *partner* go?", "This galaxy is what's left after a merger",
        (("Its companion is *nowhere* to be found", "It may have dissolved into this galaxy", "THE MYSTERY"),
         ("The blue glow marks *new stars*", "Hydrogen gas lit up by young starlight", "LOOK CLOSER"),
         ("That huge bright star is *in our galaxy*", "Right in front; Arp 263 is 25 million light-years away", "WAIT, WHAT?")),
        "Send this to someone who loves a *mystery*",
        ("Arp 263 (NGC 3239) is an irregular galaxy in Leo, about 25 million light-years away, believed to be the "
         "result of a past galactic merger.",
         "Its former companion is nowhere to be found: it may have been a dwarf galaxy that fully dissolved into "
         "Arp 263, or one too faint to spot.",
         "Blue shows hydrogen gas lit by young stars where new stars form. The big bright star, BD+17 2217, is in our "
         "own galaxy, right in front."),
        "ESA/Webb Picture of the Month potm2608a (Aug 27, 2026)",
        "#jameswebb #webbtelescope #space #galaxies #astronomy"),
    # Added 2026-11-16 (Jarvis). Every fact from the ESA/Webb release text on each page.
    Wow("red-spider", ("esa", "https://esawebb.org/images/potm2510a/", "The Red Spider Nebula, caught by Webb"),
        "This *spider* was made by a dying star", "The Red Spider Nebula, seen by Webb",
        (("Its legs are *giant gas bubbles*", "Each one stretches about 3 light-years", "WHAT YOU'RE SEEING"),
         ("A *jet* carved that purple S", "Fast gas from near the central star, hitting older debris", "LOOK CLOSER"),
         ("Stars like *our Sun* end like this", "Shedding their outer layers into space", "WAIT, WHAT?")),
        "Send this to someone who *hates spiders*",
        ("This is NGC 6537, the Red Spider Nebula: a planetary nebula, the glowing layers an ordinary star like the "
         "Sun casts off at the end of its life, lit up by ultraviolet light from the hot core left behind.",
         "Webb showed for the first time the full extent of the spider's legs: two closed, bubble-like lobes of "
         "hydrogen gas (blue), each extending about 3 light-years, inflated by outflowing gas over thousands of years.",
         "The purple S traces iron atoms where a fast jet from near the central star slammed into material the star "
         "threw off earlier. This stage of a star's life lasts only a few tens of thousands of years."),
        "ESA/Webb Picture of the Month potm2510a (Oct 28, 2025)",
        "#jameswebb #webbtelescope #space #nebula #astronomy"),
    Wow("m77-beacon", ("esa", "https://esawebb.org/images/potm2604a/", "A beacon of light in swirls of dust"),
        "This galaxy's core *outshines* the rest of it", "Powered by a black hole 8 million times the Sun",
        (("*45 million* light-years away", "Messier 77, a barred spiral galaxy in Cetus", "WHERE"),
         ("The core is a *black hole* feeding", "Gas pulled in crashes together and heats up", "LOOK CLOSER"),
         ("Those orange spikes *aren't real*", "Webb's mirror and struts bend the bright light", "WAIT, WHAT?")),
        "Send this to someone who'd *zoom in*",
        ("This is Messier 77, a barred spiral galaxy 45 million light-years away in the constellation Cetus.",
         "Its bright core is an active galactic nucleus: a compact region of hot gas that outshines the rest of the "
         "galaxy put together, powered by a supermassive black hole about eight million times the mass of the Sun.",
         "The orange lines radiating from the centre aren't part of the galaxy. They're diffraction spikes, made when "
         "very bright, concentrated light bends at the edges of Webb's hexagonal mirror panels and a mirror strut."),
        "ESA/Webb Picture of the Month potm2604a (May 7, 2026)",
        "#jameswebb #webbtelescope #space #galaxies #astronomy"),
    Wow("macs0553-construction", ("esa", "https://esawebb.org/images/potm2606a/", "A cosmic construction project"),
        "Two galaxy clusters *crashed*", "Right through each other. Webb caught them merging",
        (("Seen as it was *4.4 billion years* ago", "Galaxy cluster MACS J0553.4-3342, in Columba", "WHEN"),
         ("Now *1 million+ light-years* apart", "They'll keep swinging back until they merge", "WHAT YOU'RE SEEING"),
         ("That orange arc is *one galaxy, 3 times*", "Its light bent by the cluster's gravity", "WAIT, WHAT?")),
        "Send this to someone who loves *mind-benders*",
        ("This is MACS J0553.4-3342, a galaxy cluster in the constellation Columba, seen as it was 4.4 billion years "
         "ago. It's two sub-clusters of roughly equal mass that are actively merging.",
         "They have already slammed through each other and travelled over one million light-years apart; they will "
         "come back together again and again until they finally merge. Each is anchored on a huge, bright elliptical "
         "galaxy, the two brightest points in the centre.",
         "The cluster's mass bends light from galaxies behind it. The arc on the left, three bright spots joined "
         "together, is three images of one single background galaxy."),
        "ESA/Webb Picture of the Month potm2606a (Jul 3, 2026)",
        "#jameswebb #webbtelescope #space #galaxies #astronomy"),
    # Added 2026-11-23 (Jarvis). Every fact from the ESA/Hubble release text (potw2549a, Dec 8, 2025).
    Wow("mrk178-wolf-rayet", ("esa", "https://esahubble.org/images/potw2549a/", "Massive stars make their mark"),
        "These giant stars are *about to collapse*", "Into black holes or neutron stars. Hubble found them here",
        (("*13 million* light-years away", "Markarian 178, a blue compact dwarf galaxy in Ursa Major", "WHERE"),
         ("The blue is *young, hot stars*", "With very little dust hiding them", "LOOK CLOSER"),
         ("The red patch is full of *Wolf-Rayet* stars", "Massive stars blowing off their own atmospheres", "WAIT, WHAT?")),
        "Send this to someone who loves *a cosmic mystery*",
        ("This is Markarian 178 (Mrk 178), a blue compact dwarf galaxy, much smaller than the Milky Way, 13 million "
         "light-years away in Ursa Major.",
         "Its blue comes from lots of young, hot stars with little dust around them. The reddish region near its edge "
         "is home to many rare Wolf-Rayet stars: massive stars casting off their atmospheres in powerful winds, a phase "
         "they enter just before they collapse into black holes or neutron stars.",
         "Wolf-Rayet stars only last a few million years, so something recently set off a burst of star formation here. "
         "Astronomers think it was an interaction with a smaller satellite galaxy."),
        "ESA/Hubble Picture of the Week potw2549a (Dec 8, 2025)",
        "#hubble #space #galaxies #astronomy #stars"),
    # Added 2026-11-30 (Jarvis). Every fact from the ESA/Hubble release text (potw2548a, Dec 1, 2025).
    Wow("ngc1792-star-storm", ("esa", "https://esahubble.org/images/potw2548a/", "A storm of new stars"),
        "This galaxy is a *star storm*", "Hubble's deeper look at NGC 1792",
        (("Over *50 million* light-years away", "A starburst spiral galaxy in Columba, the Dove", "WHERE"),
         ("The red glow marks *newborn stars*", "Hydrogen clouds lit up by their ultraviolet light", "LOOK CLOSER"),
         ("A *bigger neighbor* stirred it up", "NGC 1808's gravity is thought to fuel the frenzy", "WAIT, WHAT?")),
        "Send this to someone who *loves a storm*",
        ("This is NGC 1792, a starburst spiral galaxy over 50 million light-years away in the constellation Columba "
         "(the Dove). It is a powerhouse of star formation and surprisingly luminous for its mass.",
         "The red patches in its arms are dense hydrogen clouds where stars form; the young stars' ultraviolet light "
         "makes the gas glow a particular red (H-alpha), a tell-tale sign of new stars.",
         "Astronomers believe the gravitational pull of a larger neighbour, NGC 1808, stirred up this galaxy's gas, "
         "setting off a torrent of star formation. This image adds new Hubble data collected throughout 2025."),
        "ESA/Hubble Picture of the Week potw2548a (Dec 1, 2025)",
        "#hubble #space #galaxies #astronomy #stars"),
    # ---- added 2026-12-07 (Jarvis Monday review); every fact checked against the linked ESA/Hubble release text ----
    Wow("ngc4394-milky-way-twin", ("esa", "https://esahubble.org/images/potm2611a/", "New view of NGC 4394 raises the bar"),
        "Our galaxy may look *like this*", "Hubble's new view of NGC 4394",
        (("About *55 million* light-years away", "One of 1,000+ galaxies in the Virgo Cluster", "WHERE"),
         ("That straight streak is a *bar of stars*", "About 65% of nearby spirals have one", "LOOK CLOSER"),
         ("Bars may be a *passing phase*", "As they grow massive, they can become unstable", "WAIT, WHAT?")),
        "Send this to someone who's never seen *home from outside*",
        ("This is NGC 4394, a barred spiral galaxy about 55 million light-years away in the constellation Coma "
         "Berenices. It's one of more than 1,000 galaxies in the Virgo Cluster, the galaxy cluster closest to us.",
         "Astronomers think it closely resembles what our own Milky Way would look like if we could see it face-on: "
         "spiral arms plus a straight central bar of stars. An estimated 65% of nearby spiral galaxies have a bar.",
         "Bars are more common today than they were several billion years ago, but research suggests they may be "
         "temporary: as a bar becomes more massive, it can itself become unstable."),
        "ESA/Hubble Picture of the Month potm2611a (Nov 24, 2026)",
        "#hubble #space #galaxies #milkyway #astronomy"),
    # ---- added 2026-12-14 (Jarvis weekly review, queue was at 3): ESA/Hubble potm2610a (Nov 5, 2026). Every fact is
    # from the release text: M30, about 27,500 light-years away in Capricornus; a globular cluster (tens of thousands to
    # millions of stars); globular clusters' ages estimated at 11.5-13.5 billion years (said of clusters in general, so
    # "clusters like it"); M30 orbits opposite to the way our galaxy spins, which "may mean" it was captured.
    # (Webb's Dec 3 Carina picture was tried first and dropped: its only large file is 383 megapixels.)
    Wow("m30-wrong-way-cluster", ("esa", "https://esahubble.org/images/potm2610a/", "Lessons from a stellar instructor"),
        "These stars may not be *from our galaxy*", "Hubble's view of star cluster M30",
        (("About *27,500* light-years away", "A globular cluster in Capricornus", "WHERE"),
         ("Clusters like it are *ancient*", "Estimated 11.5-13.5 billion years old", "LOOK CLOSER"),
         ("It orbits *the wrong way*", "Against our galaxy's spin: maybe captured", "WAIT, WHAT?")),
        "Send this to someone who loves *a good mystery*",
        ("This is Messier 30 (M30), a globular cluster about 27,500 light-years away in the constellation Capricornus. "
         "Globular clusters are roughly spherical swarms of tens of thousands to millions of stars.",
         "They're ancient: astronomers estimate globular clusters are 11.5 to 13.5 billion years old, so some are nearly "
         "as old as the Universe itself.",
         "The twist: M30 and many other globular clusters orbit in the opposite direction to the way the Milky Way "
         "spins. That may mean they didn't form in our galaxy at all, but were captured by it long ago."),
        "ESA/Hubble Picture of the Month potm2610a (Nov 5, 2026)",
        "#hubble #space #stars #milkyway #astronomy"),
]
