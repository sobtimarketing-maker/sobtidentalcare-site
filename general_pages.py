"""General dentistry pages on the hub (Dr, 22 Nov 2026: drparulssobti.com is only smile design, cosmetics and
veneers; dentalimplantsdelhi.com only implants; everything else lives here).

Moved from drparulssobti.com on 22 Nov 2026 with the same file names, so the redirects there carry the Google
rankings over. Prices (Dr, 22 Nov 2026): only basic STARTING prices ("From ₹...") that were already published; never exact costs
and no new prices. Pages without "prices" (kids, wisdom tooth) show a WhatsApp/call cost box instead.
Exact cost is given only after the patient is examined.
Fields: slug, wa (treatment named in the WhatsApp message), name, title, desc, label, h1, intro, prices [(item, starting price)] (optional),
sections [(heading, [paragraph or list of bullets])], facts [(label, value)], faq [(question, answer)], cta.
"""

GENERAL_PAGES = [{'slug': 'dental-crown-cost-delhi.html',
  'wa': 'Crowns',
  'name': 'Dental crowns',
  'title': "Dental Crown (Teeth Cap) Cost in Delhi: Zirconia from ₹8,000 | Dr Sobti's Dental Care",
  'desc': 'Teeth cap price in Delhi: zirconia crowns from ₹8,000 and E-max crowns from ₹10,000 per tooth, made in '
          'our in-house lab with a warranty. Same-day crowns in Rajouri Garden.',
  'label': 'Treatments · Crowns and caps',
  'h1': 'Dental crown (teeth cap) cost in Delhi',
  'intro': "Metal-free zirconia and E-max crowns, made in the clinic's own lab at Dr Sobti's Dental Care, Rajouri "
           'Garden. If you are checking dental crown cost in Delhi, our zirconia crowns start from ₹8,000 per tooth.',
  'prices': [('Zirconia crown', 'From ₹8,000 per tooth'),
             ('E-max (glass ceramic) crown', 'From ₹10,000 per tooth'),
             ('Dental bridge', 'Crown price × number of teeth in the bridge')],
  'sections': [('Which crown is right for you',
                ["We only make metal-free crowns. They look like natural teeth and don't leave a dark line at the "
                 'gum.',
                 ['Zirconia is very strong, so it suits back teeth and people who grind.',
                  'E-max is a glass ceramic that lets light through like enamel, so it is a favourite for front '
                  'teeth.'],
                 'The doctor will tell you which material suits each tooth before you decide. Read more about <a href="/zirconia-crowns-delhi.html">zirconia crowns</a>.']),
               ('Types of dental crowns',
                ['You will hear four kinds of cap talked about. They differ in what they are made of, how they look '
                 'and how long they hold up:',
                 ['<strong>Metal crowns</strong> are strong and need little trimming of the tooth, but they look '
                  'silver or gold, so most people only accept them at the very back.',
                  '<strong>Metal-ceramic (PFM) crowns</strong> have porcelain baked over a metal shell. From the '
                  'front they look like a tooth, but the porcelain can chip, and as the gum settles a dark line '
                  'often shows at the edge.',
                  '<strong>Zirconia crowns</strong> are a white ceramic with no metal at all, tough enough for molars '
                  'and for people who grind.',
                  '<strong>E-max (glass ceramic) crowns</strong> let light through like enamel, so they are the most '
                  'natural looking on front teeth.'],
                 'We only make the last two. When a patient asks us to redo an old crown, it is nearly always a '
                 'metal-ceramic one that has gone grey at the gum or chipped, and that is why we stopped making '
                 'them.']),
               ('What decides the cost of a teeth cap',
                ['Two caps can look alike in the mouth and still be priced very differently. These are the things '
                 'that move the cost:',
                 ['the material: metal, metal-ceramic, zirconia or E-max, and the grade of zirconia;',
                  'who makes it: a crown milled from a scan in a well-equipped lab is a different job from one cast '
                  'by hand from a putty mould;',
                  'what the tooth needs first: a root canal, a core build-up or a post;',
                  'one crown, or several joined into a bridge;',
                  'a crown on your own tooth, or on an implant.'],
                 'When you compare quotes, ask what material you are getting and where it is made. You get the exact '
                 'cost for your tooth after the check-up, in writing, before any work starts.']),
               ('Zirconia or ceramic: how to choose',
                ['People often ask us whether zirconia or ceramic is better. It depends on the tooth.',
                 ['For molars and premolars, which take the heaviest bite, zirconia is the safer choice.',
                  'For a front tooth that shows when you smile, E-max usually blends in better, because it lets light '
                  'through the way enamel does.',
                  'If you grind or clench at night, zirconia, plus a night guard.',
                  'If a dark tooth needs hiding, a zirconia base masks the colour better.'],
                 'In one mouth it is common to have zirconia at the back and E-max at the front. The doctor will '
                 'tell you which one he or she would pick for each tooth, and why.']),
               ('Do you need a crown after a root canal?',
                ['A back tooth that has had a root canal usually does need one. The tooth has lost a lot of '
                 'structure to the decay and the treatment, and molars take a big chewing load, so without a cap '
                 'they tend to crack, sometimes beyond saving. A front tooth with most of its walls still there can '
                 'often manage with a filling. See <a href="/root-canal-cost-delhi.html">root canal treatment</a>.']),
               ('What a bridge costs',
                ['A bridge replaces a missing tooth by joining crowns on the teeth either side. The cost depends on '
                 'how many teeth the bridge covers and the material you choose. See <a href="/dental-bridge-delhi.html">dental bridges</a> for the types we make.',
                 'If you would rather not cut down the neighbouring teeth, a <a '
                 'href="https://dentalimplantsdelhi.com/dental-implant-cost-delhi/">dental implant</a> may be the '
                 'better choice.']),
               ('Same-day crowns from our own lab',
                ['Your tooth is scanned with an intraoral scanner instead of messy impressions. Glass-ceramic crowns '
                 'can be milled in our in-house lab and fitted the same day. Every crown comes with a warranty. See '
                 '<a href="/same-day-dentistry-rajouri-garden.html">same-day dentistry</a>.'])],
  'facts': [('Zirconia', 'From ₹8,000 per tooth'),
            ('E-max', 'From ₹10,000 per tooth'),
            ('Materials', 'Zirconia and E-max, metal-free'),
            ('Made in', 'Our own lab, same floor'),
            ('Same day', 'Glass-ceramic crowns'),
            ('Warranty', 'On every crown')],
  'faq': [('What is the price of a teeth cap in Delhi?',
           "At Dr Sobti's Dental Care in Rajouri Garden, a zirconia cap starts from ₹8,000 per tooth and an E-max "
           'cap from ₹10,000 per tooth. Both are metal-free and come with a warranty.'),
          ('How much does a zirconia crown cost?',
           'Zirconia crowns start from ₹8,000 per tooth. They are made in our in-house lab.'),
          ('Why does tooth cap cost in India vary so much?',
           'Mostly because of the material and the lab behind it. A metal cap from an outside lab costs far less '
           'than a zirconia or E-max crown milled to fit, and zirconia crown cost in India also depends on the brand '
           'of zirconia used. Ask any clinic what material you are paying for. Ours are all metal-free.'),
          ('What are the types of dental crowns?',
           'Metal, metal-ceramic (porcelain fused to metal), zirconia and E-max glass ceramic. The first two have '
           'metal in them. We make only zirconia and E-max, which are fully metal-free.'),
          ('Is a crown necessary after a root canal?',
           'For back teeth, usually yes, because a root-canal-treated molar is more likely to crack. A front tooth '
           'that still has most of its structure can often be restored with a filling instead.'),
          ('Are there any problems with zirconia crowns?',
           'Zirconia itself rarely breaks. Problems usually come from the fitting: a crown left high can make the '
           'bite feel wrong, and a rough surface can wear the tooth it bites against. Both are avoided by checking '
           'the bite carefully and polishing the crown. Layered zirconia can chip at the porcelain layer, which is '
           'why we use full zirconia on molars.'),
          ('Do you make metal or metal-ceramic crowns?',
           'No. We only make metal-free crowns: zirconia and E-max glass ceramic.'),
          ('Can I get a crown in one day?',
           'Yes, glass-ceramic crowns can be made and fitted the same day, because they are milled in our own lab.'),
          ('How much does a dental bridge cost in Delhi?',
           'Multiply the crown price by the number of teeth in the bridge. A three-unit zirconia bridge starts from '
           '₹24,000.')],
  'cta': 'Book a crown consultation'},
 {'slug': 'braces-cost-delhi.html',
  'wa': 'Braces',
  'name': 'Braces',
  'title': "Braces Cost in Delhi: Metal from ₹40,000, Ceramic from ₹50,000 | Dr Sobti's Dental Care",
  'desc': "Teeth braces cost in Delhi at Dr Sobti's Dental Care, Rajouri Garden: metal braces from ₹40,000, ceramic "
          'from ₹50,000, self-ligating from ₹60,000. For children and adults.',
  'label': 'Treatments · Braces',
  'h1': 'Braces cost in Delhi',
  'intro': "Metal, ceramic and self-ligating braces for children and adults at Dr Sobti's Dental Care, Rajouri "
           'Garden. Braces start from ₹40,000.',
  'prices': [('Metal braces', 'From ₹40,000'),
             ('Ceramic (tooth-coloured) braces', 'From ₹50,000'),
             ('Self-ligating braces', 'From ₹60,000')],
  'sections': [('Choosing between the three',
                [['Metal braces are the most affordable and the most robust.',
                  'Ceramic braces use tooth-coloured brackets, so they are much less noticeable.',
                  'Self-ligating braces hold the wire with a built-in clip instead of elastic ties.'],
                 'The cost depends on the type of braces and how complex your case is. You get the full cost in '
                 'writing before treatment starts.']),
               ('How long braces take',
                ['Treatment usually takes between 6 months and two and a half years, depending on how much the teeth '
                 'need to move.']),
               ('Children and adults',
                ['Anyone can have orthodontic treatment, from children to adults. For children, an early check '
                 'around age 7 or 8 shows whether the jaws are growing well and whether braces will be needed later. '
                 'See <a href="/kids-dentist-delhi.html">children\'s dentistry</a>. If you would rather not have '
                 'visible braces, <a href="/clear-aligners-cost-delhi.html">clear aligners</a> are another option.']),
               ('When the jaw needs surgery too',
                ["Some bites can't be fixed by moving teeth alone, for example when the lower jaw is set well "
                 'forward or back. Surgical orthodontics combines braces with jaw surgery. It is planned with a CBCT '
                 'scan, and the cost is given after the planning visit.'])],
  'facts': [('Metal', 'From ₹40,000'),
            ('Ceramic', 'From ₹50,000'),
            ('Self-ligating', 'From ₹60,000'),
            ('Types', 'Metal, ceramic, self-ligating'),
            ('For', 'Children and adults'),
            ('Duration', '6 months to 2½ years')],
  'faq': [('How much do braces cost in Delhi?',
           "At Dr Sobti's Dental Care in Rajouri Garden, metal braces start from ₹40,000, ceramic braces from "
           '₹50,000 and self-ligating braces from ₹60,000. The final cost depends on the case.'),
          ('What is the cost of ceramic braces in India?',
           'Ceramic braces cost in India changes from city to city and with the case. At our Rajouri Garden clinic '
           'they start from ₹50,000 for the full treatment.'),
          ('How long do I need to wear braces?',
           'Usually between 6 months and two and a half years, depending on the case.'),
          ('Can adults get braces?', 'Yes. We treat children and adults.')],
  'cta': 'Book a braces consultation'},
 {'slug': 'clear-aligners-cost-delhi.html',
  'wa': 'Clear aligners',
  'name': 'Clear aligners',
  'title': "Invisalign and Clear Aligners Cost in Delhi: from ₹60,000 | Dr Sobti's Dental Care",
  'desc': 'Invisalign and other clear aligners in Rajouri Garden, Delhi. See your new smile on screen after a 3D '
          'scan. Message or call to ask the cost for your case.',
  'label': 'Treatments · Clear aligners',
  'h1': 'Invisalign and clear aligners cost in Delhi',
  'intro': "Nearly invisible, removable aligners from Invisalign and other leading brands at Dr Sobti's Dental Care, "
           'Rajouri Garden. Treatment starts from ₹60,000.',
  'prices': [('Mild cases', 'From ₹60,000'), ('3D scan and smile preview', 'Included')],
  'sections': [('Which aligner brand',
                ['We work with Invisalign and the other main aligner brands, including Illusion, Flash and 32 Watts. '
                 'Dr Parul will suggest the one that fits your teeth and budget.']),
               ('See the result before you start',
                ['Your teeth are scanned in 3D, and you can see a preview of how your smile will look after '
                 'treatment before you decide anything.']),
               ('What changes the price',
                ['The price mainly depends on how much your teeth need to move and so how many aligners you need. '
                 'Mild crowding or small gaps cost less; bite problems and severe crowding cost more. Treatment time '
                 'also depends on the case.',
                 'If you prefer fixed braces, see <a href="/braces-cost-delhi.html">braces cost in Delhi</a>.'])],
  'facts': [('Mild cases', 'From ₹60,000'),
            ('Brands', 'Invisalign and others'),
            ('Smile preview', 'After your 3D scan')],
  'faq': [('How much does Invisalign cost in Delhi?',
           'It depends on the brand and how much the teeth need to move. Send us a WhatsApp message on 80767 77307 '
           'or call 87449 85976. The front desk will check with the doctor and tell you the cost for your case.'),
          ('What is the cost of invisible braces in Delhi?',
           'Invisible braces, or clear aligners, start from ₹60,000 for mild cases.'),
          ('Is clear aligners cost in India lower than Invisalign?',
           'Often, yes. Several Indian aligner brands cost less than Invisalign for the same kind of case. Dr Parul '
           'will show you the options side by side after your scan, so you can compare.'),
          ('Can I see my new smile before starting?',
           'Yes. After a 3D scan you can see a preview of your smile at the end of treatment.'),
          ('How long does aligner treatment take?',
           'It depends on the case. Dr Parul will tell you the expected time after your scan.')],
  'cta': 'Book an aligner consultation'},
 {'slug': 'root-canal-cost-delhi.html',
  'wa': 'Root canal',
  'name': 'Root canal treatment',
  'title': "Root Canal Treatment Cost in Delhi: from ₹6,000 | Dr Sobti's Dental Care",
  'desc': 'Root canal (RCT) cost in Delhi: front tooth from ₹6,000, back tooth from ₹8,000. Single-sitting RCT with '
          'rotary files, a dental microscope and laser in Rajouri Garden.',
  'label': 'Treatments · Root canal',
  'h1': 'Root canal treatment cost in Delhi',
  'intro': "Root canal treatment under a dental microscope, with rotary instruments and laser, at Dr Sobti's Dental "
           'Care, Rajouri Garden. RCT starts from ₹6,000.',
  'prices': [('Root canal, front tooth', 'From ₹6,000'),
             ('Root canal, back tooth (molar)', 'From ₹8,000'),
             ('Crown after RCT', 'Separate. Zirconia from ₹8,000, E-max from ₹10,000')],
  'sections': [('Single-sitting root canal',
                ['Many root canals can be finished in a single sitting. Whether yours can depends on the tooth and '
                 'the infection, and you will know after the X-ray.']),
               ('Microscope, rotary and laser',
                [['A dental microscope shows the tiny canals inside the tooth, so none are missed.',
                  'Rotary instruments clean and shape the canals faster and more evenly than hand files.',
                  'Laser helps disinfect the canals.']]),
               ('Do you need a cap after root canal?',
                ['A back tooth usually needs a crown after root canal, because the tooth becomes more brittle. The '
                 'crown is separate from the root canal. See <a href="/dental-crown-cost-delhi.html">crowns</a>.'])],
  'facts': [('Front tooth', 'From ₹6,000'),
            ('Back tooth', 'From ₹8,000'),
            ('Single sitting', 'Where suitable'),
            ('Technology', 'Microscope, rotary, laser'),
            ('Crown after RCT', 'Made in our own lab')],
  'faq': [('How much does root canal treatment cost in Delhi?',
           'It depends on the tooth, since a back tooth has more canals than a front one, and the crown is separate. '
           'Send us a WhatsApp message on 80767 77307 or call 87449 85976. The front desk will check with the doctor '
           'and tell you the cost for your case.'),
          ('What is RCT cost in Delhi for a back tooth?',
           'A molar has more canals, so it takes longer. Here RCT on a back tooth starts from ₹8,000, and the crown '
           'is extra.'),
          ('Is single-sitting root canal possible?',
           'Yes, in many cases. It depends on the tooth and the infection, and the cost depends on the case.'),
          ('How much does a redo root canal cost?',
           'A redo costs more than a first root canal, because the old filling has to come out first. Send us a '
           'WhatsApp message on 80767 77307 or call 87449 85976. The front desk will check with the doctor and tell '
           'you the cost for your case.'),
          ('Is the cap included in the RCT price?',
           'No, the crown is separate. Zirconia crowns start from ₹8,000 and E-max crowns from ₹10,000 per tooth.')],
  'cta': 'Book a check-up'},
 {'slug': 'teeth-cleaning-cost-delhi.html',
  'wa': 'Cleaning and air polishing',
  'name': 'Teeth cleaning',
  'title': "Teeth Cleaning and Air Polishing Cost in Delhi: from ₹3,500 | Dr Sobti's Dental Care",
  'desc': "Scaling, polishing, air polishing and deep cleaning at Dr Sobti's Dental Care, Rajouri Garden, Delhi. "
          'Gentle, no-paste stain removal. Message or call to ask the cost.',
  'label': 'Treatments · Cleaning and scaling',
  'h1': 'Teeth cleaning, scaling and air polishing cost in Delhi',
  'intro': "Professional scaling, polishing and air polishing at Dr Sobti's Dental Care, Rajouri Garden. A cleaning "
           'visit starts from ₹3,500.',
  'prices': [('Scaling and polishing', 'From ₹3,500'), ('Air polishing', 'From ₹3,500')],
  'sections': [('What happens at a cleaning',
                ["Scaling removes the hard tartar that brushing can't, especially along the gum line. Polishing then "
                 'smooths the teeth so plaque sticks less. Air polishing uses a fine powder and water spray to lift '
                 'stains from tea, coffee and tobacco.',
                 'A visit takes between 20 minutes and an hour, depending on how much cleaning is needed.']),
               ('Air polishing',
                ['Air polishing sprays a fine powder in a jet of air and water. It lifts stains and soft plaque from '
                 "places a rubber polishing cup can't reach well: between teeth, around braces, along the gum line "
                 'and around crowns and implants.',
                 ['There is no gritty paste and no scraping, so most people find it more comfortable than a regular '
                  'polish.',
                  'It works well on tea, coffee, paan and smoking stains.',
                  'It is gentle on gums and on crowns, veneers and implants.'],
                 'Air polishing is not bleaching. It brings teeth back to their own natural shade. If you want them '
                 'lighter than that, see <a href="https://drparulssobti.com/teeth-whitening-cost-delhi.html">teeth '
                 'whitening</a>.',
                 'Many patients book an air polishing session every six months along with their check-up.']),
               ('Scaling and polishing, step by step',
                ['A cleaning at our clinic follows the same order every time:',
                 ['We check your gums and look for tartar, stains and any decay first.',
                  'Scaling: an ultrasonic scaler loosens the tartar with vibration and a water spray, and fine hand '
                  'instruments finish the edges.',
                  'Polishing or air polishing: stains and soft plaque come off, and the surfaces are left smooth.',
                  'We show you the spots your brush keeps missing, so the next cleaning has less to do.'],
                 'Most people need a cleaning every six months. If you have gum problems, smoke, or wear braces, we '
                 'may suggest every three or four months.']),
               ('Teeth cleaning near Rajouri Garden',
                ['The clinic is at J 12/26, above Rajmandir, a short walk from Rajouri Garden metro, and open all '
                 'seven days. People come to us for cleanings from Rajouri Garden, Tagore Garden, Subhash Nagar, <a '
                 'href="/dentist-tilak-nagar.html">Tilak Nagar</a>, <a href="/dentist-janakpuri.html">Janakpuri</a>, '
                 '<a href="/dentist-vikaspuri.html">Vikaspuri</a>, <a href="/dentist-punjabi-bagh.html">Punjabi '
                 'Bagh</a> and <a href="/dentist-paschim-vihar.html">Paschim Vihar</a>. Weekend slots fill first, so '
                 'message us a day or two ahead.']),
               ('Deep cleaning for gum problems',
                ['If your gums bleed or have pulled away from the teeth, a deep cleaning below the gum line may be '
                 'needed. It is done one quarter of the mouth (quadrant) at a time.'])],
  'facts': [('Scaling', 'From ₹3,500'),
            ('Air polishing', 'From ₹3,500'),
            ('Deep cleaning', 'One quadrant at a time'),
            ('Time', '20 minutes to 1 hour')],
  'faq': [('How much does teeth cleaning cost in Delhi?',
           'It depends on how much tartar and staining there is. Send us a WhatsApp message on 80767 77307 or call '
           '87449 85976. The front desk will check with the doctor and tell you the cost for your case.'),
          ('How much does deep cleaning cost?',
           'Deep cleaning is done one quarter of the mouth at a time, so the cost depends on how many quarters need '
           'it. Send us a WhatsApp message on 80767 77307 or call 87449 85976. The front desk will check with the '
           'doctor and tell you the cost for your case.'),
          ('What is air polishing and is it better than normal cleaning?',
           'Air polishing uses a fine powder with air and water to remove stains and plaque. It reaches between '
           'teeth and around braces better than a polishing cup, and most people find it more comfortable. Hard '
           'tartar still needs scaling first, so the two are often done together.'),
          ('Does air polishing whiten teeth?',
           "It removes surface stains, so teeth look brighter, but it doesn't change their natural shade. That needs "
           'whitening.'),
          ('Does scaling damage the teeth?',
           'No. Scaling removes tartar from the surface of the teeth. Teeth can feel sensitive for a day or two '
           'afterwards, and that settles on its own.'),
          ('Is scaling and polishing the same as a cleaning?',
           'Yes. When people say teeth cleaning they usually mean scaling (removing tartar) followed by polishing. '
           'At our clinic the polish can be done with air polishing instead of a rubber cup.'),
          ('How often should I get my teeth cleaned?',
           'Every six months for most people. Every three or four months if you have gum problems, smoke or wear '
           'braces.'),
          ('How long does a cleaning take?', 'Between 20 minutes and an hour, depending on the case.')],
  'cta': 'Book a cleaning'},
 {'slug': 'kids-dentist-delhi.html',
  'wa': 'Kids dentistry',
  'name': "Children's dentistry",
  'title': "Kids Dentist in Rajouri Garden, Delhi: Gentle Children's Dentistry | Dr Sobti's Dental Care",
  'desc': "Children's dentist in Rajouri Garden, West Delhi: check-ups, fillings, root canal and crowns for milk "
          'teeth, early braces checks and laughing gas for nervous kids. Open 7 days.',
  'label': "Treatments · Children's dentistry",
  'h1': "Children's dentist in Rajouri Garden, Delhi",
  'intro': "Check-ups, fillings, root canals and crowns for milk teeth, and early orthodontic checks, at Dr Sobti's "
           "Dental Care, Rajouri Garden. We go at your child's pace, and parents are welcome in the room.",
  'sections': [('The first visit',
                ['A first visit is mostly about getting comfortable. Your child sits in the chair, tries the water '
                 'spray, counts teeth with the doctor and looks at them on the screen. If there is a cavity, we '
                 'explain what we found to you and plan the treatment for another day, unless it is hurting now.',
                 'Children usually do better in the morning, when they are fresh. The clinic is open 7 days, so a '
                 "Saturday or Sunday visit doesn't mean missing school."]),
               ('Looking for a children\'s dentist near you?',
                ['Parents often search for a pediatric dentist when what they want is a calm dentist who is good with '
                 'children, close to home, and open at weekends. At our Rajouri Garden clinic children are seen by '
                 'appointment, so the visit is not rushed and there is no long wait in a crowded room.',
                 ['Short first visits, so the chair is not scary next time.',
                  'Tooth-coloured fillings, milk-tooth root canals and crowns when they are needed.',
                  'Laughing gas for children who are anxious.',
                  'Parents stay in the room.'],
                 'Families come from Rajouri Garden, Tagore Garden, <a href="/dentist-tilak-nagar.html">Tilak '
                 'Nagar</a>, <a href="/dentist-janakpuri.html">Janakpuri</a>, <a '
                 'href="/dentist-punjabi-bagh.html">Punjabi Bagh</a> and <a href="/dentist-west-delhi.html">across '
                 'West Delhi</a>. Tell us your child\'s age and what is worrying you when you message, and we will '
                 'book the right slot.']),
               ('Why milk teeth are worth saving',
                ['Milk teeth hold the space for the adult teeth coming up underneath. If one is lost too early, the '
                 'teeth beside it drift and the adult tooth can come in crooked. A decayed milk tooth can also hurt '
                 'and get infected just like an adult tooth.',
                 ['Fillings: tooth-coloured fillings for small and medium cavities.',
                  'Root canal for milk teeth: when decay reaches the nerve, the tooth can often be saved instead of '
                  'pulled out.',
                  'Crowns: a badly broken-down milk tooth gets a cap so it lasts until the adult tooth replaces '
                  'it.']]),
               ('Early braces checks',
                ['An orthodontic check around age 7 or 8 shows whether the jaws are growing in a good direction. '
                 'Some problems, like a narrow upper jaw or a crossbite, are easier to correct while a child is '
                 'still growing. Many children need nothing yet, and we simply check again later. See <a '
                 'href="/braces-cost-delhi.html">braces for children and adults</a>.']),
               ('Looking after your child\'s teeth at home',
                [['Brush twice a day from the first tooth. Under 3, a smear of fluoride toothpaste the size of a '
                  'grain of rice; from 3 to 6, a pea-sized amount.',
                  'Brush for them until they can tie their own shoelaces. Most children miss the back teeth.',
                  "Don't put a baby to sleep with a bottle of milk or juice. It pools around the front teeth all "
                  'night and is one of the commonest causes of decay we see in toddlers.',
                  'Keep sweets and biscuits to mealtimes rather than through the day. How often teeth meet sugar '
                  'matters more than how much.',
                  'Thumb-sucking or a dummy is fine in small children. If it carries on after the adult front teeth '
                  'start coming in, around 6 or 7, mention it at the next check-up.']]),
               ('If your child knocks out or breaks a tooth',
                ['Falls on the playground are common. For a <strong>milk tooth</strong> that is knocked out, '
                 "don't try to put it back, as that can harm the adult tooth underneath. Bring your child in so we "
                 'can check the area.',
                 'An <strong>adult tooth</strong> that is knocked out is an emergency. Hold it by the white top, not '
                 'the root, rinse it briefly if dirty, and put it back in the socket if you can, or carry it in a '
                 'cup of milk. Then call 87449 85976 and come straight in. The sooner it goes back, the better its '
                 'chance. See <a href="/toothache-emergency-dentist-rajouri-garden.html">same-day dental '
                 'emergencies</a>.']),
               ('For nervous children',
                ['Laughing gas (nitrous oxide) is a mild sedative breathed through a small nose mask. Your child '
                 'stays awake and can talk, but feels calm and a bit floaty. It wears off within minutes after the '
                 'mask comes off, so they can go home normally.'])],
  'facts': [('Parents', 'Welcome in the room'),
            ('Laughing gas', 'For nervous children'),
            ('Weekends', 'Open Saturday and Sunday')],
  'faq': [('When should my child first see a dentist?',
           'By their first birthday, or within six months of the first tooth coming in. An early visit is short and '
           'easy, and it means problems are caught while they are small.'),
          ('Do milk teeth really need a root canal?',
           'Sometimes, yes. A milk tooth that falls out years too early can cause crowding of the adult teeth. If '
           'the nerve is infected but the tooth can be saved, a root canal for milk teeth keeps it in place until it '
           'falls out naturally.'),
          ('How do I choose a dentist for my child?',
           'Look for someone who explains things to your child, not just to you, does not rush the first visit, and '
           'tells you which treatment can wait. Ask whether parents can stay in the room and whether laughing gas is '
           'available for nervous children. At our clinic the answer to both is yes.'),
          ('Is laughing gas safe for children?',
           'Nitrous oxide is a mild sedative widely used for children. Your child stays awake, and the effect wears '
           'off within minutes after the mask comes off.'),
          ('At what age can children get braces?',
           'Most full braces start once the adult teeth are in, usually between 11 and 14. An earlier check at 7 or '
           '8 tells you whether any treatment is needed sooner.'),
          ('My child has a black spot on a tooth. Is it a cavity?',
           'It might be. Brown or black spots on milk teeth are often early decay, though some are just staining. A '
           'quick look in the chair tells the difference, and a small cavity found early only needs a small '
           'filling.'),
          ('What should I do if my child knocks out a tooth?',
           "If it is a milk tooth, don't put it back; bring your child in for a check. If it is an adult tooth, put "
           'it back in the socket or keep it in milk, and come straight to the clinic. Call 87449 85976 on the '
           'way.'),
          ("Can I book my child's visit on a Sunday?",
           'Yes. Our Rajouri Garden clinic is open 7 days, 10 am to 7 pm. WhatsApp 80767 77307 to book.')],
  'cta': "Book your child's check-up"},
 {'slug': 'wisdom-tooth-removal-cost-delhi.html',
  'wa': 'Wisdom tooth',
  'name': 'Wisdom tooth removal',
  'title': "Wisdom Tooth Removal Cost in Delhi: Impacted Wisdom Tooth Surgery | Dr Sobti's Dental Care",
  'desc': 'Wisdom tooth extraction in Rajouri Garden, West Delhi: CBCT scan before surgery, local anaesthetic, '
          'laughing gas if you are nervous. Simple and impacted wisdom teeth.',
  'label': 'Treatments · Wisdom tooth removal',
  'h1': 'Wisdom tooth removal in Delhi',
  'intro': "Simple and surgical removal of wisdom teeth, including impacted ones, at Dr Sobti's Dental Care, Rajouri "
           'Garden. Before surgery we check where the tooth sits and how close it is to the nerve on a 3D CBCT scan, '
           'taken in the clinic.',
  'sections': [('Does it need to come out?',
                ['Not every wisdom tooth has to be removed. A healthy one that has come up straight and can be '
                 'cleaned is fine to keep. It is usually better out if:',
                 ['it keeps getting swollen and painful, or the gum over it gets infected;',
                  'food packs behind it and the tooth in front is starting to decay;',
                  'it is growing sideways into the next tooth;',
                  'it is decayed and too far back to fill well.']]),
               ('Swollen gum around a wisdom tooth',
                ['When a wisdom tooth is only partly through, a flap of gum sits over it. Food and bacteria get '
                 'trapped underneath, and the gum swells and hurts. Dentists call this pericoronitis. It often flares '
                 'up when you are run down or have a cold.',
                 ['Rinse gently with warm salt water after meals and brush the area carefully, even if it is sore.',
                  'An ordinary painkiller helps. Don\'t put aspirin or clove on the gum, as it can burn it.',
                  'Come in if it does not settle in a day or two. We clean under the flap and decide whether '
                  'medicine is needed.'],
                 'Come the same day if you have a fever, cannot open your mouth properly, or find it hard to '
                 'swallow. If it keeps coming back, removing the tooth is usually the lasting fix.']),
               ('Who does the surgery',
                ['Wisdom tooth surgery at the clinic is done by Dr Pushkar Sobti, our lead surgeon. He has an MDS '
                 'and postgraduate training in oral implantology, has been in practice since 2009, and does the '
                 'clinic\'s implant and surgical work. Impacted and sideways teeth are planned on a 3D scan first, '
                 'and he talks you through the plan before the day.']),
               ('Why we scan first',
                ['Lower wisdom teeth often sit close to the nerve that gives feeling to the lip and chin. A normal '
                 "X-ray is flat, so it can't show how close. A CBCT scan shows the tooth and the nerve in 3D, and "
                 'the surgery is planned around it. The scanner is in our clinic, so this is done in the same '
                 'visit.']),
               ('On the day',
                ['The area is numbed with a local anaesthetic, so you feel pressure but not pain. If you are '
                 'nervous, laughing gas helps you relax while you stay awake. An erupted wisdom tooth often comes '
                 'out in a few minutes. An impacted one needs a small cut in the gum, and the tooth may be taken out '
                 'in pieces so less bone is removed. Fine surgical work is done under magnification.']),
               ('Healing at home',
                [['Some swelling for two to three days is normal. A cold pack on the cheek helps on the first day.',
                  'Eat soft, cool food for the first day or two and chew on the other side: curd, khichdi, dal, '
                  'mashed potato, idli, lukewarm soup. Skip very hot, spicy or crunchy food until it is '
                  'comfortable.',
                  "Don't smoke, spit hard or use a straw for a few days, so the clot stays in place.",
                  'Most people are back at work in a day or two. Stitches, if any, come out after about a week.'],
                 'If anything worries you while it heals, WhatsApp us on 80767 77307.'])],
  'facts': [('Scan', 'CBCT in the clinic'),
            ('Comfort', 'Local anaesthetic, laughing gas if needed'),
            ('Back to work', 'Usually in 1 to 2 days')],
  'faq': [('How much does wisdom tooth removal cost in Delhi?',
           'It depends on whether the tooth has come up or is impacted in the bone. Send us a WhatsApp message on '
           '80767 77307 or call 87449 85976. The front desk will check with the doctor and tell you the cost for '
           'your case.'),
          ('Who will remove my wisdom tooth?',
           'Dr Pushkar Sobti, the clinic\'s lead surgeon, at our Rajouri Garden clinic. He plans impacted wisdom '
           'teeth on a CBCT scan before the surgery.'),
          ('Does wisdom tooth removal hurt?',
           'Not during the procedure, because the area is numb. Afterwards it is sore for a few days, and normal '
           'painkillers usually manage it. Laughing gas is available if you are anxious.'),
          ('Should all four wisdom teeth be removed?',
           'Only the ones causing trouble or likely to. A healthy wisdom tooth that has come up straight can stay.'),
          ('Why do I need a CBCT scan for a wisdom tooth?',
           'Lower wisdom teeth are often close to a nerve. The 3D scan shows exactly how close, so the surgery can '
           'be planned safely.'),
          ('How long does wisdom tooth pain last?',
           'Pain from a swollen gum over a wisdom tooth usually eases in a few days once the area is kept clean, '
           'but it tends to come back. After removal, soreness is worst on the second or third day and settles '
           'within about a week. Pain that gets worse after day three should be checked.'),
          ('Can a wisdom tooth cause fever?',
           'Yes, an infected gum around a wisdom tooth can cause a mild fever along with swelling and difficulty '
           'opening the mouth. That needs a dentist the same day.'),
          ('What can I eat after wisdom tooth extraction?',
           'Soft, cool or lukewarm food for the first day or two: curd, khichdi, dal, mashed potato, idli or soup. '
           'Avoid hot drinks, spicy food and anything crunchy, and do not use a straw.'),
          ('How long does it take to heal?',
           'Swelling settles in two to three days and most people go back to work in a day or two. The gum fully '
           'heals over a few weeks.')],
  'cta': 'Book a wisdom tooth check'}]

# New keyword pages (Dr, 25 Nov 2026, Semrush research): "zirconia crown" 18,100/mo and "tooth bridge cost" 5,400/mo.
# No prices on new pages (Dr, 22 Nov 2026): the starting crown price stays on dental-crown-cost-delhi.html only.
GENERAL_PAGES += [
 {'slug': 'zirconia-crowns-delhi.html',
  'wa': 'Zirconia crowns',
  'name': 'Zirconia crowns',
  'title': "Zirconia Crowns in Delhi, Made in Our Own Lab | Dr Sobti's",
  'desc': 'Zirconia crowns (zirconium caps) in Rajouri Garden, Delhi: scanned, designed and milled in our own lab. '
          'Monolithic and layered. Message or call to ask the cost.',
  'label': 'Treatments · Zirconia crowns',
  'h1': 'Zirconia crowns in Delhi',
  'intro': 'A zirconia crown is a tooth-coloured cap with no metal inside, strong enough for the back teeth. At Dr '
           "Sobti's Dental Care in Rajouri Garden we scan your tooth, design the crown and mill it in our own lab on "
           'the same floor, so nothing is sent out and the person making it can see your teeth.',
  'sections': [('What zirconia is',
                ['Zirconia (zirconium oxide) is a ceramic, not a metal. It is white, it does not corrode, and it is '
                 'one of the toughest materials used for teeth. You will also hear it called a zirconium crown or a '
                 'zirconia cap. It is the same thing.',
                 'Because there is no metal under it, a zirconia crown does not leave the grey line at the gum that '
                 'older metal-ceramic crowns often show after a few years.']),
               ('Two kinds of zirconia crown',
                [['<strong>Monolithic (full) zirconia</strong>: milled from one solid block. This is the strongest '
                  'option, and the one we suggest for molars, for people who grind their teeth, and for crowns on '
                  'implants.',
                  '<strong>Layered zirconia</strong>: a zirconia base with porcelain built up over it by hand, so it '
                  'catches the light more like natural enamel. It suits teeth that show when you smile.'],
                 'For a single front tooth, an E-max (glass ceramic) crown sometimes looks more natural still. We '
                 'will show you both and tell you which we would choose for that tooth, and why.']),
               ('When you might need one',
                [['after a root canal on a back tooth, so it does not crack later;',
                  'when a large filling has broken or a tooth has cracked;',
                  'to replace an old metal-ceramic crown that has gone dark at the gum;',
                  'as part of a <a href="/dental-bridge-delhi.html">dental bridge</a> for a missing tooth;',
                  'on top of a dental implant. See <a href="/implant-crowns-bridges-rajouri-garden.html">implant '
                  'crowns and bridges</a>.']]),
               ('How we make it here',
                ['Your tooth is shaped and recorded with an intraoral scanner, so there are no trays of impression '
                 'paste. The crown is designed on screen around your bite, milled from a zirconia disc, and then '
                 'fired in our sintering furnace, where it hardens and shrinks to its final size. After that it is '
                 'stained to match your teeth and glazed.',
                 'All of this happens at Titanium Arts Dental Studio, <a href="/lab.html">our in-house lab</a>. If '
                 'the shade or shape needs a small change at the try-in, it is done the same day instead of waiting '
                 'for an outside lab.']),
               ('What decides the cost',
                ['We don\'t quote a price for a crown before we have seen the tooth, because a few things change it:',
                 ['monolithic or layered zirconia, and the grade of zirconia used;',
                  'whether the tooth first needs a root canal or a core build-up;',
                  'one crown, or several joined together as a bridge;',
                  'a crown on your own tooth or on an implant.'],
                 'Our starting crown prices are on the <a href="/dental-crown-cost-delhi.html">dental crown cost in '
                 'Delhi</a> page. For your own tooth, send a WhatsApp message, and a photo or X-ray helps.']),
               ('Looking after it',
                ['A zirconia crown cannot decay, but the tooth under it can, right at the edge. Brush twice a day, '
                 'clean between the teeth, and come for check-ups. If you grind at night, a night guard protects the '
                 'crown and the teeth it bites against.'])],
  'facts': [('Material', 'Zirconia, metal-free'),
            ('Types', 'Monolithic and layered'),
            ('Scan', 'Intraoral scanner, no impression trays'),
            ('Made in', 'Our own lab, same floor'),
            ('Warranty', 'On every crown')],
  'faq': [('What is a zirconia crown?',
           'A tooth-coloured cap made from zirconia, a very strong ceramic with no metal in it. It covers a damaged or '
           'root-canal-treated tooth, or sits on an implant.'),
          ('Is zirconia better than a metal-ceramic crown?',
           'For most people, yes. It has no metal to show through at the gum, it is stronger than the porcelain on a '
           'metal-ceramic crown, and it does not chip as easily. We only make metal-free crowns.'),
          ('How long does a zirconia crown last?',
           'With good brushing and regular check-ups, many years. Crowns usually fail because of decay or gum disease '
           'at the edge, not because the zirconia breaks, and both can be prevented.'),
          ('Zirconia or E-max: which is better?',
           'Zirconia is stronger, so it suits back teeth and grinders. E-max lets more light through, so it can look '
           'more natural on a front tooth. We will suggest one for each tooth after the check-up.'),
          ('What is the zirconia cap price at your clinic?',
           'It depends on the tooth and the type of zirconia. Starting prices are on our <a '
           'href="/dental-crown-cost-delhi.html">crown cost page</a>. For your case, WhatsApp 80767 77307 or call '
           '87449 85976 and the front desk will check with the doctor.'),
          ('Does getting a crown hurt?',
           'No. The tooth is numbed before it is shaped. It may feel a little sensitive for a day or two after the '
           'crown goes on.')],
  'cta': 'Ask about a zirconia crown'},
 {'slug': 'dental-bridge-delhi.html',
  'wa': 'Dental bridge',
  'name': 'Dental bridges',
  'title': "Dental Bridge in Delhi: Tooth Bridge Types and Cost | Dr Sobti's",
  'desc': 'Tooth bridges for a missing tooth in Rajouri Garden, Delhi: zirconia and E-max bridges from our own lab, '
          'bonded bridges and bridges on implants. Ask the cost on WhatsApp.',
  'label': 'Treatments · Dental bridges',
  'h1': 'Dental bridge in Delhi',
  'intro': 'A bridge fills the gap left by a missing tooth with a fixed false tooth, held by the teeth on either side. '
           "At Dr Sobti's Dental Care in Rajouri Garden, bridges are designed and milled in our own lab, and we tell "
           'you honestly whether a bridge or an implant suits your gap better.',
  'sections': [('How a bridge works',
                ['A standard bridge is three crowns joined together. The two outer crowns fit over the teeth beside '
                 'the gap, and the middle one is the new tooth. It is cemented in place, so it does not come out.',
                 'To make room for those outer crowns, the neighbouring teeth have to be shaped down. That is the '
                 'main thing to weigh up before choosing a bridge.']),
               ('Types of bridge we make',
                [['<strong>Zirconia bridge</strong>: strong and metal-free, our usual choice for back teeth.',
                  '<strong>E-max or layered bridge</strong>: for front teeth, where the look matters most.',
                  '<strong>Bonded (Maryland) bridge</strong>: a false tooth with small wings glued to the back of '
                  'the teeth beside it. Very little drilling, and useful for a single front tooth in the right bite.',
                  '<strong>Bridge on implants</strong>: when several teeth are missing, a bridge can sit on two or '
                  'more implants instead of on your own teeth. See <a '
                  'href="/implant-crowns-bridges-rajouri-garden.html">implant crowns and bridges</a>.']]),
               ('Bridge or implant?',
                ['Both give you a fixed tooth. The difference is what happens to the teeth around the gap.',
                 ['A bridge is quicker, needs no surgery and is usually done in about a week. But it relies on the '
                  'teeth beside the gap, and they have to be shaped for crowns.',
                  'An implant replaces the root of the missing tooth, leaves the neighbouring teeth untouched and '
                  'helps keep the bone in the gap. It takes a few months to heal before the final tooth.'],
                 'If the teeth beside the gap already have large fillings or crowns, a bridge often makes good sense. '
                 'If they are healthy and untouched, we will usually talk to you about an implant first. Dr Pushkar '
                 'Sobti places implants at the clinic; read more about <a href="https://dentalimplantsdelhi.com/">dental '
                 'implants in Delhi</a>.']),
               ('What decides the cost',
                ['A bridge is priced by the number of teeth in it, so a three-tooth bridge costs about the same as '
                 'three crowns. Beyond that it depends on:',
                 ['the material: zirconia, E-max or layered;',
                  'whether a supporting tooth needs a root canal first;',
                  'a bridge on your own teeth or on implants.'],
                 'Send a WhatsApp message with a photo of the gap, or an X-ray if you have one, and the front desk '
                 'will check with the doctor. You get the full cost in writing after the check-up.']),
               ('Made in our own lab',
                ['Your teeth are scanned, the bridge is designed on screen and milled at Titanium Arts Dental '
                 'Studio, <a href="/lab.html">our lab</a> on the same floor. The fit and shade are checked in your '
                 'mouth before it is finished, and small changes are made the same day.']),
               ('Looking after a bridge',
                ['Food can collect under the false tooth, so it needs cleaning underneath every day. We show you how '
                 'with a floss threader or a water flosser. With that and regular check-ups, a bridge lasts many '
                 'years.'])],
  'facts': [('Materials', 'Zirconia, E-max, layered'),
            ('Visits', 'Usually two, about a week apart'),
            ('Made in', 'Our own lab, same floor'),
            ('Also', 'Bonded bridges and bridges on implants')],
  'faq': [('What is a tooth bridge?',
           'A fixed false tooth joined to crowns on the teeth either side of the gap. It is cemented in, so it does '
           'not come out like a denture.'),
          ('How much does a tooth bridge cost?',
           'It depends on how many teeth the bridge covers and the material. Send us a WhatsApp message on 80767 '
           '77307 or call 87449 85976, and the front desk will check with the doctor and tell you the cost for your '
           'case.'),
          ('Is a bridge or an implant better for one missing tooth?',
           'If the teeth beside the gap are healthy, an implant usually is, because those teeth are left alone. If '
           'they already need crowns, a bridge can be the simpler choice. We explain both after the check-up.'),
          ('How long does a dental bridge last?',
           'Many years, if you clean under it every day and come for check-ups. Bridges usually fail when a '
           'supporting tooth decays, which is why cleaning under the bridge matters.'),
          ('Does getting a bridge hurt?',
           'No. The teeth are numbed before they are shaped. They may feel sensitive for a few days afterwards.'),
          ('The tooth was taken out years ago. Can I still get a bridge?',
           'Often, yes. Teeth sometimes drift into an old gap, so we check the space and bite on a scan first.')],
  'cta': 'Ask about a bridge'},
]

# TMJ / jaw pain (Dr confirmed 25 Nov 2026 that the clinic treats it). "tmj specialist near me" 1,900/mo,
# "jaw pain near ear" 1,900/mo. No price, no doctor named.
GENERAL_PAGES += [
 {'slug': 'tmj-jaw-pain-treatment-delhi.html',
  'wa': 'Jaw pain / TMJ',
  'name': 'TMJ and jaw pain',
  'title': "TMJ and Jaw Pain Treatment in Delhi | Dr Sobti's Dental Care",
  'desc': 'Jaw pain near the ear, clicking or locking? TMJ treatment in Rajouri Garden, Delhi: bite check, CBCT, '
          'night guards and splints. Open 7 days.',
  'label': 'Treatments · TMJ and jaw pain',
  'h1': 'TMJ and jaw pain treatment in Delhi',
  'intro': 'Pain in front of the ear, a jaw that clicks or gets stuck, or a dull ache when you wake up are often '
           "problems with the jaw joint (the TMJ) or the chewing muscles. At Dr Sobti's Dental Care in Rajouri "
           'Garden we look at your bite, your teeth and the joint itself, and start with the simplest treatment that '
           'can help.',
  'sections': [('Signs it may be your jaw joint',
                [['pain in front of the ear or along the jaw, often worse when chewing;',
                  'clicking or popping when you open your mouth;',
                  'the jaw getting stuck, or not opening as wide as before;',
                  'headaches at the temples or a tired jaw in the morning;',
                  'teeth that feel sore or worn flat, often from grinding or clenching at night.'],
                 'Jaw pain can also come from a tooth, an infected wisdom tooth, sinus trouble or an ear problem. '
                 'Part of the check-up is ruling those out, so you are not treated for the wrong thing.']),
               ('Common causes',
                ['Most jaw pain comes from the muscles rather than the joint. Clenching and grinding, often during '
                 'sleep or at times of stress, overworks them. A bite that has changed after lost teeth, a high '
                 'filling or crown, an old injury, or wear in the joint itself can all play a part.']),
               ('How we check it',
                [['We ask when it hurts, what makes it worse, and whether anyone has heard you grind at night.',
                  'We feel the joint and muscles, and watch how the jaw opens and closes.',
                  'We check the bite and look for wear on the teeth.',
                  'If the joint needs a closer look, a CBCT 3D scan is taken in the clinic, on the same visit.']]),
               ('Treatment',
                ['Most people get better without surgery. Depending on what we find, treatment may include:',
                 ['<strong>A night guard or splint</strong>: a thin, custom-fitted appliance worn at night that '
                  'takes the load off the joint and protects the teeth. It is made from a scan of your teeth.',
                  '<strong>Bite correction</strong>: adjusting a high filling or crown, or replacing missing back '
                  'teeth so the jaw is supported evenly.',
                  '<strong>Home care</strong>: soft food for a while, warm compresses, simple jaw exercises, and '
                  'avoiding gum chewing and very wide yawns.',
                  '<strong>Short courses of medicine</strong> for pain and muscle spasm, when needed.'],
                 'If the joint itself is badly damaged, we will tell you and refer you for specialist care.']),
               ('When to come in soon',
                ['If your jaw is locked open or shut, or the pain started after a fall or a blow to the face, call us '
                 'the same day. The clinic is open all seven days, 10 am to 7 pm.'])],
  'facts': [('Scan', 'CBCT in the clinic if needed'),
            ('Appliances', 'Night guards and splints, made from a scan'),
            ('First step', 'Bite and joint check'),
            ('Open', '7 days, 10 am to 7 pm')],
  'faq': [('What causes jaw pain near the ear?',
           'Often the jaw joint (TMJ) or the chewing muscles, usually from clenching or grinding. It can also be a '
           'tooth, a wisdom tooth, the sinuses or the ear, which is why the jaw and teeth are checked first.'),
          ('Is TMJ treated by a dentist?',
           'Yes. Most jaw joint and jaw muscle problems are linked to the bite and to grinding, and the first '
           'treatments, such as a night guard or bite correction, are done by a dentist.'),
          ('Will a night guard help my jaw pain?',
           'For many people who clench or grind, yes. A custom-fitted guard spreads the load and lets the muscles '
           'rest at night. Ready-made sports guards from a shop are not the same thing.'),
          ('My jaw clicks but does not hurt. Do I need treatment?',
           'Usually not. A painless click is common. Come in if it starts to hurt, gets stuck, or you cannot open '
           'fully.'),
          ('How much does TMJ treatment cost?',
           'It depends on what is causing it and what you need. Send us a WhatsApp message on 80767 77307 or call '
           '87449 85976, and the front desk will check with the doctor. You get the cost in writing after the '
           'check-up.')],
  'cta': 'Ask about jaw pain'},
]


# Videos per page (ids from videos_data.py)
GENERAL_VIDEOS = {
    "dental-crown-cost-delhi.html": ["2_e0jS8wVsg", "fvKcdFYR3R8"],
    "root-canal-cost-delhi.html": ["kPXjCugNphI", "K6o1xrWnsJ4"],
    "teeth-cleaning-cost-delhi.html": ["Q4XgYfekrpw", "Vu4W2Kl_Mvs"],
    "kids-dentist-delhi.html": ["HMKI76NpUCw", "K6o1xrWnsJ4", "4pk7Kov41sQ", "kQDuNdLutes"],
    "wisdom-tooth-removal-cost-delhi.html": ["a3YGzvm1YsU", "kQDuNdLutes"],
}


# General dentistry push (Dr, 5 Dec 2026: "We have no general treatment patient now... need to push on google").
# The Google Smart campaign for general dentistry lands on this site. Semrush India, 5 Dec 2026: "tooth pain treatment"
# 1,300/mo, "emergency dentist near me" 590, "tooth extraction near me" 320, "tooth filling near me" 260,
# "dentist open now near me" 3,600. No prices on these new pages (Dr, 22 Nov 2026), no doctor named for routine care.
GENERAL_PAGES += [
 {'slug': 'toothache-emergency-dentist-rajouri-garden.html',
  'wa': 'Tooth pain',
  'name': 'Tooth pain and dental emergencies',
  'title': "Tooth Pain? Emergency Dentist in Rajouri Garden, West Delhi | Dr Sobti's Dental Care",
  'desc': 'Toothache, swelling, a broken tooth or a lost filling? Dentist in Rajouri Garden open 7 days, 10 am to '
          '7 pm. Call before you come and we try to see you the same day.',
  'label': 'Treatments · Tooth pain',
  'h1': 'Tooth pain? Dentist in Rajouri Garden, open 7 days',
  'intro': "Toothache, a swollen face, a broken tooth or a cap that has come off: call Dr Sobti's Dental Care before "
           'you set out. We are open every day, Sunday included, from 10 am to 7 pm, and we try to fit in anyone in '
           'pain the same day.',
  'sections': [('What we see most days',
                [['<strong>Toothache</strong>, sharp or throbbing, often worse at night or with something hot or cold;',
                  '<strong>swelling</strong> of the gum or face, usually from an infected tooth;',
                  '<strong>a broken or chipped tooth</strong>, or a filling that has fallen out;',
                  '<strong>a cap or crown that has come off</strong>;',
                  '<strong>a painful wisdom tooth</strong>, or a sore, swollen gum at the back of the mouth;',
                  '<strong>a tooth knocked out</strong> or pushed loose in a fall or at sport;',
                  '<strong>a child with toothache</strong>, including in milk teeth.']]),
               ('Before you reach us',
                [['For toothache, rinse with warm salt water and take a painkiller you normally use, as written on '
                  'the pack. Don\'t put an aspirin on the gum: it burns the gum.',
                  'For swelling, hold a cold pack on the outside of the cheek. Don\'t use a hot pack.',
                  'For a knocked-out adult tooth, pick it up by the white top, not the root. Rinse it briefly, then '
                  'put it back in place or keep it in a cup of milk, and come straight in. The first hour matters '
                  'most.',
                  'For a broken tooth or a cap that came off, keep the piece or the cap and bring it with you.'],
                 '<strong>Go to a hospital emergency straight away</strong> if the swelling is spreading to the eye '
                 'or neck, you find it hard to swallow or breathe, or you have a high fever with the swelling. These '
                 'need hospital care first.']),
               ('What happens at the visit',
                ['First we find the cause. Tooth pain can come from a deep cavity, an infected nerve, a cracked '
                 'tooth, the gum, a wisdom tooth or even the sinus. We look, and take an X-ray, or a CBCT 3D scan in '
                 'the clinic if a closer look is needed.',
                 'Then we deal with the pain, usually on the same visit. Depending on the tooth, that can be a '
                 'filling, starting a <a href="/root-canal-cost-delhi.html">root canal</a> to clean out the infected '
                 'nerve, draining an abscess, recementing a cap, or taking out a tooth that can\'t be saved. Everything '
                 'is done under local anaesthetic, and laughing gas is there if you are nervous.',
                 'Before any longer treatment you get the plan and the cost in writing, so the rest can be booked '
                 'at a time that suits you.']),
               ('Why painkillers and antibiotics alone don\'t fix it',
                ['They can quieten the pain for a few days, but the cause is still inside the tooth. The pain usually '
                 'comes back, often worse, and a small problem that needed a filling can turn into one that needs a '
                 'root canal or an extraction. It is worth getting the tooth looked at even if the pain has settled.'])],
  'facts': [('Open', '7 days, Sunday included, 10 am to 7 pm'),
            ('Same day', 'We try to see people in pain the same day. Call first.'),
            ('X-ray and CBCT', 'In the clinic'),
            ('Comfort', 'Local anaesthetic, laughing gas if needed')],
  'faq': [('Can I see a dentist today for tooth pain?',
           'Call us on 87449 85976 or WhatsApp 80767 77307. We try to fit in anyone in pain the same day, so call '
           'before you come and the front desk will give you the earliest time.'),
          ('Are you open on Sunday?',
           'Yes. The Rajouri Garden clinic is open all seven days, 10 am to 7 pm.'),
          ('Are you open 24 hours?',
           'No, we are open from 10 am to 7 pm every day. If you have severe swelling, trouble breathing or '
           'swallowing, or an injury to the face at night, go to the nearest hospital emergency.'),
          ('My tooth pain stopped. Do I still need to come?',
           'Usually yes. Pain that stops on its own can mean the nerve inside the tooth has died, and the '
           'infection can carry on without pain. A quick check and an X-ray will tell.'),
          ('Will you take the tooth out?',
           'Only if it can\'t be saved. Most painful teeth can be kept with a filling or a root canal, and we will '
           'explain the options before anything is done.'),
          ('How much does emergency treatment cost?',
           'It depends on what the tooth needs. Send us a WhatsApp message on 80767 77307 or call 87449 85976. '
           'After the check-up you get the cost in writing before anything is done.')],
  'cta': 'Tell us about your tooth'},

 {'slug': 'tooth-filling-rajouri-garden.html',
  'wa': 'Tooth filling',
  'name': 'Tooth fillings',
  'title': "Tooth Filling in Rajouri Garden: Tooth-Coloured Fillings | Dr Sobti's Dental Care",
  'desc': 'Tooth-coloured fillings for cavities, broken teeth and old silver fillings at Dr Sobti\'s Dental Care, '
          'Rajouri Garden, West Delhi. Open 7 days, 10 am to 7 pm.',
  'label': 'Treatments · Fillings',
  'h1': 'Tooth fillings in Rajouri Garden',
  'intro': 'A cavity caught early needs only a small filling. At Dr Sobti\'s Dental Care in Rajouri Garden we use '
           'tooth-coloured fillings that match your tooth, and most fillings are done in one short visit.',
  'sections': [('Signs you may need a filling',
                [['a twinge with cold water, ice cream or sweets;',
                  'food getting stuck in the same place every time;',
                  'a dark spot or a small hole you can feel with your tongue;',
                  'a sharp edge where a bit of tooth or an old filling has broken.'],
                 'Small cavities often don\'t hurt at all, which is why they are usually found at a check-up or on an '
                 'X-ray.']),
               ('Tooth-coloured fillings',
                ['We use composite, a tooth-coloured material that bonds to the tooth. It is shaded to match, so the '
                 'filling is hard to see, and because it sticks to the tooth we remove less healthy tooth than an old '
                 'silver filling needed.',
                 'If you have old silver fillings that are cracked or leaking, we can replace them. A tooth with a very '
                 'large cavity may need an inlay or a <a href="/dental-crown-cost-delhi.html">crown</a> made in our own '
                 'lab instead, because a big filling can crack.']),
               ('The visit',
                ['The tooth is numbed so you don\'t feel the work. The decay is cleaned out, the filling is placed in '
                 'layers and hardened with a blue light, then shaped so your bite feels normal. You can eat as soon '
                 'as the numbness wears off.']),
               ('When it is more than a filling',
                ['If the decay has reached the nerve, the tooth usually aches on its own or keeps you up at night. '
                 'Then a filling is not enough and the tooth needs a <a href="/root-canal-cost-delhi.html">root '
                 'canal</a>. That is the main reason to fill a cavity while it is still small.',
                 'Children\'s milk teeth get fillings too. See <a href="/kids-dentist-delhi.html">children\'s '
                 'dentistry</a>.'])],
  'facts': [('Material', 'Tooth-coloured composite'),
            ('Visits', 'Usually one'),
            ('Comfort', 'Local anaesthetic, laughing gas if needed')],
  'faq': [('How long does a tooth filling take?',
           'Usually 20 to 45 minutes for one tooth, depending on the size and where it is.'),
          ('Does getting a filling hurt?',
           'The tooth is numbed first, so you feel pressure and vibration but not pain. It may feel a little '
           'sensitive for a few days afterwards.'),
          ('How long do tooth-coloured fillings last?',
           'Many years with good brushing and regular check-ups. Very large fillings on back teeth wear faster, and '
           'for those a crown may last longer.'),
          ('Can you replace my old silver fillings?',
           'Yes, if they are cracked, leaking or decayed around the edges. We check them first and only replace '
           'the ones that need it.'),
          ('How much does a filling cost?',
           'It depends on the size of the cavity and the tooth. Send us a WhatsApp message on 80767 77307 or call '
           '87449 85976. After the check-up you get the cost in writing before anything is done.')],
  'cta': 'Ask about a filling'},

 {'slug': 'tooth-extraction-rajouri-garden.html',
  'wa': 'Tooth extraction',
  'name': 'Tooth extraction',
  'title': "Tooth Extraction in Rajouri Garden, West Delhi | Dr Sobti's Dental Care",
  'desc': 'Gentle tooth removal at Dr Sobti\'s Dental Care, Rajouri Garden: local anaesthetic, laughing gas if you '
          'are nervous, and options to replace the tooth. Open 7 days.',
  'label': 'Treatments · Extraction',
  'h1': 'Tooth extraction in Rajouri Garden',
  'intro': 'We save a tooth whenever we sensibly can. When one can\'t be saved, it is taken out gently under local '
           'anaesthetic at our Rajouri Garden clinic, with laughing gas if you are nervous.',
  'sections': [('When a tooth needs to come out',
                [['it is broken or decayed too far to repair;',
                  'it is very loose because of gum disease;',
                  'an infection keeps coming back even after treatment;',
                  'a wisdom tooth is causing trouble (see <a href="/wisdom-tooth-removal-cost-delhi.html">wisdom tooth '
                  'removal</a>);',
                  'a milk tooth won\'t fall out and is blocking the adult tooth, or braces need the space.'],
                 'If there is a reasonable way to keep the tooth, such as a <a href="/root-canal-cost-delhi.html">root '
                 'canal</a> and a crown, we will tell you first, with the pros and cons of each.']),
               ('On the day',
                ['The tooth and gum are numbed, so you feel pushing but not pain. Most extractions take a few '
                 'minutes. A broken tooth or a tooth with curved roots may be taken out in parts so less bone is '
                 'disturbed. If the roots are close to a nerve or the sinus, we check on a CBCT 3D scan in the '
                 'clinic first.']),
               ('Afterwards',
                [['Bite on the gauze for 30 to 45 minutes.',
                  'Eat soft, cool food for the rest of the day and chew on the other side.',
                  'Don\'t smoke, spit hard or use a straw for two or three days, so the clot stays in place.',
                  'Some soreness for a day or two is normal and normal painkillers usually manage it.'],
                 'If anything worries you while it heals, WhatsApp us on 80767 77307.']),
               ('Replacing the tooth',
                ['A gap at the back lets the teeth beside it tip and the opposite tooth drift. You can fill it with '
                 'a <a href="/dental-bridge-delhi.html">bridge</a>, a denture, or a '
                 '<a href="https://dentalimplantsdelhi.com/">dental implant</a>. Sometimes an implant can be placed on '
                 'the same day the tooth comes out. We talk this through before the extraction, so you can plan.'])],
  'facts': [('Comfort', 'Local anaesthetic, laughing gas if needed'),
            ('Scan', 'CBCT in the clinic when roots are near a nerve or the sinus'),
            ('After', 'Most people are back to normal the next day')],
  'faq': [('Does tooth extraction hurt?',
           'Not during it, because the area is numb. It is sore for a day or two afterwards, and normal painkillers '
           'usually manage it.'),
          ('Can my tooth be saved instead?',
           'Often, yes. Many painful teeth can be kept with a root canal and a crown. We check first and tell you '
           'honestly whether saving it makes sense.'),
          ('How long does healing take?',
           'The gum closes over in one to two weeks. The bone underneath takes a few months to fill in fully.'),
          ('Can I get an implant on the same day?',
           'Sometimes, if the bone and gum are healthy. This is planned on a CBCT scan before the extraction.'),
          ('How much does a tooth extraction cost?',
           'It depends on the tooth and whether it is a simple or surgical extraction. Send us a WhatsApp message on '
           '80767 77307 or call 87449 85976. After the check-up you get the cost in writing before anything is '
           'done.')],
  'cta': 'Ask about your tooth'},
]


# Every dental search within 5 km (Dr, 6 Dec 2026). The all-treatments Google campaign needs a landing page for
# dentures and for gum treatment. No prices, no doctor named, no claims about gum surgery being done in-house.
GENERAL_PAGES += [
 {'slug': 'dentures-rajouri-garden.html',
  'wa': 'Dentures',
  'name': 'Dentures',
  'title': "Dentures in Rajouri Garden: Full and Partial Dentures | Dr Sobti's Dental Care",
  'desc': 'Full, partial and flexible dentures, denture repairs and relines, and fixed options on implants at Dr '
          'Sobti\'s Dental Care, Rajouri Garden, West Delhi. Open 7 days, 10 am to 7 pm.',
  'label': 'Treatments · Dentures',
  'h1': 'Dentures in Rajouri Garden',
  'intro': 'New dentures, a partial denture for a few missing teeth, or help with an old set that has gone loose. At '
           'Dr Sobti\'s Dental Care in Rajouri Garden we take time over the fit and the bite, because that is what '
           'makes a denture comfortable to eat and talk with.',
  'sections': [('Types of dentures',
                [['<strong>Complete dentures</strong> replace all the teeth in the upper or lower jaw.',
                  '<strong>Partial dentures</strong> fill gaps when some of your own teeth are still there. They clip '
                  'onto the remaining teeth and can be taken out to clean.',
                  '<strong>Implant-supported dentures</strong> snap onto two or more implants, so they don\'t move '
                  'when you eat. See <a href="https://dentalimplantsdelhi.com/">dental implants in Delhi</a>.',
                  '<strong>Fixed teeth on implants</strong>, which stay in all the time, are another option for a '
                  'whole jaw. See <a href="/all-on-x-full-mouth-implants-rajouri-garden.html">All-on-X full mouth '
                  'implants</a>.']]),
               ('Flexible dentures',
                ['A flexible denture is a partial denture made from a soft nylon-type material instead of hard '
                 'acrylic and metal. The pink base bends slightly, and it grips the teeth with gum-coloured clasps, so '
                 'no metal hooks show when you smile.',
                 ['It is light, thin and comfortable, and it does not snap if dropped.',
                  'It suits a few missing teeth when the teeth around the gap are healthy.',
                  'It is harder to reline or add a tooth to later than an acrylic denture.',
                  'It is not the right choice for a whole jaw with no teeth left.'],
                 'If you are thinking about flexible dentures, ask at the check-up whether one suits your mouth, or '
                 'whether a standard partial, a bridge or an implant would serve you better.']),
               ('Complete denture or teeth on implants?',
                ['An upper complete denture usually holds well, because it seals against the palate. A lower one '
                 'often does not, as there is less gum to sit on and the tongue lifts it. If a lower set keeps '
                 'moving, two implants under it can hold it firmly, or a full fixed set on implants replaces the '
                 'denture altogether. Our implant surgeon, Dr Pushkar Sobti, explains these options on <a '
                 'href="https://dentalimplantsdelhi.com/">dentalimplantsdelhi.com</a>.']),
               ('How new dentures are made',
                ['It takes a few short visits. We take impressions and measure how your jaws meet, then you try the '
                 'teeth in wax so you can see the shape and colour before the denture is finished. After it is '
                 'fitted, we check it again once you have worn it for a few days and ease any sore spots.']),
               ('Loose or broken dentures',
                ['The gums and bone under a denture shrink slowly over the years, so a set that fitted well can start '
                 'to rock, click or rub. A reline reshapes the fitting side so it sits snugly again. Cracked dentures '
                 'and broken-off teeth can often be repaired. If the denture is very old or worn flat, a new one is '
                 'usually better, and we will tell you which makes sense.']),
               ('Getting used to dentures',
                [['Start with soft food cut into small pieces, and chew on both sides at once.',
                  'Read aloud for a few days. Speech settles quickly.',
                  'Take dentures out at night and keep them in water, and brush them every day.',
                  'Come back if anything rubs. Small sore spots are easy to adjust.']])],
  'facts': [('Types', 'Complete, partial, implant-supported'),
            ('Repairs', 'Relines and repairs for old dentures'),
            ('Visits', 'A few short visits for a new set')],
  'faq': [('How long does it take to make dentures?',
           'Usually a few visits over two to three weeks: impressions, bite records, a try-in, then the fit.'),
          ('My denture is loose. Can it be fixed?',
           'Often, yes. A reline reshapes the fitting side to match your gums as they are now. If the denture is very '
           'old or worn, a new one may work better.'),
          ('Can I eat normally with dentures?',
           'Most people manage everyday food after a few weeks of practice. If a lower denture keeps lifting, two '
           'implants to hold it in place make a big difference.'),
          ('Partial denture or bridge?',
           'A bridge is fixed but needs the teeth beside the gap shaped for crowns. A partial denture comes out and '
           'leaves those teeth untouched. We look at your teeth and explain which suits you. See <a '
           'href="/dental-bridge-delhi.html">dental bridges</a>.'),
          ('What are flexible dentures?',
           'Partial dentures made from a bendable nylon-type material with gum-coloured clasps instead of metal '
           'hooks. They are light and comfortable, and suit a few missing teeth when the remaining teeth are '
           'healthy.'),
          ('What is a teeth set?',
           'It is the everyday name for a complete denture: a full set of artificial teeth on a gum-coloured base '
           'for the upper or lower jaw. If only some teeth are missing, a partial denture is used instead.'),
          ('How much do dentures cost?',
           'It depends on the type and how many teeth. Call 87449 85976 or send a WhatsApp message on 80767 77307. '
           'After the check-up you get the cost in writing before anything is done.')],
  'cta': 'Ask about dentures'},

 {'slug': 'gum-treatment-rajouri-garden.html',
  'wa': 'Gum problem',
  'name': 'Gum treatment',
  'title': "Gum Treatment in Rajouri Garden: Bleeding and Swollen Gums | Dr Sobti's Dental Care",
  'desc': 'Bleeding, swollen or receding gums? Gum check, deep cleaning and laser gum care at Dr Sobti\'s Dental Care, '
          'Rajouri Garden, West Delhi. Open 7 days, 10 am to 7 pm.',
  'label': 'Treatments · Gums',
  'h1': 'Gum treatment in Rajouri Garden',
  'intro': 'Gums that bleed when you brush, look swollen, feel sore or seem to be pulling back from the teeth are '
           'telling you something. At Dr Sobti\'s Dental Care in Rajouri Garden we check how far the problem has '
           'gone and treat it before teeth start to loosen.',
  'sections': [('Signs of gum disease',
                [['bleeding when you brush or floss;',
                  'red, puffy or tender gums;',
                  'bad breath or a bad taste that keeps coming back;',
                  'gums pulling back so the teeth look longer;',
                  'teeth that feel loose or have started to move apart.'],
                 'Early gum disease usually doesn\'t hurt, which is why many people only notice it late. Read more in '
                 '<a href="/blog/bleeding-gums-when-brushing.html">bleeding gums when you brush</a>.']),
               ('The gum check',
                ['We measure the small pocket between each tooth and the gum, look for tartar under the gum line, and '
                 'take X-rays if needed to see the bone that holds the teeth. You get a clear picture of which areas '
                 'are healthy and which need treatment.']),
               ('Treatment',
                [['<strong>Scaling and polishing</strong> for early gum inflammation. See <a '
                  'href="/teeth-cleaning-cost-delhi.html">teeth cleaning</a>.',
                  '<strong>Deep cleaning below the gum line</strong> (root planing) when tartar has built up in deeper '
                  'pockets. It is done under local anaesthetic, usually one quarter of the mouth at a time.',
                  '<strong>Laser</strong> to help clean and disinfect gum pockets.',
                  '<strong>A home-care plan</strong>: the right brush, cleaning between the teeth, and how often to '
                  'come back.'],
                 'If the disease has gone further and needs gum surgery, we will explain why and what the options '
                 'are.']),
               ('Keeping it under control',
                ['Gum disease can be held steady, but it comes back if tartar builds up again. Most people with gum '
                 'problems do best with a cleaning every three to four months rather than six. Smoking and '
                 'uncontrolled diabetes make gum disease worse, so we may ask about both.'])],
  'facts': [('First step', 'Gum check and pocket measurement'),
            ('Treatment', 'Scaling, deep cleaning, laser'),
            ('Comfort', 'Local anaesthetic for deep cleaning')],
  'faq': [('Why do my gums bleed when I brush?',
           'Usually because plaque and tartar along the gum line have made the gums inflamed. Brushing more gently '
           'won\'t fix it. A cleaning and better cleaning between the teeth usually will.'),
          ('Can receding gums grow back?',
           'Gums don\'t grow back on their own, but treatment stops them receding further. We check why they have '
           'receded, whether from gum disease or from brushing too hard.'),
          ('Is deep cleaning painful?',
           'The area is numbed first, so it is comfortable. The gums can feel tender for a day or two afterwards.'),
          ('Can loose teeth from gum disease be saved?',
           'Often, if treated early enough. The sooner the gums are treated, the better the chance of keeping the '
           'teeth.'),
          ('How much does gum treatment cost?',
           'It depends on how many areas need treatment. Call 87449 85976 or send a WhatsApp message on 80767 77307. '
           'After the gum check you get the cost in writing before anything is done.')],
  'cta': 'Ask about your gums'},
]
